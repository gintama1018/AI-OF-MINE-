"""
Event Bus - Redis Streams-based message bus for JARVIS
Handles pub/sub, event replay, and inter-service communication
"""

import asyncio
import json
import uuid
from datetime import datetime
from typing import Any, Callable, Dict, List, Optional
from redis import asyncio as aioredis
from pydantic import BaseModel, Field


class EventMetadata(BaseModel):
    """Event metadata"""
    session_id: str
    user_id: Optional[str] = None
    trace_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class Event(BaseModel):
    """Base event structure"""
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    type: str  # e.g., "user.voice.input", "system.action", "plugin.response"
    source: str  # component name
    data: Dict[str, Any]
    metadata: EventMetadata

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class EventBus:
    """Redis Streams-based event bus"""
    
    def __init__(self, redis_url: str = "redis://localhost:6379/0"):
        self.redis_url = redis_url
        self.redis: Optional[aioredis.Redis] = None
        self.subscribers: Dict[str, List[Callable]] = {}
        self.consumer_group = "jarvis-workers"
        self.consumer_id = f"worker-{uuid.uuid4().hex[:8]}"
        
    async def connect(self):
        """Connect to Redis"""
        self.redis = await aioredis.from_url(
            self.redis_url,
            encoding="utf-8",
            decode_responses=True
        )
        
    async def disconnect(self):
        """Disconnect from Redis"""
        if self.redis:
            await self.redis.close()
            
    async def publish(self, event: Event) -> str:
        """Publish an event to the bus"""
        if not self.redis:
            raise RuntimeError("Event bus not connected")
            
        stream_key = f"events:{event.type}"
        event_data = event.model_dump_json()
        
        # Add to stream
        message_id = await self.redis.xadd(
            stream_key,
            {"event": event_data},
            maxlen=10000  # Keep last 10k events for replay
        )
        
        # Also publish to pub/sub for real-time subscribers
        await self.redis.publish(f"event:{event.type}", event_data)
        
        return message_id
    
    async def subscribe(self, event_type: str, handler: Callable[[Event], None]):
        """Subscribe to events of a specific type"""
        if not self.redis:
            raise RuntimeError("Event bus not connected")
            
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        
        self.subscribers[event_type].append(handler)
        
        # Create consumer group if it doesn't exist
        stream_key = f"events:{event_type}"
        try:
            await self.redis.xgroup_create(
                stream_key,
                self.consumer_group,
                id="0",
                mkstream=True
            )
        except aioredis.ResponseError as e:
            if "BUSYGROUP" not in str(e):
                raise
    
    async def start_consuming(self):
        """Start consuming events from subscribed streams"""
        if not self.subscribers:
            return
            
        streams = {f"events:{event_type}": ">" for event_type in self.subscribers.keys()}
        
        while True:
            try:
                # Read from streams
                messages = await self.redis.xreadgroup(
                    self.consumer_group,
                    self.consumer_id,
                    streams,
                    count=10,
                    block=1000
                )
                
                for stream, events in messages:
                    event_type = stream.decode() if isinstance(stream, bytes) else stream
                    event_type = event_type.replace("events:", "")
                    
                    for message_id, data in events:
                        event_json = data[b"event"] if isinstance(data, dict) else data["event"]
                        event = Event.model_validate_json(event_json)
                        
                        # Call all handlers for this event type
                        for handler in self.subscribers.get(event_type, []):
                            try:
                                await handler(event)
                            except Exception as e:
                                print(f"Error in event handler: {e}")
                        
                        # Acknowledge message
                        await self.redis.xack(f"events:{event_type}", self.consumer_group, message_id)
                        
            except Exception as e:
                print(f"Error consuming events: {e}")
                await asyncio.sleep(1)
    
    async def get_event_history(
        self,
        event_type: str,
        count: int = 100,
        start_id: str = "-",
        end_id: str = "+"
    ) -> List[Event]:
        """Retrieve event history from stream"""
        if not self.redis:
            raise RuntimeError("Event bus not connected")
            
        stream_key = f"events:{event_type}"
        messages = await self.redis.xrange(stream_key, start_id, end_id, count)
        
        events = []
        for message_id, data in messages:
            event_json = data["event"]
            events.append(Event.model_validate_json(event_json))
        
        return events
    
    async def create_dead_letter_queue(self, event: Event, error: str):
        """Move failed events to dead letter queue"""
        dlq_key = "events:dlq"
        await self.redis.xadd(
            dlq_key,
            {
                "event": event.model_dump_json(),
                "error": error,
                "timestamp": datetime.utcnow().isoformat()
            }
        )


# Example usage
async def example():
    """Example usage of event bus"""
    bus = EventBus()
    await bus.connect()
    
    # Create an event
    event = Event(
        type="user.voice.input",
        source="speech-service",
        data={
            "text": "What's the weather like?",
            "confidence": 0.95,
            "language": "en"
        },
        metadata=EventMetadata(
            session_id="session-123",
            user_id="user-456",
            trace_id="trace-789"
        )
    )
    
    # Publish event
    message_id = await bus.publish(event)
    print(f"Published event: {message_id}")
    
    # Subscribe to events
    async def handle_voice_input(event: Event):
        print(f"Received voice input: {event.data['text']}")
    
    await bus.subscribe("user.voice.input", handle_voice_input)
    
    # Start consuming (in background task)
    # asyncio.create_task(bus.start_consuming())
    
    await bus.disconnect()


if __name__ == "__main__":
    asyncio.run(example())

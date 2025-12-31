# JARVIS Architecture Overview

## System Architecture

JARVIS follows a **microservices architecture** with an **event-driven backbone** to enable scalability, maintainability, and extensibility.

```
┌─────────────────────────────────────────────────────────────────┐
│                         Desktop App (Electron)                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  Voice Orb   │  │  Settings    │  │   Plugins    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└────────────────────────────┬────────────────────────────────────┘
                             │ WebSocket
┌────────────────────────────┴────────────────────────────────────┐
│                        API Gateway (FastAPI)                     │
│                      WebSocket Server + REST API                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
┌────────────────────────────┴────────────────────────────────────┐
│                      Event Bus (Redis Streams)                   │
│          Pub/Sub, Event Replay, Dead Letter Queue               │
└──┬──────────┬──────────┬──────────┬──────────┬─────────┬───────┘
   │          │          │          │          │         │
   ▼          ▼          ▼          ▼          ▼         ▼
┌─────┐  ┌─────┐  ┌─────────┐  ┌────────┐  ┌──────┐  ┌────────┐
│ API │  │Speech│  │ Memory  │  │Percept.│  │Autom.│  │Plugins │
│     │  │ STT/ │  │   RAG   │  │Vision/ │  │Workflow│ │System  │
│     │  │ TTS  │  │ Vector  │  │  OCR   │  │Tasks   │ │ Mgmt   │
└──┬──┘  └──┬──┘  └────┬────┘  └───┬────┘  └───┬───┘  └───┬────┘
   │        │          │           │           │          │
   └────────┴──────────┴───────────┴───────────┴──────────┘
                             │
┌────────────────────────────┴────────────────────────────────────┐
│                        Data Layer                                │
│  ┌──────────┐  ┌──────────┐  ┌────────────┐  ┌──────────┐     │
│  │PostgreSQL│  │  Redis   │  │  Qdrant    │  │   ELK    │     │
│  │(Metadata)│  │ (Cache)  │  │ (Vectors)  │  │ (Logs)   │     │
│  └──────────┘  └──────────┘  └────────────┘  └──────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Desktop Application (Electron)
- **Technology**: Electron + React + TypeScript
- **Purpose**: User interface, system tray, local controls
- **Key Features**:
  - Voice orb visualization
  - Conversation history
  - Settings management
  - Plugin management UI
  - Hotkey registration
  - System tray integration

### 2. API Gateway
- **Technology**: FastAPI (Python)
- **Purpose**: Main entry point, orchestration
- **Responsibilities**:
  - WebSocket connections
  - Request routing
  - Authentication/Authorization
  - Rate limiting
  - Load balancing

### 3. Event Bus
- **Technology**: Redis Streams
- **Purpose**: Inter-service communication
- **Features**:
  - Publish/Subscribe
  - Event replay (last 10K events)
  - Consumer groups
  - Dead letter queue
  - Event history

### 4. Microservices

#### Speech Service
- **STT**: Whisper (local) + Deepgram (cloud)
- **TTS**: ElevenLabs + Coqui (local)
- **Wake Word**: Porcupine
- **VAD**: Voice Activity Detection

#### Memory Service
- **RAG**: Retrieval-Augmented Generation
- **Vector Storage**: Qdrant
- **Embeddings**: sentence-transformers
- **Long-term Memory**: PostgreSQL

#### Perception Service
- **Vision**: Computer vision analysis
- **OCR**: Text extraction from screen
- **Screenshot**: Screen capture

#### Automation Service
- **Workflows**: Multi-step task automation
- **Scheduling**: Cron-like task scheduler
- **Integrations**: Third-party service connectors

#### Plugin System
- **Lifecycle Management**: Load, unload, update
- **Sandboxing**: Docker containers
- **Permission System**: Scope-based access control
- **Health Monitoring**: Auto-restart on failure

## Data Flow

### Voice Interaction Flow

```
1. User says "Jarvis" (wake word detected)
   └─> Desktop app activates listening mode

2. Audio stream → Speech Service
   └─> STT converts to text
   └─> Publishes "user.voice.input" event

3. Event Bus → API Gateway
   └─> Orchestrator receives event
   └─> Context loaded from Memory Service

4. API Gateway → LLM Service
   └─> Intent classification
   └─> Entity extraction
   └─> Function calling decision

5. If tool needed:
   └─> Plugin capability executed
   └─> Results collected

6. Response generation
   └─> LLM generates natural response
   └─> Published to Event Bus

7. Event Bus → Speech Service
   └─> TTS synthesizes audio
   └─> Streams to Desktop app

8. Desktop app plays audio
   └─> Conversation stored in Memory
```

## Security Architecture

### Authentication Flow
```
1. User logs in → API Gateway
2. JWT token generated with scopes
3. Token stored in Desktop app (encrypted)
4. All requests include JWT in header
5. API Gateway validates token
6. Scope-based permission check
7. Request allowed/denied
```

### Plugin Security
```
1. Plugin manifest validated
2. Security audit performed
3. Plugin loaded in Docker container
4. Network restrictions applied
5. Filesystem access limited
6. Permission scopes enforced
7. Sensitive actions require confirmation
```

## Scalability

### Horizontal Scaling
- **API Gateway**: Multiple instances behind load balancer
- **Services**: Stateless, can scale independently
- **Event Bus**: Redis Cluster for high availability
- **Database**: Read replicas for queries

### Caching Strategy
- **Response Cache**: Common queries cached (TTL: 24h)
- **TTS Cache**: Frequent phrases pre-synthesized
- **Vector Cache**: Recent embeddings cached
- **Session State**: Redis for fast access

## Monitoring & Observability

### Metrics (Prometheus)
- Request latency (p50, p95, p99)
- Error rates by service
- Event bus throughput
- Plugin health status
- Resource usage (CPU, memory, GPU)

### Logging (ELK Stack)
- Structured JSON logs
- Trace IDs for request correlation
- Error tracking with stack traces
- Audit logs for sensitive actions

### Alerting
- High error rates
- Slow response times
- Service health failures
- Resource exhaustion

## Technology Decisions

### Why Electron?
- Cross-platform (Windows, Mac, Linux)
- Rich UI capabilities
- System integration (tray, hotkeys)
- Native performance

### Why FastAPI?
- Async/await support
- Automatic API documentation
- Type safety with Pydantic
- WebSocket support
- Fast performance

### Why Redis Streams?
- Built-in event replay
- Consumer groups
- High throughput
- Persistence
- Familiar Redis operations

### Why Qdrant?
- Open source
- Fast vector search
- Easy deployment
- Rich filtering
- Python SDK

## Development Workflow

```
Developer Machine:
  ├─> Write code
  ├─> Run locally with Docker Compose
  ├─> Write tests
  ├─> Submit PR
  └─> CI/CD pipeline runs

CI/CD (GitHub Actions):
  ├─> Lint & format check
  ├─> Run unit tests
  ├─> Run integration tests
  ├─> Build Docker images
  ├─> Push to registry
  └─> Deploy to staging

Staging Environment:
  ├─> Smoke tests
  ├─> Load tests
  ├─> Manual QA
  └─> Approval

Production Deployment:
  ├─> Blue-green deployment
  ├─> Health checks
  ├─> Gradual rollout
  └─> Monitor metrics
```

## Future Enhancements

### Phase 3: Advanced Features
- Multi-modal input (voice + screen + gesture)
- Proactive assistance (context-aware suggestions)
- Custom voice training (clone your voice)
- Advanced memory (lifelong learning)

### Phase 4: Enterprise
- Multi-user support
- Team collaboration
- Role-based access control
- Enterprise integrations (SSO, LDAP)
- Compliance (SOC2, GDPR)

### Phase 5: Mobile
- iOS app
- Android app
- Cross-device sync
- Companion mode (works with desktop)

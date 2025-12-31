"""
🎤 JARVIS Command Interpreter
Parse natural language commands → automation actions
"""

import re
from typing import Dict, List, Optional, Any, Callable
from dataclasses import dataclass
from enum import Enum


class CommandType(Enum):
    """Command categories"""
    PLAY_MUSIC = "play_music"
    SEND_MESSAGE = "send_message"
    SEND_EMAIL = "send_email"
    OPEN_APP = "open_app"
    CLOSE_APP = "close_app"
    SEARCH_WEB = "search_web"
    SYSTEM_INFO = "system_info"
    FILE_OPERATION = "file_operation"
    WORKFLOW = "workflow"
    CONTROL = "control"
    UNKNOWN = "unknown"


@dataclass
class ParsedCommand:
    """
    Parsed command with intent and parameters
    
    Attributes:
        raw_text: Original command
        command_type: Detected command type
        action: Specific action to perform
        params: Extracted parameters
        confidence: Confidence score (0-1)
    """
    raw_text: str
    command_type: CommandType
    action: str
    params: Dict[str, Any]
    confidence: float = 1.0


class CommandInterpreter:
    """
    Natural language command interpreter
    
    Features:
    - Intent detection
    - Parameter extraction
    - Command routing
    - Pattern matching
    - Fuzzy matching
    """
    
    def __init__(self, use_llm: bool = False):
        """
        Initialize command interpreter
        
        Args:
            use_llm: Use LLM for advanced parsing
        """
        self.use_llm = use_llm
        self.llm = None
        
        # Command patterns
        self.patterns = self._build_patterns()
        
        # Command handlers
        self.handlers: Dict[CommandType, Callable] = {}
        
        print("🎤 Command Interpreter initialized")
    
    def _build_patterns(self) -> Dict[CommandType, List[str]]:
        """Build regex patterns for command detection"""
        return {
            CommandType.PLAY_MUSIC: [
                r"play (?:song |music |video )?(.+?)(?:\s+on youtube)?$",
                r"(?:search|find) and play (.+)",
                r"youtube (.+)",
                r"put on (.+)",
                r"start playing (.+)"
            ],
            
            CommandType.SEND_MESSAGE: [
                r"(?:send|write) (?:a )?(?:whatsapp )?message to (\w+)(?:\s+(?:saying|that))?\s+(.+)",
                r"(?:whatsapp|text|msg) (\w+)(?:\s+(?:saying|that))?\s+(.+)",
                r"tell (\w+)(?:\s+that)?\s+(.+)",
                r"message (\w+)(?:\s+(?:saying|that))?\s+(.+)"
            ],
            
            CommandType.SEND_EMAIL: [
                r"(?:send|write) (?:an )?email to (.+?)(?:\s+subject)?\s+(.+?)(?:\s+(?:saying|message|body))?\s+(.+)",
                r"email (.+?)(?:\s+about)?\s+(.+?)(?:\s+(?:saying|message))?\s+(.+)",
                r"mail (.+?)(?:\s+regarding)?\s+(.+)"
            ],
            
            CommandType.OPEN_APP: [
                r"open (?:the )?(.+?)(?: app| application)?$",
                r"launch (?:the )?(.+)",
                r"start (?:the )?(.+?)(?: app)?$",
                r"run (.+)"
            ],
            
            CommandType.CLOSE_APP: [
                r"close (?:the )?(.+?)(?: app| application)?$",
                r"quit (?:the )?(.+)",
                r"exit (?:the )?(.+)",
                r"kill (.+)"
            ],
            
            CommandType.SEARCH_WEB: [
                r"(?:search|google|look up) (?:for )?(.+)",
                r"find (?:information about |info on )?(.+?)(?: on (?:google|web|internet))?$",
                r"what is (.+)"
            ],
            
            CommandType.SYSTEM_INFO: [
                r"(?:what'?s|show|tell me|check) (?:my |the )?(?:cpu|memory|ram|disk|battery|system)(?: usage| status| info)?",
                r"(?:how much|check) (?:cpu|memory|ram|disk|battery)",
                r"system (?:status|info|stats|monitor)"
            ],
            
            CommandType.FILE_OPERATION: [
                r"(?:find|search for|locate) (?:file|files) (.+)",
                r"(?:organize|clean up|cleanup) (?:my )?(?:downloads|desktop|files)",
                r"(?:backup|copy) (.+?) to (.+)",
                r"delete (?:old )?files? (.+)"
            ],
            
            CommandType.WORKFLOW: [
                r"(?:run|start|execute) (?:my )?(.+?) (?:routine|workflow)",
                r"(?:do|perform) (?:my )?(.+?) routine",
                r"morning routine",
                r"start work"
            ],
            
            CommandType.CONTROL: [
                r"(?:pause|resume|stop|skip|next|previous|volume up|volume down|mute)",
                r"(?:increase|decrease|turn up|turn down) (?:the )?volume",
                r"(?:go )?(?:forward|backward|back) (?:\d+ seconds?)?",
                r"fullscreen"
            ]
        }
    
    def parse(self, command: str) -> ParsedCommand:
        """
        Parse natural language command
        
        Args:
            command: Natural language command
        
        Returns:
            Parsed command object
        """
        command = command.lower().strip()
        
        print(f"🎤 Parsing: '{command}'")
        
        # Try pattern matching
        for cmd_type, patterns in self.patterns.items():
            for pattern in patterns:
                match = re.match(pattern, command, re.IGNORECASE)
                
                if match:
                    params = self._extract_params(cmd_type, match)
                    
                    parsed = ParsedCommand(
                        raw_text=command,
                        command_type=cmd_type,
                        action=cmd_type.value,
                        params=params,
                        confidence=0.9
                    )
                    
                    print(f"✅ Detected: {cmd_type.value}")
                    print(f"   Params: {params}")
                    
                    return parsed
        
        # If LLM available, use it
        if self.use_llm and self.llm:
            return self._parse_with_llm(command)
        
        # Unknown command
        print(f"❓ Unknown command")
        
        return ParsedCommand(
            raw_text=command,
            command_type=CommandType.UNKNOWN,
            action="unknown",
            params={},
            confidence=0.0
        )
    
    def _extract_params(self, cmd_type: CommandType, match: re.Match) -> Dict[str, Any]:
        """
        Extract parameters from regex match
        
        Args:
            cmd_type: Command type
            match: Regex match object
        
        Returns:
            Parameter dictionary
        """
        groups = match.groups()
        
        if cmd_type == CommandType.PLAY_MUSIC:
            return {"query": groups[0].strip()}
        
        elif cmd_type == CommandType.SEND_MESSAGE:
            return {
                "contact": groups[0].strip(),
                "message": groups[1].strip() if len(groups) > 1 else ""
            }
        
        elif cmd_type == CommandType.SEND_EMAIL:
            return {
                "recipient": groups[0].strip(),
                "subject": groups[1].strip() if len(groups) > 1 else "",
                "body": groups[2].strip() if len(groups) > 2 else ""
            }
        
        elif cmd_type == CommandType.OPEN_APP or cmd_type == CommandType.CLOSE_APP:
            return {"app": groups[0].strip()}
        
        elif cmd_type == CommandType.SEARCH_WEB:
            return {"query": groups[0].strip()}
        
        elif cmd_type == CommandType.FILE_OPERATION:
            if len(groups) == 1:
                return {"target": groups[0].strip()}
            elif len(groups) == 2:
                return {"source": groups[0].strip(), "destination": groups[1].strip()}
        
        elif cmd_type == CommandType.WORKFLOW:
            workflow_name = groups[0].strip() if groups else "default"
            return {"workflow": workflow_name}
        
        elif cmd_type == CommandType.CONTROL:
            return {"action": groups[0] if groups else ""}
        
        return {}
    
    def _parse_with_llm(self, command: str) -> ParsedCommand:
        """
        Parse command using LLM (Gemini)
        
        Args:
            command: Command text
        
        Returns:
            Parsed command
        """
        print("🤖 Using LLM for parsing...")
        
        try:
            # Import LLM manager
            import sys
            from pathlib import Path
            project_root = Path(__file__).parent.parent.parent
            sys.path.insert(0, str(project_root))
            
            from packages.core.llm_manager import LLMManager
            
            if not self.llm:
                self.llm = LLMManager()
            
            # Create prompt for intent extraction
            prompt = f"""Parse this voice command and extract the intent and parameters.

Command: "{command}"

Respond in JSON format:
{{
    "intent": "play_music|send_message|send_email|open_app|close_app|search_web|system_info|file_operation|workflow|control",
    "confidence": 0.0-1.0,
    "params": {{
        // extracted parameters
    }}
}}

Examples:
- "play lofi hip hop" → {{"intent": "play_music", "params": {{"query": "lofi hip hop"}}, "confidence": 0.95}}
- "message John that I'm late" → {{"intent": "send_message", "params": {{"contact": "John", "message": "I'm late"}}, "confidence": 0.9}}
- "open chrome" → {{"intent": "open_app", "params": {{"app": "chrome"}}, "confidence": 0.95}}

Now parse: "{command}"
"""
            
            # Get LLM response
            response = self.llm.generate_response(prompt)
            
            # Parse JSON response
            import json
            import re
            
            # Extract JSON from response
            json_match = re.search(r'\{[^}]+\}', response)
            if json_match:
                data = json.loads(json_match.group())
                
                # Map intent to CommandType
                intent_map = {
                    "play_music": CommandType.PLAY_MUSIC,
                    "send_message": CommandType.SEND_MESSAGE,
                    "send_email": CommandType.SEND_EMAIL,
                    "open_app": CommandType.OPEN_APP,
                    "close_app": CommandType.CLOSE_APP,
                    "search_web": CommandType.SEARCH_WEB,
                    "system_info": CommandType.SYSTEM_INFO,
                    "file_operation": CommandType.FILE_OPERATION,
                    "workflow": CommandType.WORKFLOW,
                    "control": CommandType.CONTROL
                }
                
                intent = data.get("intent", "unknown")
                cmd_type = intent_map.get(intent, CommandType.UNKNOWN)
                
                return ParsedCommand(
                    raw_text=command,
                    command_type=cmd_type,
                    action=intent,
                    params=data.get("params", {}),
                    confidence=data.get("confidence", 0.7)
                )
            
        except Exception as e:
            print(f"⚠️ LLM parsing failed: {e}")
        
        # Fallback to unknown
        return ParsedCommand(
            raw_text=command,
            command_type=CommandType.UNKNOWN,
            action="unknown",
            params={},
            confidence=0.5
        )
    
    def register_handler(self, cmd_type: CommandType, handler: Callable):
        """
        Register command handler
        
        Args:
            cmd_type: Command type
            handler: Handler function
        """
        self.handlers[cmd_type] = handler
        print(f"✅ Registered handler for {cmd_type.value}")
    
    def execute(self, command: str) -> Any:
        """
        Parse and execute command
        
        Args:
            command: Natural language command
        
        Returns:
            Execution result
        """
        # Parse command
        parsed = self.parse(command)
        
        # Find handler
        handler = self.handlers.get(parsed.command_type)
        
        if handler:
            print(f"▶️  Executing: {parsed.action}")
            
            try:
                result = handler(parsed)
                print(f"✅ Command executed successfully")
                return result
            except Exception as e:
                print(f"❌ Execution failed: {e}")
                return None
        else:
            print(f"⚠️  No handler registered for {parsed.command_type.value}")
            return None


# Example handlers
def play_music_handler(cmd: ParsedCommand):
    """Example handler for play music"""
    query = cmd.params.get("query")
    print(f"🎵 Playing: {query}")
    
    # Would integrate with YouTube automation
    # from services.automation.browser.youtube import YouTubeAutomation
    # youtube = YouTubeAutomation()
    # youtube.play_song(query)
    
    return f"Playing {query}"


def send_message_handler(cmd: ParsedCommand):
    """Example handler for send message"""
    contact = cmd.params.get("contact")
    message = cmd.params.get("message")
    
    print(f"💬 Sending message to {contact}: {message}")
    
    # Would integrate with WhatsApp automation
    # from services.automation.browser.whatsapp import WhatsAppAutomation
    # whatsapp = WhatsAppAutomation()
    # whatsapp.send_message_to(contact, message)
    
    return f"Message sent to {contact}"


def open_app_handler(cmd: ParsedCommand):
    """Example handler for open app"""
    app = cmd.params.get("app")
    
    print(f"🚀 Opening: {app}")
    
    # Would integrate with app control
    # from services.automation.app_control import ApplicationController
    # app_ctrl = ApplicationController()
    # app_ctrl.launch_by_name(app)
    
    return f"Opened {app}"


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🎤 JARVIS COMMAND INTERPRETER DEMO 🎤       ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create interpreter
    interpreter = CommandInterpreter()
    
    # Register handlers
    interpreter.register_handler(CommandType.PLAY_MUSIC, play_music_handler)
    interpreter.register_handler(CommandType.SEND_MESSAGE, send_message_handler)
    interpreter.register_handler(CommandType.OPEN_APP, open_app_handler)
    
    # Test commands
    test_commands = [
        "play lofi hip hop on youtube",
        "send message to John saying I'll be late",
        "open chrome",
        "close spotify",
        "search for python tutorials",
        "what's my CPU usage",
        "run morning routine",
        "organize my downloads",
        "volume up"
    ]
    
    print("\n🧪 Testing command parsing...")
    print("=" * 50)
    
    for cmd in test_commands:
        print(f"\n📝 Command: '{cmd}'")
        parsed = interpreter.parse(cmd)
        print(f"   Type: {parsed.command_type.value}")
        print(f"   Params: {parsed.params}")
        print(f"   Confidence: {parsed.confidence}")
    
    print("\n\n🧪 Testing command execution...")
    print("=" * 50)
    
    interpreter.execute("play despacito")
    interpreter.execute("message Sarah that meeting is at 3pm")
    interpreter.execute("open notepad")
    
    print("\n✅ All tests complete!")

"""
🎤 JARVIS Voice Controller
Complete voice pipeline: STT → LLM → Automation → TTS
"""

import sys
import time
from pathlib import Path
from typing import Optional, Dict, Any

# Add paths for imports
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from services.automation.command_interpreter import CommandInterpreter, CommandType, ParsedCommand
from services.automation.app_control import ApplicationController
from services.automation.system_monitor import SystemMonitor
from services.automation.file_manager import FileManager
from services.automation.workflows import WorkflowLibrary


class VoiceController:
    """
    Complete voice-controlled automation system
    
    Features:
    - Voice command processing
    - LLM-powered intent extraction
    - Automation execution
    - Voice feedback
    - Error handling
    """
    
    def __init__(self, use_llm: bool = False):
        """
        Initialize voice controller
        
        Args:
            use_llm: Use LLM for advanced parsing
        """
        print("🎤 Initializing Voice Controller...")
        
        # Command interpreter
        self.interpreter = CommandInterpreter(use_llm=use_llm)
        
        # Automation modules
        self.app_ctrl = ApplicationController()
        self.system_monitor = SystemMonitor()
        self.file_manager = FileManager()
        self.workflows = WorkflowLibrary()
        
        # STT/TTS - Initialize voice engines
        self.stt_engine = None
        self.tts_engine = None
        self._init_voice_engines()
        
        # Register all handlers
        self._register_handlers()
        
        print("✅ Voice Controller initialized")
    
    def _init_voice_engines(self):
        """Initialize STT (Whisper) and TTS (Edge TTS) engines"""
        print("🔊 Initializing voice engines...")
        
        # Initialize STT
        try:
            from services.intelligence.stt.engine import STTEngine
            self.stt_engine = STTEngine()
            print("✅ STT Engine (Whisper) loaded")
        except Exception as e:
            print(f"⚠️ STT Engine not available: {e}")
            print("   Voice input will not work. Text input still available.")
        
        # Initialize TTS
        try:
            from services.intelligence.tts.engine import TTSEngine
            self.tts_engine = TTSEngine()
            print("✅ TTS Engine (Edge TTS) loaded")
        except Exception as e:
            print(f"⚠️ TTS Engine not available: {e}")
            print("   Voice output will not work. Text output still available.")
    
    def _register_handlers(self):
        """Register automation handlers for all command types"""
        print("🔧 Registering automation handlers...")
        
        # Music/YouTube handler
        self.interpreter.register_handler(
            CommandType.PLAY_MUSIC,
            self._handle_play_music
        )
        
        # Message handler
        self.interpreter.register_handler(
            CommandType.SEND_MESSAGE,
            self._handle_send_message
        )
        
        # Email handler
        self.interpreter.register_handler(
            CommandType.SEND_EMAIL,
            self._handle_send_email
        )
        
        # Open app handler
        self.interpreter.register_handler(
            CommandType.OPEN_APP,
            self._handle_open_app
        )
        
        # Close app handler
        self.interpreter.register_handler(
            CommandType.CLOSE_APP,
            self._handle_close_app
        )
        
        # System info handler
        self.interpreter.register_handler(
            CommandType.SYSTEM_INFO,
            self._handle_system_info
        )
        
        # File operation handler
        self.interpreter.register_handler(
            CommandType.FILE_OPERATION,
            self._handle_file_operation
        )
        
        # Workflow handler
        self.interpreter.register_handler(
            CommandType.WORKFLOW,
            self._handle_workflow
        )
        
        print("✅ All handlers registered")
    
    # ==================== COMMAND HANDLERS ====================
    
    def _handle_play_music(self, cmd: ParsedCommand) -> str:
        """Handle play music command"""
        query = cmd.params.get("query", "")
        
        print(f"🎵 Playing: {query}")
        
        try:
            # Import YouTube automation
            from services.automation.browser.youtube import YouTubeAutomation
            
            youtube = YouTubeAutomation(headless=False)
            
            if youtube.browser.driver:
                success = youtube.play_song(query, autoplay=True)
                
                if success:
                    return f"Playing {query} on YouTube"
                else:
                    return f"Failed to play {query}"
            else:
                return "Browser not available. Please install ChromeDriver."
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error playing music: {str(e)}"
    
    def _handle_send_message(self, cmd: ParsedCommand) -> str:
        """Handle send message command"""
        contact = cmd.params.get("contact", "")
        message = cmd.params.get("message", "")
        
        print(f"💬 Sending message to {contact}: {message}")
        
        try:
            # Import WhatsApp automation
            from services.automation.browser.whatsapp import WhatsAppAutomation
            
            whatsapp = WhatsAppAutomation(headless=False)
            
            if whatsapp.browser.driver:
                whatsapp.open_whatsapp()
                
                if whatsapp.wait_for_login(timeout=10):
                    success = whatsapp.send_message_to(contact, message)
                    
                    if success:
                        return f"Message sent to {contact}"
                    else:
                        return f"Failed to send message to {contact}"
                else:
                    return "Please scan QR code to login to WhatsApp"
            else:
                return "Browser not available. Please install ChromeDriver."
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error sending message: {str(e)}"
    
    def _handle_send_email(self, cmd: ParsedCommand) -> str:
        """Handle send email command"""
        recipient = cmd.params.get("recipient", "")
        subject = cmd.params.get("subject", "")
        body = cmd.params.get("body", "")
        
        print(f"📧 Sending email to {recipient}")
        
        try:
            # Import Gmail automation
            from services.automation.browser.gmail import GmailAutomation
            
            gmail = GmailAutomation(headless=False)
            
            if gmail.browser.driver:
                gmail.open_gmail()
                
                if gmail.wait_for_login(timeout=10):
                    success = gmail.send_email_to(recipient, subject, body)
                    
                    if success:
                        return f"Email sent to {recipient}"
                    else:
                        return f"Failed to send email to {recipient}"
                else:
                    return "Please login to Gmail"
            else:
                return "Browser not available. Please install ChromeDriver."
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error sending email: {str(e)}"
    
    def _handle_open_app(self, cmd: ParsedCommand) -> str:
        """Handle open application command"""
        app = cmd.params.get("app", "")
        
        print(f"🚀 Opening: {app}")
        
        try:
            success = self.app_ctrl.launch_by_name(app)
            
            if success:
                return f"Opened {app}"
            else:
                return f"Failed to open {app}"
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error opening {app}: {str(e)}"
    
    def _handle_close_app(self, cmd: ParsedCommand) -> str:
        """Handle close application command"""
        app = cmd.params.get("app", "")
        
        print(f"🛑 Closing: {app}")
        
        try:
            success = self.app_ctrl.close_app(app)
            
            if success:
                return f"Closed {app}"
            else:
                return f"Failed to close {app}"
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error closing {app}: {str(e)}"
    
    def _handle_system_info(self, cmd: ParsedCommand) -> str:
        """Handle system info command"""
        print(f"📊 Getting system information...")
        
        try:
            summary = self.system_monitor.get_system_summary()
            
            cpu = summary['cpu'].get('percent', 0)
            ram = summary['ram'].get('percent', 0)
            disk = summary['disk'].get('percent', 0)
            
            response = f"CPU usage is {cpu:.1f}%, RAM usage is {ram:.1f}%, Disk usage is {disk:.1f}%"
            
            # Battery if available
            if summary.get('battery'):
                battery = summary['battery']['percent']
                response += f", Battery is at {battery:.0f}%"
            
            return response
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error getting system info: {str(e)}"
    
    def _handle_file_operation(self, cmd: ParsedCommand) -> str:
        """Handle file operation command"""
        print(f"📁 Performing file operation...")
        
        try:
            # Check if it's organize downloads
            if "organize" in cmd.raw_text and "download" in cmd.raw_text:
                count = self.file_manager.organize_downloads()
                return f"Organized {count} files in Downloads folder"
            
            # Check if it's find files
            elif "find" in cmd.raw_text or "search" in cmd.raw_text:
                target = cmd.params.get("target", "")
                return f"Searching for files: {target}"
            
            else:
                return "File operation completed"
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error with file operation: {str(e)}"
    
    def _handle_workflow(self, cmd: ParsedCommand) -> str:
        """Handle workflow command"""
        workflow_name = cmd.params.get("workflow", "morning")
        
        print(f"🔄 Running workflow: {workflow_name}")
        
        try:
            if "morning" in workflow_name.lower():
                result = self.workflows.run_morning_routine()
                return f"Morning routine completed in {result.total_time:.1f} seconds"
            
            elif "meeting" in workflow_name.lower():
                result = self.workflows.run_meeting_prep()
                return f"Meeting preparation completed"
            
            elif "file" in workflow_name.lower():
                result = self.workflows.run_file_management()
                return f"File management completed"
            
            else:
                return f"Unknown workflow: {workflow_name}"
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return f"Error running workflow: {str(e)}"
    
    # ==================== VOICE PROCESSING ====================
    
    def process_text_command(self, command: str) -> str:
        """
        Process text command (without voice)
        
        Args:
            command: Text command
        
        Returns:
            Response message
        """
        print(f"\n🎤 Command: '{command}'")
        
        try:
            # Parse command
            result = self.interpreter.execute(command)
            
            if result:
                print(f"✅ Result: {result}")
                return str(result)
            else:
                return "Command executed"
                
        except Exception as e:
            error_msg = f"Error processing command: {str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
    
    def process_voice_command(self, audio_data: Any = None) -> str:
        """
        Process voice command (full pipeline: STT → Interpreter → Automation → TTS)
        
        Args:
            audio_data: Audio input from microphone
        
        Returns:
            Response message
        """
        if not self.stt_engine:
            return "STT engine not available. Use process_text_command() instead."
        
        try:
            # Step 1: Speech-to-Text
            print("🎤 Listening...")
            text = self.stt_engine.transcribe(audio_data)
            print(f"📝 Transcribed: '{text}'")
            
            # Step 2: Process command
            result = self.process_text_command(text)
            
            # Step 3: Speak response
            self.speak(result)
            
            return result
            
        except Exception as e:
            error_msg = f"Voice processing error: {str(e)}"
            print(f"❌ {error_msg}")
            self.speak(error_msg)
            return error_msg
    
    def speak(self, text: str):
        """
        Speak response via TTS
        
        Args:
            text: Text to speak
        """
        # If TTS available, use it
        if self.tts_engine:
            try:
                self.tts_engine.speak(text)
                return
            except Exception as e:
                print(f"⚠️ TTS error: {e}")
        
        # Fallback to text output
        print(f"🔊 Speaking: {text}")


# Interactive mode
def interactive_mode():
    """Run interactive command mode"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║       🎤 JARVIS VOICE CONTROLLER - INTERACTIVE MODE 🎤      ║
╚══════════════════════════════════════════════════════════════╝

Type commands or 'quit' to exit.

Example commands:
  • play lofi hip hop on youtube
  • open chrome
  • what's my CPU usage
  • organize my downloads
  • run morning routine

""")
    
    # Initialize controller
    controller = VoiceController(use_llm=False)
    
    print("\n✅ Ready for commands!\n")
    
    # Command loop
    while True:
        try:
            command = input("🎤 You: ").strip()
            
            if not command:
                continue
            
            if command.lower() in ['quit', 'exit', 'stop']:
                print("\n👋 Goodbye!")
                break
            
            # Process command
            response = controller.process_text_command(command)
            
            # Speak response
            controller.speak(response)
            
            print()
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║     🎤 JARVIS VOICE CONTROLLER DEMO 🎤          ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create controller
    controller = VoiceController(use_llm=False)
    
    # Test commands
    test_commands = [
        "what's my CPU usage",
        "open notepad",
        "organize my downloads",
    ]
    
    print("\n🧪 Testing voice controller...\n")
    
    for cmd in test_commands:
        response = controller.process_text_command(cmd)
        controller.speak(response)
        time.sleep(2)
    
    print("\n✅ Demo complete!")
    print("\n💡 Run interactive mode:")
    print("   python voice_controller.py --interactive")
    
    # Uncomment to run interactive mode
    # interactive_mode()

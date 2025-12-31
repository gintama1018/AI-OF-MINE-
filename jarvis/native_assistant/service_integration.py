"""
🤖 Service Integration - Command Dispatcher
Orchestrates execution of commands across various services
"""

import logging
import time
import sys
from pathlib import Path
from typing import Dict, Optional, List

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
# Add current directory to path for sibling imports
sys.path.append(str(Path(__file__).parent))

from services.input.keyboard_mouse import InputController
from services.browser.browser_automation import BrowserAutomation
from services.system.system_control import SystemControl
from services.office.office_automation import OfficeAutomation

logger = logging.getLogger(__name__)

class ServiceIntegration:
    """
    Central hub for executing commands
    Dispatches intents to specific service handlers
    """
    
    def __init__(self):
        self.services = {}
        self.input_controller = InputController()
        self.last_opened_app = None
        
        self._load_services()
        
        try:
            from intent_parser import get_intent_parser
            self.intent_parser = get_intent_parser()
        except ImportError:
            logger.warning("⚠️ Intent Parser not available")
            self.intent_parser = None
            
        try:
            from context_engine import get_context_engine
            self.context_engine = get_context_engine()
        except ImportError:
            logger.warning("⚠️ Context Engine not available")
            self.context_engine = None

    def _load_services(self):
        """Load available automation services"""
        self.services['system'] = SystemControl()
        self.services['browser'] = BrowserAutomation()
        self.services['office'] = OfficeAutomation()
        self.services['input'] = self._handle_input
        
    def execute_command(self, command_text: str) -> Optional[Dict]:
        """
        Execute a natural language command
        
        Args:
            command_text: User's spoken command
            
        Returns:
            Dict with success status and message
        """
        if not self.intent_parser:
            return self._execute_legacy(command_text)
            
        # Parse intents
        intents = self.intent_parser.parse(command_text)
        if not intents:
            return None
            
        results = []
        success_count = 0
        
        for intent in intents:
            result = self._dispatch_intent(intent)
            if result:
                results.append(result.get('message', 'Done'))
                if result.get('success'):
                    success_count += 1
                    
        # Update context after execution
        self._sync_context()
        
        if not results:
            return None
            
        combined_message = " and ".join(results)
        return {
            'success': success_count > 0,
            'message': combined_message
        }

    def _dispatch_intent(self, intent: Dict) -> Dict:
        """Dispatch single intent to appropriate handler"""
        action = intent.get('action')
        app = intent.get('app')
        params = intent.get('params', {})
        
        logger.info(f"🚀 Dispatching: {action} on {app} ({params})")
        
        # Context Fallback: If app is None but we have a last_opened_app for 'write'
        if app is None and action in ['write', 'type'] and self.last_opened_app in ['word', 'excel']:
            logger.info(f"⚠️ Context ambiguous. Defaulting to last opened app: {self.last_opened_app}")
            app = self.last_opened_app
            intent['app'] = app

        # 1. Office Actions (Prioritize COM over generic input)
        if app in ['word', 'excel']:
            return self._handle_office(intent)

        # 2. Input Actions (Type, Click, Scroll, Hotkeys)
        if action in ['type', 'write', 'click', 'scroll', 'press', 'copy', 'paste']:
            return self._handle_input(intent)
            
        # 3. Browser Actions
        if app in ['chrome', 'edge'] or action in ['new_tab', 'close_tab', 'refresh']:
            return self._handle_browser(intent)
            
        # 4. System Actions
        if action in ['open', 'close', 'minimize', 'maximize', 'switch', 'lock', 'sleep', 'mute']:
            return self._handle_system(intent)
            
        return {'success': False, 'message': "I'm not sure how to do that yet."}
    def _handle_input(self, intent: Dict) -> Dict:
        """Handle keyboard/mouse input"""
        action = intent.get('action')
        params = intent.get('params', {})
        
        try:
            if action == 'type' or 'write' in str(intent.get('raw_command')):
                text = params.get('text')
                if text:
                    self.input_controller.type_text(text)
                    return {'success': True, 'message': f"Typed '{text}'"}
            
            elif action == 'click':
                self.input_controller.click()
                return {'success': True, 'message': "Clicked"}
                
            elif action == 'scroll':
                direction = params.get('direction', 'down')
                amount = -500 if direction == 'down' else 500
                self.input_controller.scroll(amount)
                return {'success': True, 'message': f"Scrolled {direction}"}
                
            elif action == 'copy':
                self.input_controller.press_hotkey(['ctrl', 'c'])
                return {'success': True, 'message': "Copied to clipboard"}
                
            elif action == 'paste':
                self.input_controller.press_hotkey(['ctrl', 'v'])
                return {'success': True, 'message': "Pasted from clipboard"}
                
        except Exception as e:
            logger.error(f"Input error: {e}")
            return {'success': False, 'message': "Failed to simulate input."}
            
        return {'success': False, 'message': "Input action not handled."}

    def _handle_system(self, intent: Dict) -> Dict:
        """Handle system-level actions"""
        system = self.services['system']
        action = intent.get('action')
        app = intent.get('app')
        
        if action == 'open':
            return system.open_application(app)
        elif action == 'close':
            return system.close_application(app)
        elif action == 'lock':
            system.lock_screen()
            return {'success': True, 'message': "Screen locked"}
        elif action == 'sleep':
            system.sleep()
            return {'success': True, 'message': "Going to sleep"}
        elif action == 'mute':
            system.mute()
            return {'success': True, 'message': "Mute toggled"}
            
        return {'success': False, 'message': "System command not handled"}

    def _handle_browser(self, intent: Dict) -> Dict:
        """Handle browser actions"""
        browser = self.services['browser']
        system = self.services['system']
        action = intent.get('action')
        params = intent.get('params', {})
        
        # Ensure browser is focused for hotkey actions
        if action in ['new_tab', 'close_tab', 'refresh']:
            # Default to chrome if not specified, or use active app if it's a browser
            target_browser = "chrome"
            if self.context_engine:
                active_app = self.context_engine.get_active_app()
                if active_app and 'edge' in active_app.lower():
                    target_browser = "edge"
            
            system.switch_to_application(target_browser)
            time.sleep(0.5) # Wait for focus
        
        if action == 'search':
            browser.google_search(params.get('query', ''))
            return {'success': True, 'message': "Searching Google"}
        elif action == 'navigate':
            browser.open_url(params.get('url', ''))
            return {'success': True, 'message': "Opening URL"}
        elif action == 'new_tab':
            browser.new_tab()
            return {'success': True, 'message': "Opened new tab"}
        elif action == 'close_tab':
            browser.close_tab()
            return {'success': True, 'message': "Closed tab"}
        elif action == 'refresh':
            browser.refresh()
            return {'success': True, 'message': "Refreshed page"}
            
        return {'success': False, 'message': "Browser command not handled"}

    def _handle_office(self, intent: Dict) -> Dict:
        """Handle Office actions"""
        office = self.services['office']
        action = intent.get('action')
        app = intent.get('app')
        params = intent.get('params', {})
        
        if app == 'word':
            if action == 'open':
                office.open_word()
                self.last_opened_app = 'word'
                return {'success': True, 'message': "Opened Word"}
            elif action in ['write', 'type']:
                office.write_in_word(params.get('text', ''))
                return {'success': True, 'message': "Wrote in Word"}
                
        elif app == 'excel':
            if action == 'open':
                office.open_excel()
                self.last_opened_app = 'excel'
                return {'success': True, 'message': "Opened Excel"}
            elif action in ['write', 'type']:
                office.write_in_excel(params.get('text', ''))
                return {'success': True, 'message': "Wrote in Excel"}
                
        return {'success': False, 'message': "Office command not handled"}

    def _execute_legacy(self, command_text: str) -> Optional[Dict]:
        """Fallback for legacy command processing"""
        logger.warning("⚠️ Using legacy execution path")
        return None

    def _sync_context(self):
        """Sync context after execution"""
        if self.context_engine:
            time.sleep(0.5)
            pass

if __name__ == "__main__":
    # Test
    logging.basicConfig(level=logging.INFO)
    service = ServiceIntegration()
    
    print("Testing system...")
    service.execute_command("open notepad")

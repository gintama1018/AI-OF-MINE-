"""
🧠 Intent Parser - Natural Language Command Understanding
Maps user voice commands to system actions
"""

import logging
from typing import Optional, Dict, Tuple

logger = logging.getLogger(__name__)


class IntentParser:
    """
    Professional intent parsing for voice commands
    Extracts: action, app_name, parameters
    """
    
    def __init__(self):
        logger.info("🧠 Initializing Intent Parser...")
        
        self.context_engine = None
        
        # Action keywords
        self.action_keywords = {
            'open': ['open', 'launch', 'start', 'run'],
            'search': ['search', 'find', 'google', 'look up'],
            'close': ['close', 'exit', 'quit', 'kill', 'terminate'],
            'switch': ['switch', 'go to', 'bring up', 'focus'],
            'minimize': ['minimize', 'hide'],
            'maximize': ['maximize', 'full screen', 'fullscreen'],
            'navigate': ['navigate', 'go to', 'open'],
            'scroll': ['scroll'],
            'save': ['save'],
            'copy': ['copy'],
            'paste': ['paste'],
            'undo': ['undo'],
            'redo': ['redo'],
            'new_tab': ['new tab', 'open tab'],
            'close_tab': ['close tab'],
            # Input Actions
            'type': ['type', 'write', 'enter'],
            'click': ['click', 'press', 'hit'],
            'press': ['press', 'hit'], # For hotkeys
            # System Actions
            'lock': ['lock'],
            'sleep': ['sleep'],
            'mute': ['mute', 'silence'],
        }
        
        # App name mapping
        self.app_mapping = {
            'file explorer': 'explorer',
            'explorer': 'explorer',
            'chrome': 'chrome',
            'google chrome': 'chrome',
            'edge': 'edge',
            'notepad': 'notepad',
            'calculator': 'calculator',
            'vs code': 'vscode',
            'visual studio code': 'vscode',
            'spotify': 'spotify',
            'word': 'word',
            'excel': 'excel',
        }
        
        # Location mapping for Explorer
        self.location_mapping = {
            'downloads': 'downloads',
            'download': 'downloads',
            'documents': 'documents',
            'document': 'documents',
            'desktop': 'desktop',
            'pictures': 'pictures',
            'picture': 'pictures',
            'videos': 'videos',
            'video': 'videos',
            'music': 'music',
            'this pc': 'this pc',
            'c drive': 'C:',
            'd drive': 'D:',
        }
        
        # Try to get context engine
        try:
            from context_engine import get_context_engine
            self.context_engine = get_context_engine()
        except ImportError:
            logger.warning("⚠️ Context Engine not available for Intent Parser")
        
        logger.info("✅ Intent Parser ready")
    
    def parse(self, command: str) -> list:
        """
        Parse voice command into structured intent(s)
        Supports multi-step commands separated by 'then', 'and', or ','
        
        Returns:
            List[Dict] - List of intent dictionaries
        """
        command_lower = command.lower().strip()
        
        # Split into steps
        steps = self._split_steps(command_lower)
        intents = []
        
        for step in steps:
            # Detect action
            action = self._detect_action(step)
            
            # Detect app
            app = self._detect_app(step)
            
            # Detect parameters (location, text, etc.)
            params = self._detect_params(step, action, app)
            
            intent = {
                'action': action,
                'app': app,
                'params': params,
                'raw_command': step
            }
            
            # Resolve context ("close it", "copy this")
            intent = self._resolve_context_references(intent)
            
            intents.append(intent)
            
        logger.info(f"📝 Parsed {len(intents)} intents from: {command}")
        return intents

    def _split_steps(self, command: str) -> list:
        """Split command into steps based on delimiters"""
        # Replace common delimiters with a unique token
        delimiters = [' then ', ' and ', ', ', ' after that ']
        processed_cmd = command
        for delim in delimiters:
            processed_cmd = processed_cmd.replace(delim, ' |STEP| ')
            
        # Split and clean
        steps = [s.strip() for s in processed_cmd.split(' |STEP| ') if s.strip()]
        return steps
    
    def _detect_action(self, command: str) -> Optional[str]:
        """
        Detect primary action from command
        Prioritizes longer matches (e.g. 'close tab' over 'close')
        """
        # Flatten all keywords to (action, keyword) tuples
        all_keywords = []
        for action, keywords in self.action_keywords.items():
            for keyword in keywords:
                all_keywords.append((action, keyword))
        
        # Sort by keyword length descending to match specific phrases first
        all_keywords.sort(key=lambda x: len(x[1]), reverse=True)
        
        for action, keyword in all_keywords:
            if keyword in command:
                return action
        return None
    
    def _detect_app(self, command: str) -> Optional[str]:
        """Detect app name from command"""
        for app_phrase, app_name in self.app_mapping.items():
            if app_phrase in command:
                return app_name
        return None
    
    def _detect_params(self, command: str, action: str, app: str) -> Dict:
        """Detect additional parameters"""
        params = {}
        
        # Detect location for navigation
        if action == 'navigate' or (action == 'open' and app == 'explorer'):
            for location, path in self.location_mapping.items():
                if location in command:
                    params['location'] = location
                    params['path'] = path
                    break
        
        # Detect direction for scrolling
        if action == 'scroll':
            if 'down' in command:
                params['direction'] = 'down'
            elif 'up' in command:
                params['direction'] = 'up'
        
        # Detect text for typing/writing
        if 'write' in command or 'type' in command:
            # Extract text after "write" or "type"
            for trigger in ['write', 'type']:
                if trigger in command:
                    parts = command.split(trigger, 1)
                    if len(parts) > 1:
                        params['text'] = parts[1].strip()

        # Detect search queries
        if action == 'search':
            for trigger in ['search for', 'search', 'find', 'look up', 'google']:
                if trigger in command:
                    parts = command.split(trigger, 1)
                    if len(parts) > 1:
                        params['query'] = parts[1].strip()
                        break
        
        return params

    def _resolve_context_references(self, intent: Dict) -> Dict:
        """Resolve 'it', 'this', 'that' references using ContextEngine"""
        if not self.context_engine:
            return intent
            
        raw = intent.get('raw_command', '').lower()
        action = intent.get('action')
        
        # Check for context pronouns
        has_pronoun = any(ref in raw for ref in ['it', 'this', 'that', 'current', 'active'])
        
        # Case 1: "Close it" / "Minimize this" (Action on active app)
        if has_pronoun and not intent.get('app'):
            if action in ['close', 'minimize', 'maximize', 'scroll']:
                active_app = self.context_engine.get_active_app()
                if active_app:
                    intent['app'] = active_app
                    intent['params']['from_context'] = True
                    logger.info(f"✅ Resolved context: '{raw}' -> {active_app}")

        # Case 3: Implicit Office Context for Typing
        if action in ['type', 'write'] and not intent.get('app'):
            active_app = self.context_engine.get_active_app()
            logger.info(f"🔍 Checking context for implicit app. Active: {active_app}")
            
            # Check if active app is supported office app
            if active_app:
                if 'word' in active_app.lower():
                    intent['app'] = 'word'
                elif 'excel' in active_app.lower():
                    intent['app'] = 'excel'
                
                if intent.get('app'):
                    logger.info(f"✅ Inferred Office context: {intent['app']}")
        
        # Case 2: "Copy this" (Content from active app)
        if has_pronoun and action in ['copy', 'save']:
            # Get rich context
            snapshot = self.context_engine.get_context_snapshot()
            
            if snapshot.get('selected'):
                intent['params']['files'] = snapshot.get('selected')
                intent['params']['source_type'] = 'files'
            elif snapshot.get('url'):
                intent['params']['url'] = snapshot.get('url')
                intent['params']['source_type'] = 'url'
            elif snapshot.get('path'):
                intent['params']['path'] = snapshot.get('path')
                intent['params']['source_type'] = 'folder'
                
        return intent


# Singleton
_intent_parser_instance: Optional[IntentParser] = None


def get_intent_parser() -> IntentParser:
    """Get intent parser singleton"""
    global _intent_parser_instance
    
    if _intent_parser_instance is None:
        _intent_parser_instance = IntentParser()
    
    return _intent_parser_instance

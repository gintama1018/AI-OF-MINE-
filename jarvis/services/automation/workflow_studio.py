"""
⚙️ WORKFLOW STUDIO - No-Code Automation Builder
Drag & drop visual automation builder like Zapier but for your laptop.

Features:
- Block-based automation UI
- "When this happens → Do that" logic
- Visual flow builder with connections
- Integrates with local apps, APIs, and voice triggers
- Share workflows with community
- Template library
"""

import logging
from typing import Dict, List, Optional, Tuple, Callable
from pathlib import Path
import json
from datetime import datetime
from enum import Enum
import uuid

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BlockType(Enum):
    """Types of workflow blocks."""
    TRIGGER = "trigger"       # When something happens
    CONDITION = "condition"   # If/else logic
    ACTION = "action"         # Do something
    DELAY = "delay"           # Wait
    LOOP = "loop"             # Repeat actions
    VARIABLE = "variable"     # Store/use data


class TriggerType(Enum):
    """Types of triggers that start workflows."""
    VOICE_COMMAND = "voice_command"
    TIME_SCHEDULE = "time_schedule"
    FILE_CHANGE = "file_change"
    APP_OPENED = "app_opened"
    KEYBOARD_SHORTCUT = "keyboard_shortcut"
    SYSTEM_EVENT = "system_event"
    EMAIL_RECEIVED = "email_received"
    LOCATION_CHANGE = "location_change"
    BATTERY_LEVEL = "battery_level"
    NETWORK_CONNECTED = "network_connected"


class ActionType(Enum):
    """Types of actions that can be performed."""
    OPEN_APP = "open_app"
    CLOSE_APP = "close_app"
    RUN_COMMAND = "run_command"
    SEND_NOTIFICATION = "send_notification"
    PLAY_SOUND = "play_sound"
    TYPE_TEXT = "type_text"
    CLICK_BUTTON = "click_button"
    SEND_EMAIL = "send_email"
    CREATE_FILE = "create_file"
    MOVE_FILE = "move_file"
    SET_BRIGHTNESS = "set_brightness"
    SET_VOLUME = "set_volume"
    LOCK_COMPUTER = "lock_computer"
    TAKE_SCREENSHOT = "take_screenshot"


class WorkflowBlock:
    """Base class for workflow blocks."""
    
    def __init__(self, block_type: BlockType, name: str, config: Dict = None):
        """Initialize a workflow block."""
        self.id = str(uuid.uuid4())
        self.block_type = block_type
        self.name = name
        self.config = config or {}
        self.position = {"x": 0, "y": 0}  # For visual editor
        self.connections: List[str] = []  # IDs of connected blocks
        
    def to_dict(self) -> Dict:
        """Convert block to dictionary."""
        return {
            "id": self.id,
            "type": self.block_type.value,
            "name": self.name,
            "config": self.config,
            "position": self.position,
            "connections": self.connections,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'WorkflowBlock':
        """Create block from dictionary."""
        block = cls(
            block_type=BlockType(data["type"]),
            name=data["name"],
            config=data.get("config", {})
        )
        block.id = data["id"]
        block.position = data.get("position", {"x": 0, "y": 0})
        block.connections = data.get("connections", [])
        return block
    
    def execute(self, context: Dict) -> Dict:
        """
        Execute this block's logic.
        
        Args:
            context: Workflow execution context with variables
            
        Returns:
            Updated context
        """
        # Override in subclasses
        return context


class TriggerBlock(WorkflowBlock):
    """Trigger block that starts a workflow."""
    
    def __init__(self, trigger_type: TriggerType, config: Dict = None):
        """Initialize trigger block."""
        super().__init__(BlockType.TRIGGER, f"When {trigger_type.value}", config)
        self.trigger_type = trigger_type
    
    def check_trigger(self, event_data: Dict) -> bool:
        """
        Check if this trigger should fire.
        
        Args:
            event_data: Event information
            
        Returns:
            True if trigger conditions met
        """
        # Example trigger checks
        if self.trigger_type == TriggerType.VOICE_COMMAND:
            command = self.config.get("command", "").lower()
            spoken = event_data.get("spoken", "").lower()
            return command in spoken
        
        elif self.trigger_type == TriggerType.TIME_SCHEDULE:
            # Check if current time matches schedule
            schedule = self.config.get("schedule", "")
            # Implement time matching logic
            return True  # Simplified
        
        elif self.trigger_type == TriggerType.FILE_CHANGE:
            path = self.config.get("path", "")
            changed_file = event_data.get("file_path", "")
            return path in changed_file
        
        return False


class ActionBlock(WorkflowBlock):
    """Action block that performs an operation."""
    
    def __init__(self, action_type: ActionType, config: Dict = None):
        """Initialize action block."""
        super().__init__(BlockType.ACTION, f"Do {action_type.value}", config)
        self.action_type = action_type
    
    def execute(self, context: Dict) -> Dict:
        """Execute the action."""
        logger.info(f"🎬 Executing: {self.name}")
        
        try:
            if self.action_type == ActionType.SEND_NOTIFICATION:
                self._send_notification(context)
            
            elif self.action_type == ActionType.OPEN_APP:
                self._open_app(context)
            
            elif self.action_type == ActionType.RUN_COMMAND:
                self._run_command(context)
            
            elif self.action_type == ActionType.PLAY_SOUND:
                self._play_sound(context)
            
            # Add more action handlers...
            
            context["last_action"] = self.name
            context["success"] = True
            
        except Exception as e:
            logger.error(f"Error executing action: {e}")
            context["success"] = False
            context["error"] = str(e)
        
        return context
    
    def _send_notification(self, context: Dict):
        """Send a notification."""
        title = self.config.get("title", "JARVIS")
        message = self.config.get("message", "")
        
        # Replace variables in message
        message = self._replace_variables(message, context)
        
        logger.info(f"📢 Notification: {title} - {message}")
        # Actual notification implementation would go here
    
    def _open_app(self, context: Dict):
        """Open an application."""
        app_name = self.config.get("app_name", "")
        logger.info(f"🚀 Opening: {app_name}")
        # Implementation to open app
    
    def _run_command(self, context: Dict):
        """Run a system command."""
        command = self.config.get("command", "")
        command = self._replace_variables(command, context)
        logger.info(f"⚡ Running: {command}")
        # Command execution implementation
    
    def _play_sound(self, context: Dict):
        """Play a sound file."""
        sound_file = self.config.get("sound_file", "")
        logger.info(f"🔊 Playing: {sound_file}")
        # Sound playing implementation
    
    def _replace_variables(self, text: str, context: Dict) -> str:
        """Replace {{variable}} placeholders with values from context."""
        import re
        
        def replace(match):
            var_name = match.group(1)
            return str(context.get(var_name, f"{{{{var_name}}}}"))
        
        return re.sub(r'\{\{(\w+)\}\}', replace, text)


class ConditionBlock(WorkflowBlock):
    """Condition block for if/else logic."""
    
    def __init__(self, condition: str, config: Dict = None):
        """Initialize condition block."""
        super().__init__(BlockType.CONDITION, f"If {condition}", config)
        self.condition = condition
        self.true_branch: List[str] = []   # Block IDs for true path
        self.false_branch: List[str] = []  # Block IDs for false path
    
    def evaluate(self, context: Dict) -> bool:
        """
        Evaluate the condition.
        
        Args:
            context: Workflow context
            
        Returns:
            True if condition met
        """
        # Simple condition evaluation
        operator = self.config.get("operator", "equals")
        left = self.config.get("left", "")
        right = self.config.get("right", "")
        
        # Get actual values from context if variables
        left_val = context.get(left, left)
        right_val = context.get(right, right)
        
        if operator == "equals":
            return left_val == right_val
        elif operator == "greater_than":
            return float(left_val) > float(right_val)
        elif operator == "less_than":
            return float(left_val) < float(right_val)
        elif operator == "contains":
            return str(right_val) in str(left_val)
        
        return False


class Workflow:
    """A complete automation workflow."""
    
    def __init__(self, name: str, description: str = ""):
        """Initialize a workflow."""
        self.id = str(uuid.uuid4())
        self.name = name
        self.description = description
        self.blocks: Dict[str, WorkflowBlock] = {}
        self.trigger_block_id: Optional[str] = None
        
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
        self.enabled = True
        self.run_count = 0
        
        self.tags: List[str] = []
        self.author = "local"
        self.shared = False
    
    def add_block(self, block: WorkflowBlock) -> str:
        """Add a block to the workflow."""
        self.blocks[block.id] = block
        
        if block.block_type == BlockType.TRIGGER:
            self.trigger_block_id = block.id
        
        self.updated_at = datetime.now().isoformat()
        return block.id
    
    def connect_blocks(self, from_id: str, to_id: str):
        """Connect two blocks."""
        if from_id in self.blocks and to_id in self.blocks:
            self.blocks[from_id].connections.append(to_id)
    
    def execute(self, trigger_data: Dict = None) -> Dict:
        """
        Execute the workflow.
        
        Args:
            trigger_data: Data from the trigger event
            
        Returns:
            Execution result
        """
        if not self.enabled:
            return {"success": False, "error": "Workflow disabled"}
        
        if not self.trigger_block_id:
            return {"success": False, "error": "No trigger block"}
        
        logger.info(f"▶️ Executing workflow: {self.name}")
        
        # Initialize context
        context = {
            "workflow_id": self.id,
            "trigger_data": trigger_data or {},
            "variables": {},
            "execution_time": datetime.now().isoformat(),
        }
        
        # Execute blocks in order
        current_id = self.trigger_block_id
        executed_blocks = []
        
        while current_id:
            if current_id in executed_blocks:
                # Prevent infinite loops
                break
            
            block = self.blocks.get(current_id)
            if not block:
                break
            
            executed_blocks.append(current_id)
            
            # Execute block
            if block.block_type == BlockType.CONDITION:
                # Handle branching
                condition_block = block
                if condition_block.evaluate(context):
                    current_id = condition_block.true_branch[0] if condition_block.true_branch else None
                else:
                    current_id = condition_block.false_branch[0] if condition_block.false_branch else None
            else:
                # Regular block execution
                context = block.execute(context)
                
                # Get next block
                current_id = block.connections[0] if block.connections else None
        
        self.run_count += 1
        
        result = {
            "success": context.get("success", True),
            "blocks_executed": len(executed_blocks),
            "context": context,
        }
        
        logger.info(f"✅ Workflow complete: {len(executed_blocks)} blocks executed")
        return result
    
    def to_dict(self) -> Dict:
        """Convert workflow to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "blocks": {
                block_id: block.to_dict()
                for block_id, block in self.blocks.items()
            },
            "trigger_block_id": self.trigger_block_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "enabled": self.enabled,
            "run_count": self.run_count,
            "tags": self.tags,
            "author": self.author,
            "shared": self.shared,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Workflow':
        """Create workflow from dictionary."""
        workflow = cls(data["name"], data.get("description", ""))
        workflow.id = data["id"]
        workflow.created_at = data.get("created_at", datetime.now().isoformat())
        workflow.updated_at = data.get("updated_at", workflow.created_at)
        workflow.enabled = data.get("enabled", True)
        workflow.run_count = data.get("run_count", 0)
        workflow.tags = data.get("tags", [])
        workflow.author = data.get("author", "local")
        workflow.shared = data.get("shared", False)
        workflow.trigger_block_id = data.get("trigger_block_id")
        
        # Reconstruct blocks
        for block_id, block_data in data.get("blocks", {}).items():
            block = WorkflowBlock.from_dict(block_data)
            workflow.blocks[block_id] = block
        
        return workflow


class WorkflowStudio:
    """
    Visual workflow builder and manager.
    """
    
    def __init__(self, workflows_dir: Path = None):
        """Initialize the workflow studio."""
        logger.info("⚙️ Initializing Workflow Studio...")
        
        self.workflows_dir = workflows_dir or Path("data/workflows")
        self.workflows_dir.mkdir(parents=True, exist_ok=True)
        
        self.workflows: Dict[str, Workflow] = {}
        self.templates: Dict[str, Workflow] = {}
        
        # Load workflows
        self._load_workflows()
        self._load_templates()
        
        logger.info(f"✅ Workflow Studio initialized ({len(self.workflows)} workflows)")
    
    def _load_workflows(self):
        """Load saved workflows."""
        for file_path in self.workflows_dir.glob("*.json"):
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                    workflow = Workflow.from_dict(data)
                    self.workflows[workflow.id] = workflow
            except Exception as e:
                logger.error(f"Error loading workflow {file_path}: {e}")
    
    def _load_templates(self):
        """Load workflow templates."""
        self.templates = {
            "good_night": self._create_good_night_template(),
            "morning_routine": self._create_morning_routine_template(),
            "focus_mode": self._create_focus_mode_template(),
        }
    
    def _create_good_night_template(self) -> Workflow:
        """Create 'Good Night' workflow template."""
        workflow = Workflow(
            name="Good Night Routine",
            description="When you say 'Good Night', activate night mode and prepare for sleep"
        )
        
        # Trigger: Voice command
        trigger = TriggerBlock(
            TriggerType.VOICE_COMMAND,
            {"command": "good night"}
        )
        trigger.position = {"x": 100, "y": 100}
        trigger_id = workflow.add_block(trigger)
        
        # Action 1: Close browsers
        action1 = ActionBlock(
            ActionType.CLOSE_APP,
            {"app_name": "chrome.exe"}
        )
        action1.position = {"x": 100, "y": 200}
        action1_id = workflow.add_block(action1)
        workflow.connect_blocks(trigger_id, action1_id)
        
        # Action 2: Dim screen
        action2 = ActionBlock(
            ActionType.SET_BRIGHTNESS,
            {"level": 20}
        )
        action2.position = {"x": 100, "y": 300}
        action2_id = workflow.add_block(action2)
        workflow.connect_blocks(action1_id, action2_id)
        
        # Action 3: Play calming music
        action3 = ActionBlock(
            ActionType.PLAY_SOUND,
            {"sound_file": "calming_sleep_sounds.mp3"}
        )
        action3.position = {"x": 100, "y": 400}
        action3_id = workflow.add_block(action3)
        workflow.connect_blocks(action2_id, action3_id)
        
        # Action 4: Notification
        action4 = ActionBlock(
            ActionType.SEND_NOTIFICATION,
            {"title": "Good Night", "message": "Sleep well! 😴"}
        )
        action4.position = {"x": 100, "y": 500}
        action4_id = workflow.add_block(action4)
        workflow.connect_blocks(action3_id, action4_id)
        
        workflow.tags = ["sleep", "routine", "voice"]
        return workflow
    
    def _create_morning_routine_template(self) -> Workflow:
        """Create 'Morning Routine' workflow template."""
        workflow = Workflow(
            name="Morning Routine",
            description="Start your day with an organized workspace"
        )
        
        # Implementation similar to good_night
        workflow.tags = ["morning", "routine", "productivity"]
        return workflow
    
    def _create_focus_mode_template(self) -> Workflow:
        """Create 'Focus Mode' workflow template."""
        workflow = Workflow(
            name="Focus Mode",
            description="Block distractions and optimize for deep work"
        )
        
        workflow.tags = ["focus", "productivity"]
        return workflow
    
    def create_workflow(self, name: str, description: str = "") -> Workflow:
        """Create a new workflow."""
        workflow = Workflow(name, description)
        self.workflows[workflow.id] = workflow
        return workflow
    
    def save_workflow(self, workflow_id: str):
        """Save a workflow to disk."""
        workflow = self.workflows.get(workflow_id)
        if not workflow:
            return
        
        file_path = self.workflows_dir / f"{workflow.id}.json"
        with open(file_path, 'w') as f:
            json.dump(workflow.to_dict(), f, indent=2)
        
        logger.info(f"💾 Workflow saved: {workflow.name}")
    
    def execute_workflow(self, workflow_id: str, trigger_data: Dict = None) -> Dict:
        """Execute a workflow."""
        workflow = self.workflows.get(workflow_id)
        if not workflow:
            return {"success": False, "error": "Workflow not found"}
        
        return workflow.execute(trigger_data)
    
    def get_workflow_from_template(self, template_name: str) -> Optional[Workflow]:
        """Create a workflow from a template."""
        template = self.templates.get(template_name)
        if not template:
            return None
        
        # Create copy of template
        workflow_data = template.to_dict()
        workflow_data["id"] = str(uuid.uuid4())  # New ID
        workflow_data["name"] = f"{template.name} (Copy)"
        
        workflow = Workflow.from_dict(workflow_data)
        self.workflows[workflow.id] = workflow
        
        return workflow
    
    def export_workflow(self, workflow_id: str, file_path: Path):
        """Export workflow for sharing."""
        workflow = self.workflows.get(workflow_id)
        if not workflow:
            return
        
        workflow.shared = True
        with open(file_path, 'w') as f:
            json.dump(workflow.to_dict(), f, indent=2)
        
        logger.info(f"📤 Workflow exported: {file_path}")
    
    def import_workflow(self, file_path: Path) -> Optional[Workflow]:
        """Import a shared workflow."""
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                workflow = Workflow.from_dict(data)
                
                # New ID to avoid conflicts
                workflow.id = str(uuid.uuid4())
                workflow.author = "imported"
                
                self.workflows[workflow.id] = workflow
                self.save_workflow(workflow.id)
                
                logger.info(f"📥 Workflow imported: {workflow.name}")
                return workflow
                
        except Exception as e:
            logger.error(f"Error importing workflow: {e}")
            return None


def demo_workflow_studio():
    """Demo the workflow studio."""
    print("\n" + "="*70)
    print("⚙️ WORKFLOW STUDIO DEMO")
    print("="*70 + "\n")
    
    studio = WorkflowStudio()
    
    # Show templates
    print("📚 AVAILABLE TEMPLATES:")
    for name, template in studio.templates.items():
        print(f"   • {template.name}")
        print(f"     {template.description}")
        print(f"     Tags: {', '.join(template.tags)}")
        print(f"     Blocks: {len(template.blocks)}")
    
    # Create workflow from template
    print("\n\n🎬 CREATING 'GOOD NIGHT' WORKFLOW:")
    workflow = studio.get_workflow_from_template("good_night")
    print(f"   Name: {workflow.name}")
    print(f"   Blocks: {len(workflow.blocks)}")
    
    # Show workflow structure
    print(f"\n   Workflow Structure:")
    for block_id, block in workflow.blocks.items():
        print(f"      → {block.name}")
        if block.connections:
            print(f"        Connects to: {len(block.connections)} blocks")
    
    # Execute workflow
    print("\n\n▶️ EXECUTING WORKFLOW:")
    result = studio.execute_workflow(workflow.id, {"spoken": "good night jarvis"})
    print(f"   Success: {result['success']}")
    print(f"   Blocks Executed: {result['blocks_executed']}")
    
    # Save workflow
    print("\n\n💾 SAVING WORKFLOW:")
    studio.save_workflow(workflow.id)
    print(f"   Saved to: {studio.workflows_dir / workflow.id}.json")
    
    print("\n✅ Workflow Studio Demo Complete!\n")


if __name__ == "__main__":
    demo_workflow_studio()

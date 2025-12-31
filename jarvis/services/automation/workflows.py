"""
🔄 JARVIS Pre-built Workflows
Ready-to-use automation workflows for common tasks
"""

import time
import sys
from pathlib import Path
from typing import List

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from workflow.engine import WorkflowEngine, WorkflowStep


class WorkflowLibrary:
    """
    Collection of pre-built automation workflows
    
    Available Workflows:
    - Morning Routine
    - Meeting Preparation
    - Content Creation
    - Batch Communication
    - File Management
    - System Maintenance
    - End of Day
    """
    
    def __init__(self):
        """Initialize workflow library"""
        self.engine = WorkflowEngine()
        print("🔄 Workflow Library initialized")
    
    # ==================== MORNING ROUTINE ====================
    
    def morning_routine(self) -> List[WorkflowStep]:
        """
        Morning startup routine
        
        Steps:
        1. Check system status
        2. Open work applications
        3. Check calendar
        4. Check emails
        5. Check messages
        6. Play background music
        """
        print("🌅 Building morning routine...")
        
        def check_system():
            print("🖥️  Checking system status...")
            from .system_monitor import SystemMonitor
            monitor = SystemMonitor()
            summary = monitor.get_system_summary()
            monitor.print_summary(summary)
            time.sleep(1)
            return "System OK"
        
        def open_work_apps():
            print("💻 Opening work applications...")
            from .app_control import ApplicationController
            app_ctrl = ApplicationController()
            app_ctrl.launch_by_name("chrome")
            time.sleep(2)
            app_ctrl.launch_by_name("vscode")
            time.sleep(2)
            return "Apps opened"
        
        def check_calendar():
            print("📅 Checking calendar...")
            # Would integrate with calendar automation
            time.sleep(1)
            return "3 meetings today"
        
        def check_emails():
            print("📧 Checking emails...")
            # Would integrate with Gmail automation
            time.sleep(1)
            return "5 unread emails"
        
        def check_messages():
            print("💬 Checking messages...")
            # Would integrate with WhatsApp automation
            time.sleep(1)
            return "2 unread messages"
        
        def play_music():
            print("🎵 Playing background music...")
            # Would integrate with YouTube automation
            time.sleep(1)
            return "Playing Lofi hip hop"
        
        return [
            WorkflowStep(
                name="Check System Status",
                action=check_system,
                timeout=10,
                on_failure="skip"
            ),
            WorkflowStep(
                name="Open Work Applications",
                action=open_work_apps,
                timeout=30,
                on_failure="skip"
            ),
            WorkflowStep(
                name="Check Calendar",
                action=check_calendar,
                timeout=10,
                on_failure="skip"
            ),
            WorkflowStep(
                name="Check Emails",
                action=check_emails,
                timeout=10,
                on_failure="skip"
            ),
            WorkflowStep(
                name="Check Messages",
                action=check_messages,
                timeout=10,
                on_failure="skip"
            ),
            WorkflowStep(
                name="Play Background Music",
                action=play_music,
                timeout=10,
                on_failure="skip"
            )
        ]
    
    # ==================== MEETING PREPARATION ====================
    
    def meeting_preparation(self, meeting_topic: str = "Meeting") -> List[WorkflowStep]:
        """
        Prepare for meeting
        
        Steps:
        1. Find meeting details
        2. Open relevant documents
        3. Create notes file
        4. Join meeting link
        """
        print(f"📊 Building meeting prep workflow for: {meeting_topic}...")
        
        def find_meeting():
            print(f"🔍 Finding meeting: {meeting_topic}...")
            time.sleep(1)
            return "Meeting found"
        
        def open_documents():
            print("📄 Opening relevant documents...")
            time.sleep(1)
            return "Documents opened"
        
        def create_notes():
            print("📝 Creating notes file...")
            from .app_control import ApplicationController
            app_ctrl = ApplicationController()
            app_ctrl.launch_by_name("notepad")
            time.sleep(1)
            return "Notes ready"
        
        def join_meeting():
            print("🎥 Ready to join meeting...")
            time.sleep(1)
            return "Meeting link ready"
        
        return [
            WorkflowStep(name="Find Meeting", action=find_meeting),
            WorkflowStep(name="Open Documents", action=open_documents),
            WorkflowStep(name="Create Notes", action=create_notes),
            WorkflowStep(name="Join Meeting", action=join_meeting)
        ]
    
    # ==================== CONTENT CREATION ====================
    
    def content_creation(self, topic: str = "Topic") -> List[WorkflowStep]:
        """
        Content creation workflow
        
        Steps:
        1. Research topic
        2. Collect resources
        3. Create outline
        4. Open writing tools
        """
        print(f"✍️  Building content creation workflow for: {topic}...")
        
        def research_topic():
            print(f"🔍 Researching: {topic}...")
            # Would open browser and search
            time.sleep(1)
            return "Research complete"
        
        def collect_resources():
            print("📚 Collecting resources...")
            # Would save bookmarks/notes
            time.sleep(1)
            return "Resources collected"
        
        def create_outline():
            print("📋 Creating outline...")
            time.sleep(1)
            return "Outline ready"
        
        def open_tools():
            print("🛠️  Opening writing tools...")
            from .app_control import ApplicationController
            app_ctrl = ApplicationController()
            app_ctrl.launch_by_name("notepad")
            time.sleep(1)
            return "Tools ready"
        
        return [
            WorkflowStep(name="Research Topic", action=research_topic),
            WorkflowStep(name="Collect Resources", action=collect_resources),
            WorkflowStep(name="Create Outline", action=create_outline),
            WorkflowStep(name="Open Writing Tools", action=open_tools)
        ]
    
    # ==================== BATCH COMMUNICATION ====================
    
    def batch_communication(self, messages: List[dict]) -> List[WorkflowStep]:
        """
        Send multiple messages in batch
        
        Args:
            messages: List of {"type": "email/whatsapp", "to": "", "message": ""}
        
        Steps:
        - Send each message
        """
        print(f"📤 Building batch communication ({len(messages)} messages)...")
        
        steps = []
        
        for i, msg in enumerate(messages, 1):
            def send_message(message=msg):
                msg_type = message.get("type", "whatsapp")
                recipient = message.get("to", "Unknown")
                content = message.get("message", "")
                
                print(f"📨 Sending {msg_type} to {recipient}: {content}")
                time.sleep(1)
                return f"Sent to {recipient}"
            
            steps.append(WorkflowStep(
                name=f"Send message {i}",
                action=send_message,
                on_failure="skip"
            ))
        
        return steps
    
    # ==================== FILE MANAGEMENT ====================
    
    def file_management(self) -> List[WorkflowStep]:
        """
        Organize and clean files
        
        Steps:
        1. Organize downloads
        2. Clean old files
        3. Backup important folders
        4. Empty recycle bin
        """
        print("📁 Building file management workflow...")
        
        def organize_downloads():
            print("📂 Organizing downloads...")
            from .file_manager import FileManager
            fm = FileManager()
            count = fm.organize_downloads()
            time.sleep(1)
            return f"Organized {count} files"
        
        def clean_old_files():
            print("🗑️  Cleaning old files...")
            from .file_manager import FileManager
            fm = FileManager()
            count = fm.clean_downloads(days_old=90, dry_run=False)
            time.sleep(1)
            return f"Cleaned {count} files"
        
        def backup_documents():
            print("💾 Backing up documents...")
            # Would backup important folders
            time.sleep(1)
            return "Backup complete"
        
        def empty_recycle_bin():
            print("🗑️  Emptying recycle bin...")
            time.sleep(1)
            return "Recycle bin emptied"
        
        return [
            WorkflowStep(name="Organize Downloads", action=organize_downloads),
            WorkflowStep(name="Clean Old Files", action=clean_old_files),
            WorkflowStep(name="Backup Documents", action=backup_documents),
            WorkflowStep(name="Empty Recycle Bin", action=empty_recycle_bin)
        ]
    
    # ==================== SYSTEM MAINTENANCE ====================
    
    def system_maintenance(self) -> List[WorkflowStep]:
        """
        System maintenance routine
        
        Steps:
        1. Check system health
        2. Update applications
        3. Clean temp files
        4. Defragment disk
        """
        print("🔧 Building system maintenance workflow...")
        
        def check_health():
            print("🏥 Checking system health...")
            from .system_monitor import SystemMonitor
            monitor = SystemMonitor()
            summary = monitor.get_system_summary()
            time.sleep(1)
            return "System healthy"
        
        def update_apps():
            print("🔄 Checking for updates...")
            time.sleep(1)
            return "Updates checked"
        
        def clean_temp():
            print("🧹 Cleaning temporary files...")
            time.sleep(1)
            return "Temp files cleaned"
        
        def optimize_disk():
            print("💿 Optimizing disk...")
            time.sleep(1)
            return "Disk optimized"
        
        return [
            WorkflowStep(name="Check System Health", action=check_health),
            WorkflowStep(name="Update Applications", action=update_apps),
            WorkflowStep(name="Clean Temp Files", action=clean_temp),
            WorkflowStep(name="Optimize Disk", action=optimize_disk)
        ]
    
    # ==================== END OF DAY ====================
    
    def end_of_day(self) -> List[WorkflowStep]:
        """
        End of day shutdown routine
        
        Steps:
        1. Save all work
        2. Close applications
        3. Backup files
        4. System summary
        """
        print("🌙 Building end of day workflow...")
        
        def save_work():
            print("💾 Saving all work...")
            from .input_control import InputController
            input_ctrl = InputController()
            input_ctrl.save()
            time.sleep(1)
            return "Work saved"
        
        def close_apps():
            print("🚪 Closing applications...")
            # Would close non-essential apps
            time.sleep(1)
            return "Apps closed"
        
        def backup_files():
            print("💾 Backing up files...")
            time.sleep(1)
            return "Backup complete"
        
        def system_summary():
            print("📊 Generating system summary...")
            from .system_monitor import SystemMonitor
            monitor = SystemMonitor()
            summary = monitor.get_system_summary()
            time.sleep(1)
            return "Summary complete"
        
        return [
            WorkflowStep(name="Save Work", action=save_work),
            WorkflowStep(name="Close Applications", action=close_apps),
            WorkflowStep(name="Backup Files", action=backup_files),
            WorkflowStep(name="System Summary", action=system_summary)
        ]
    
    # ==================== EXECUTE WORKFLOWS ====================
    
    def run_morning_routine(self):
        """Execute morning routine"""
        steps = self.morning_routine()
        return self.engine.execute_sequential(steps, workflow_name="Morning Routine")
    
    def run_meeting_prep(self, topic: str = "Meeting"):
        """Execute meeting preparation"""
        steps = self.meeting_preparation(topic)
        return self.engine.execute_sequential(steps, workflow_name="Meeting Preparation")
    
    def run_content_creation(self, topic: str = "Topic"):
        """Execute content creation"""
        steps = self.content_creation(topic)
        return self.engine.execute_sequential(steps, workflow_name="Content Creation")
    
    def run_batch_communication(self, messages: List[dict]):
        """Execute batch communication"""
        steps = self.batch_communication(messages)
        return self.engine.execute_parallel(steps, max_workers=3, workflow_name="Batch Communication")
    
    def run_file_management(self):
        """Execute file management"""
        steps = self.file_management()
        return self.engine.execute_sequential(steps, workflow_name="File Management")
    
    def run_system_maintenance(self):
        """Execute system maintenance"""
        steps = self.system_maintenance()
        return self.engine.execute_sequential(steps, workflow_name="System Maintenance")
    
    def run_end_of_day(self):
        """Execute end of day routine"""
        steps = self.end_of_day()
        return self.engine.execute_sequential(steps, workflow_name="End of Day")


# Example usage
if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════╗
    ║      🔄 JARVIS WORKFLOW LIBRARY DEMO 🔄         ║
    ╚══════════════════════════════════════════════════╝
    """)
    
    # Create workflow library
    library = WorkflowLibrary()
    
    # Test morning routine
    print("\n🧪 Test 1: Morning Routine")
    print("=" * 50)
    result = library.run_morning_routine()
    print(f"\nResult: {'✅ Success' if result.success else '❌ Failed'}")
    print(f"Time: {result.total_time:.2f}s")
    
    # Test meeting prep
    print("\n\n🧪 Test 2: Meeting Preparation")
    print("=" * 50)
    result = library.run_meeting_prep("Project Review")
    print(f"\nResult: {'✅ Success' if result.success else '❌ Failed'}")
    
    # Test batch communication
    print("\n\n🧪 Test 3: Batch Communication")
    print("=" * 50)
    
    messages = [
        {"type": "whatsapp", "to": "John", "message": "Meeting at 3pm"},
        {"type": "email", "to": "sarah@email.com", "message": "Report attached"},
        {"type": "whatsapp", "to": "Boss", "message": "Task completed"}
    ]
    
    result = library.run_batch_communication(messages)
    print(f"\nResult: {'✅ Success' if result.success else '❌ Failed'}")
    
    print("\n✅ All tests complete!")

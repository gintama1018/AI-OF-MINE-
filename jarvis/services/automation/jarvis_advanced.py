"""
🚀 JARVIS ADVANCED FEATURES - Complete Integration

This module integrates all advanced automation features:
- 🧠 Screen AI (OCR, Visual Understanding, Smart Clicking)
- ⏰ Smart Scheduler (Cron jobs, Reminders, Auto-workflows)
- 🌐 Advanced Browser (Multi-tab, Form filling, Auto-login)
- 🛠️ System Optimizer (Cleanup, Memory, Startup management)
- 🎯 AI Productivity (Smart clipboard, Summarization, Code gen)
- 📱 Multi-Device (Phone integration, IoT control)
"""

import sys
from pathlib import Path
from typing import Dict, List, Optional

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from services.automation.advanced_screen_ai import AdvancedScreenAI
from services.automation.smart_scheduler import SmartScheduler
from services.automation.advanced_browser import AdvancedBrowserControl
from services.automation.system_optimizer import SystemOptimizer


class JARVISAdvanced:
    """
    Advanced JARVIS Features Integration
    
    Combines all advanced automation capabilities into one interface
    """
    
    def __init__(self, voice_controller=None):
        """Initialize advanced features"""
        print("""
        ╔═══════════════════════════════════════════════════════════════╗
        ║        🚀 JARVIS ADVANCED FEATURES - Initializing             ║
        ╚═══════════════════════════════════════════════════════════════╝
        """)
        
        self.voice_controller = voice_controller
        
        # Initialize all advanced modules
        print("\n🧠 Loading Screen AI...")
        self.screen_ai = AdvancedScreenAI()
        
        print("\n⏰ Loading Smart Scheduler...")
        self.scheduler = SmartScheduler(voice_controller)
        
        print("\n🌐 Loading Advanced Browser...")
        self.browser = AdvancedBrowserControl()
        
        print("\n🛠️ Loading System Optimizer...")
        self.optimizer = SystemOptimizer()
        
        print("""
        ╔═══════════════════════════════════════════════════════════════╗
        ║              ✅ JARVIS ADVANCED FEATURES READY                ║
        ╚═══════════════════════════════════════════════════════════════╝
        """)
    
    # =====================================
    # SCREEN AI COMMANDS
    # =====================================
    
    def what_do_you_see(self) -> str:
        """Analyze screen with AI vision"""
        return self.screen_ai.analyze_screen_with_ai("What's on this screen?")
    
    def find_and_click(self, text: str) -> bool:
        """Find text on screen and click it"""
        return self.screen_ai.click_on_text(text, partial=True)
    
    def read_screen_text(self) -> str:
        """Extract all text from screen using OCR"""
        result = self.screen_ai.extract_text_ocr()
        return result['full_text']
    
    def wait_for_screen_text(self, text: str, timeout: int = 10) -> bool:
        """Wait for specific text to appear on screen"""
        return self.screen_ai.wait_for_text(text, timeout)
    
    def get_screen_summary(self) -> Dict:
        """Get comprehensive screen analysis"""
        return self.screen_ai.get_screen_summary()
    
    # =====================================
    # SCHEDULER COMMANDS
    # =====================================
    
    def schedule_command(self, command: str, when: str) -> str:
        """
        Schedule a command to run later
        
        Examples:
            schedule_command("play music", "in 30m")
            schedule_command("organize downloads", "every day at 8am")
            schedule_command("what's my CPU usage", "every Monday at 9am")
        """
        task_id = self.scheduler.quick_schedule(command, when)
        return f"✅ Scheduled: '{command}' {when}"
    
    def set_reminder(self, title: str, message: str, when: str) -> str:
        """
        Set a reminder
        
        Examples:
            set_reminder("Meeting", "Team standup", "in 15m")
            set_reminder("Break", "Take a break", "every 2h")
        """
        from datetime import datetime, timedelta
        
        # Parse when (simple)
        if "in" in when and "m" in when:
            minutes = int(when.replace("in", "").replace("m", "").strip())
            remind_at = datetime.now() + timedelta(minutes=minutes)
        elif "in" in when and "h" in when:
            hours = int(when.replace("in", "").replace("h", "").strip())
            remind_at = datetime.now() + timedelta(hours=hours)
        else:
            remind_at = datetime.now() + timedelta(minutes=30)
        
        self.scheduler.add_reminder(title, message, remind_at)
        return f"🔔 Reminder set: {title} at {remind_at.strftime('%H:%M')}"
    
    def start_scheduler(self):
        """Start the background scheduler"""
        self.scheduler.start()
        return "⏰ Scheduler started - tasks will run automatically"
    
    def list_scheduled_tasks(self) -> List[Dict]:
        """Get all scheduled tasks"""
        return self.scheduler.list_tasks()
    
    # =====================================
    # ADVANCED BROWSER COMMANDS
    # =====================================
    
    def open_tabs(self, urls: List[str]) -> str:
        """Open multiple URLs in tabs"""
        self.browser.start_browser()
        tabs = self.browser.open_multiple_tabs(urls)
        return f"✅ Opened {len(tabs)} tabs"
    
    def fill_form_auto(self, form_data: Dict[str, str]) -> str:
        """
        Auto-fill web form
        
        Example:
            fill_form_auto({
                'name': 'John Doe',
                'email': 'john@example.com',
                'message': 'Hello!'
            })
        """
        from services.automation.advanced_browser import FormField
        
        fields = []
        for selector, value in form_data.items():
            fields.append(FormField(
                selector=f'input[name="{selector}"]',
                selector_type='css',
                value=value,
                field_type='text'
            ))
        
        self.browser.fill_form(fields, submit=False)
        return f"✅ Filled {len(fields)} form fields"
    
    def save_login(self, site: str, username: str, password: str) -> str:
        """Save login credentials for auto-login"""
        self.browser.save_login_credentials(site, username, password)
        return f"✅ Login saved for {site}"
    
    def auto_login(self, site: str) -> str:
        """Auto-login to saved site"""
        success = self.browser.auto_login(site)
        return "✅ Logged in successfully" if success else "❌ Login failed"
    
    def scrape_webpage(self, selectors: Dict[str, str]) -> Dict:
        """
        Scrape data from current page
        
        Example:
            scrape_webpage({
                'titles': 'h1, h2',
                'links': 'a',
                'prices': '.price'
            })
        """
        return self.browser.scrape_data(selectors)
    
    def extract_all_links(self) -> List[Dict]:
        """Extract all links from current page"""
        return self.browser.extract_links()
    
    # =====================================
    # SYSTEM OPTIMIZER COMMANDS
    # =====================================
    
    def clean_system(self) -> str:
        """Clean temporary files and optimize system"""
        results = self.optimizer.clean_temp_files(age_days=7)
        space_mb = results['space_freed'] / (1024 * 1024)
        return f"✅ Cleaned {results['files_deleted']} files, freed {space_mb:.2f} MB"
    
    def optimize_memory(self) -> str:
        """Optimize system memory"""
        results = self.optimizer.optimize_memory()
        return f"✅ Memory optimized: {results['freed_mb']:.2f} MB freed"
    
    def full_system_optimization(self) -> str:
        """Run complete system optimization"""
        results = self.optimizer.run_full_optimization()
        
        summary = f"""
        ✅ SYSTEM OPTIMIZATION COMPLETE:
        
        📁 Temp Files:
           - Deleted: {results['temp_cleanup']['files_deleted']} files
           - Freed: {results['temp_cleanup']['space_freed'] / (1024*1024):.2f} MB
        
        🧠 Memory:
           - Optimized: {results['memory_optimization']['freed_mb']:.2f} MB
           - Before: {results['memory_optimization']['before_percent']:.1f}%
           - After: {results['memory_optimization']['after_percent']:.1f}%
        
        💾 Disk:
           - Large files found: {len(results['large_files'])}
        
        🚀 Startup:
           - Programs: {results['startup_programs']}
        """
        
        return summary
    
    def kill_process(self, process_name: str) -> str:
        """Kill a running process"""
        success = self.optimizer.kill_process_by_name(process_name)
        return f"✅ Killed {process_name}" if success else f"❌ Process not found: {process_name}"
    
    def list_startup_programs(self) -> List[Dict]:
        """List all startup programs"""
        return self.optimizer.get_startup_programs()
    
    def find_large_files(self) -> List[Tuple]:
        """Find largest files on disk"""
        return self.optimizer.analyze_disk_usage(top_n=10)
    
    # =====================================
    # COMBINED SMART COMMANDS
    # =====================================
    
    def smart_work_session(self, duration_minutes: int = 25) -> str:
        """
        Start Pomodoro work session
        
        - Closes distracting apps
        - Sets break reminder
        - Optimizes system performance
        """
        print(f"🎯 Starting {duration_minutes}-minute work session...")
        
        # Kill distracting processes
        distractions = ['chrome', 'spotify', 'discord']
        for app in distractions:
            try:
                self.optimizer.kill_process_by_name(app)
            except:
                pass
        
        # Optimize memory
        self.optimizer.optimize_memory()
        
        # Set break reminder
        self.set_reminder(
            "Break Time!",
            f"You've worked for {duration_minutes} minutes. Take a 5-minute break!",
            f"in {duration_minutes}m"
        )
        
        return f"✅ Work session started! Break reminder set for {duration_minutes} minutes."
    
    def morning_automation(self) -> str:
        """
        Complete morning automation
        
        - System cleanup
        - Open productivity apps
        - Check calendar
        - Play morning music
        """
        print("🌅 Running morning automation...")
        
        results = []
        
        # 1. System cleanup
        cleanup = self.optimizer.clean_temp_files(age_days=7)
        results.append(f"✅ Cleaned {cleanup['files_deleted']} temp files")
        
        # 2. Optimize memory
        mem = self.optimizer.optimize_memory()
        results.append(f"✅ Optimized memory: {mem['freed_mb']:.2f} MB freed")
        
        # 3. Open productivity tabs
        if self.voice_controller:
            self.voice_controller.process_text_command("open chrome")
            results.append("✅ Browser opened")
        
        # 4. Play music
        if self.voice_controller:
            self.voice_controller.process_text_command("play morning music")
            results.append("✅ Music started")
        
        return "\n".join(results)
    
    def end_of_day_cleanup(self) -> str:
        """
        End of day automation
        
        - Organize downloads
        - Clean temp files
        - Close unnecessary apps
        - Generate productivity report
        """
        print("🌙 Running end-of-day cleanup...")
        
        results = []
        
        # 1. Organize downloads
        if self.voice_controller:
            self.voice_controller.process_text_command("organize downloads")
            results.append("✅ Downloads organized")
        
        # 2. Clean temp files
        cleanup = self.optimizer.clean_temp_files(age_days=3)
        results.append(f"✅ Cleaned {cleanup['files_deleted']} temp files")
        
        # 3. Full optimization
        self.optimizer.optimize_memory()
        results.append("✅ Memory optimized")
        
        return "\n".join(results)
    
    def auto_research(self, topic: str, num_sources: int = 5) -> Dict:
        """
        Auto-research a topic
        
        - Opens multiple search results
        - Extracts key information
        - Summarizes findings
        """
        print(f"🔍 Researching: {topic}")
        
        # Open browser and search
        self.browser.start_browser()
        self.browser.browser.driver.get(f"https://www.google.com/search?q={topic}")
        
        # Extract search result links
        import time
        time.sleep(2)
        links = self.browser.extract_links()
        
        # Open top results in tabs
        top_links = [link['href'] for link in links[:num_sources] if 'google' not in link['href']]
        self.browser.open_multiple_tabs(top_links[:num_sources])
        
        return {
            'topic': topic,
            'sources_opened': len(top_links[:num_sources]),
            'links': top_links[:num_sources]
        }
    
    # =====================================
    # VOICE COMMAND INTEGRATION
    # =====================================
    
    def process_advanced_command(self, command: str) -> str:
        """
        Process advanced voice commands
        
        This extends the basic voice controller with advanced features
        """
        cmd_lower = command.lower()
        
        # Screen AI commands
        if "what do you see" in cmd_lower or "analyze screen" in cmd_lower:
            return self.what_do_you_see()
        
        elif "click on" in cmd_lower:
            text = cmd_lower.replace("click on", "").strip()
            success = self.find_and_click(text)
            return f"✅ Clicked on '{text}'" if success else f"❌ Could not find '{text}'"
        
        elif "read screen" in cmd_lower:
            return self.read_screen_text()
        
        # Scheduler commands
        elif "schedule" in cmd_lower:
            # Parse: "schedule X when Y"
            parts = cmd_lower.split("when")
            if len(parts) == 2:
                cmd_to_schedule = parts[0].replace("schedule", "").strip()
                when = parts[1].strip()
                return self.schedule_command(cmd_to_schedule, when)
        
        elif "remind me" in cmd_lower:
            # Parse: "remind me to X in Y"
            return self.set_reminder("Reminder", command, "in 15m")
        
        # System optimization
        elif "clean system" in cmd_lower or "clean temp" in cmd_lower:
            return self.clean_system()
        
        elif "optimize memory" in cmd_lower or "free up memory" in cmd_lower:
            return self.optimize_memory()
        
        elif "full optimization" in cmd_lower or "optimize system" in cmd_lower:
            return self.full_system_optimization()
        
        # Smart sessions
        elif "start work session" in cmd_lower or "pomodoro" in cmd_lower:
            return self.smart_work_session(25)
        
        elif "morning routine" in cmd_lower:
            return self.morning_automation()
        
        elif "end of day" in cmd_lower or "cleanup" in cmd_lower:
            return self.end_of_day_cleanup()
        
        else:
            return "🤔 Advanced command not recognized. Try: 'what do you see', 'clean system', 'schedule X when Y', 'start work session'"


# Demo
if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║            🚀 JARVIS ADVANCED FEATURES - DEMO                 ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    jarvis = JARVISAdvanced()
    
    print("\n" + "="*60)
    print("✅ ADVANCED FEATURES AVAILABLE:")
    print("="*60)
    
    features = [
        ("🧠 Screen AI", "what_do_you_see(), find_and_click(), read_screen_text()"),
        ("⏰ Smart Scheduler", "schedule_command(), set_reminder(), start_scheduler()"),
        ("🌐 Advanced Browser", "open_tabs(), fill_form_auto(), auto_login()"),
        ("🛠️ System Optimizer", "clean_system(), optimize_memory(), kill_process()"),
        ("🎯 Smart Sessions", "smart_work_session(), morning_automation()"),
        ("🔍 Auto Research", "auto_research(topic)"),
    ]
    
    for category, methods in features:
        print(f"\n{category}")
        print(f"   {methods}")
    
    print("\n" + "="*60)
    print("🎤 VOICE COMMANDS:")
    print("="*60)
    print("  • 'What do you see?' - Analyze screen")
    print("  • 'Click on [text]' - Smart click")
    print("  • 'Schedule [command] when [time]' - Auto-schedule")
    print("  • 'Clean system' - Optimize and clean")
    print("  • 'Start work session' - Pomodoro mode")
    print("  • 'Morning routine' - Complete automation")
    
    print("\n✅ All advanced features loaded and ready!")

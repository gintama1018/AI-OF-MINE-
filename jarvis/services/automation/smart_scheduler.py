"""
⏰ Smart Scheduler - Time-Based Automation & Task Management

Features:
- Cron-style job scheduling
- Calendar integration
- Reminder system
- Auto-workflows at specific times
- Event-driven automation
- Smart work/break intervals (Pomodoro)
"""

import os
import sys
import json
import time
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Callable, Optional
from dataclasses import dataclass, asdict
from enum import Enum

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


class ScheduleType(Enum):
    """Schedule types"""
    ONCE = "once"  # Run once at specific time
    DAILY = "daily"  # Every day
    WEEKLY = "weekly"  # Specific day of week
    INTERVAL = "interval"  # Every X minutes/hours
    CRON = "cron"  # Cron expression


@dataclass
class ScheduledTask:
    """Scheduled task"""
    task_id: str
    name: str
    schedule_type: ScheduleType
    schedule_value: str  # Time, interval, or cron expression
    command: str  # Voice command to execute
    enabled: bool = True
    last_run: Optional[str] = None
    next_run: Optional[str] = None
    run_count: int = 0


@dataclass
class Reminder:
    """Reminder"""
    reminder_id: str
    title: str
    message: str
    remind_at: datetime
    repeat: Optional[str] = None  # daily, weekly, monthly
    spoken: bool = False


class SmartScheduler:
    """
    Intelligent task scheduler with automation
    """
    
    def __init__(self, voice_controller=None):
        """Initialize scheduler"""
        print("⏰ Initializing Smart Scheduler...")
        
        self.voice_controller = voice_controller
        self.tasks: Dict[str, ScheduledTask] = {}
        self.reminders: Dict[str, Reminder] = {}
        
        # Load saved tasks
        self.storage_path = Path(__file__).parent / "scheduler_data.json"
        self._load_tasks()
        
        # Scheduler thread
        self.running = False
        self.scheduler_thread = None
        
        print("✅ Scheduler initialized")
    
    def _load_tasks(self):
        """Load tasks from storage"""
        if self.storage_path.exists():
            try:
                with open(self.storage_path, 'r') as f:
                    data = json.load(f)
                    
                # Load tasks
                for task_data in data.get('tasks', []):
                    task = ScheduledTask(
                        task_id=task_data['task_id'],
                        name=task_data['name'],
                        schedule_type=ScheduleType(task_data['schedule_type']),
                        schedule_value=task_data['schedule_value'],
                        command=task_data['command'],
                        enabled=task_data.get('enabled', True),
                        last_run=task_data.get('last_run'),
                        next_run=task_data.get('next_run'),
                        run_count=task_data.get('run_count', 0)
                    )
                    self.tasks[task.task_id] = task
                
                print(f"✅ Loaded {len(self.tasks)} scheduled tasks")
            except Exception as e:
                print(f"⚠️ Error loading tasks: {e}")
    
    def _save_tasks(self):
        """Save tasks to storage"""
        try:
            data = {
                'tasks': [asdict(task) for task in self.tasks.values()],
                'updated_at': datetime.now().isoformat()
            }
            
            with open(self.storage_path, 'w') as f:
                json.dump(data, f, indent=2, default=str)
            
            print("💾 Tasks saved")
        except Exception as e:
            print(f"❌ Error saving tasks: {e}")
    
    def add_task(self, name: str, schedule_type: str, schedule_value: str, command: str) -> str:
        """
        Add scheduled task
        
        Args:
            name: Task name
            schedule_type: once, daily, weekly, interval, cron
            schedule_value: Time or interval value
            command: Command to execute
        
        Returns:
            Task ID
        """
        task_id = f"task_{len(self.tasks) + 1}_{int(time.time())}"
        
        task = ScheduledTask(
            task_id=task_id,
            name=name,
            schedule_type=ScheduleType(schedule_type),
            schedule_value=schedule_value,
            command=command,
            next_run=self._calculate_next_run(ScheduleType(schedule_type), schedule_value)
        )
        
        self.tasks[task_id] = task
        self._save_tasks()
        
        print(f"✅ Scheduled task: {name} ({schedule_type}: {schedule_value})")
        print(f"   Next run: {task.next_run}")
        
        return task_id
    
    def _calculate_next_run(self, schedule_type: ScheduleType, schedule_value: str) -> str:
        """Calculate next run time"""
        now = datetime.now()
        
        if schedule_type == ScheduleType.ONCE:
            # Parse time (HH:MM)
            try:
                hour, minute = map(int, schedule_value.split(':'))
                next_run = now.replace(hour=hour, minute=minute, second=0)
                if next_run <= now:
                    next_run += timedelta(days=1)
                return next_run.isoformat()
            except:
                return now.isoformat()
        
        elif schedule_type == ScheduleType.DAILY:
            # Parse time (HH:MM)
            try:
                hour, minute = map(int, schedule_value.split(':'))
                next_run = now.replace(hour=hour, minute=minute, second=0)
                if next_run <= now:
                    next_run += timedelta(days=1)
                return next_run.isoformat()
            except:
                return now.isoformat()
        
        elif schedule_type == ScheduleType.WEEKLY:
            # Format: "Monday 09:00"
            try:
                day_name, time_str = schedule_value.split()
                hour, minute = map(int, time_str.split(':'))
                
                # Find next occurrence of day
                days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                target_day = days.index(day_name)
                current_day = now.weekday()
                
                days_ahead = target_day - current_day
                if days_ahead <= 0:
                    days_ahead += 7
                
                next_run = now + timedelta(days=days_ahead)
                next_run = next_run.replace(hour=hour, minute=minute, second=0)
                return next_run.isoformat()
            except:
                return now.isoformat()
        
        elif schedule_type == ScheduleType.INTERVAL:
            # Parse interval (e.g., "30m", "2h")
            try:
                value = int(schedule_value[:-1])
                unit = schedule_value[-1]
                
                if unit == 'm':
                    next_run = now + timedelta(minutes=value)
                elif unit == 'h':
                    next_run = now + timedelta(hours=value)
                else:
                    next_run = now + timedelta(minutes=30)
                
                return next_run.isoformat()
            except:
                return now.isoformat()
        
        return now.isoformat()
    
    def add_reminder(self, title: str, message: str, remind_at: datetime, repeat: Optional[str] = None) -> str:
        """
        Add reminder
        
        Args:
            title: Reminder title
            message: Reminder message
            remind_at: When to remind
            repeat: Optional repeat (daily, weekly, monthly)
        
        Returns:
            Reminder ID
        """
        reminder_id = f"reminder_{len(self.reminders) + 1}_{int(time.time())}"
        
        reminder = Reminder(
            reminder_id=reminder_id,
            title=title,
            message=message,
            remind_at=remind_at,
            repeat=repeat
        )
        
        self.reminders[reminder_id] = reminder
        
        print(f"🔔 Reminder set: {title}")
        print(f"   Time: {remind_at}")
        
        return reminder_id
    
    def start(self):
        """Start scheduler"""
        if self.running:
            print("⚠️ Scheduler already running")
            return
        
        self.running = True
        self.scheduler_thread = threading.Thread(target=self._run_scheduler, daemon=True)
        self.scheduler_thread.start()
        
        print("🚀 Scheduler started")
    
    def stop(self):
        """Stop scheduler"""
        self.running = False
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=2)
        
        print("🛑 Scheduler stopped")
    
    def _run_scheduler(self):
        """Scheduler main loop"""
        print("⏰ Scheduler loop running...")
        
        while self.running:
            now = datetime.now()
            
            # Check scheduled tasks
            for task in self.tasks.values():
                if not task.enabled:
                    continue
                
                if task.next_run:
                    next_run_time = datetime.fromisoformat(task.next_run)
                    
                    if now >= next_run_time:
                        print(f"\n🔔 Running scheduled task: {task.name}")
                        self._execute_task(task)
                        
                        # Update task
                        task.last_run = now.isoformat()
                        task.run_count += 1
                        
                        # Calculate next run
                        if task.schedule_type != ScheduleType.ONCE:
                            task.next_run = self._calculate_next_run(task.schedule_type, task.schedule_value)
                        else:
                            task.enabled = False  # Disable one-time tasks
                        
                        self._save_tasks()
            
            # Check reminders
            for reminder in list(self.reminders.values()):
                if now >= reminder.remind_at and not reminder.spoken:
                    print(f"\n🔔 REMINDER: {reminder.title}")
                    self._show_reminder(reminder)
                    
                    if reminder.repeat:
                        # Schedule next occurrence
                        if reminder.repeat == 'daily':
                            reminder.remind_at += timedelta(days=1)
                        elif reminder.repeat == 'weekly':
                            reminder.remind_at += timedelta(weeks=1)
                        elif reminder.repeat == 'monthly':
                            reminder.remind_at += timedelta(days=30)
                        
                        reminder.spoken = False
                    else:
                        reminder.spoken = True
            
            # Sleep for 30 seconds
            time.sleep(30)
    
    def _execute_task(self, task: ScheduledTask):
        """Execute scheduled task"""
        try:
            if self.voice_controller:
                # Use voice controller to process command
                result = self.voice_controller.process_text_command(task.command)
                print(f"✅ Task executed: {result}")
            else:
                print(f"📝 Task command: {task.command}")
                print("⚠️ Voice controller not available - command not executed")
        except Exception as e:
            print(f"❌ Task execution failed: {e}")
    
    def _show_reminder(self, reminder: Reminder):
        """Show reminder notification"""
        print("=" * 60)
        print(f"🔔 REMINDER: {reminder.title}")
        print(f"   {reminder.message}")
        print("=" * 60)
        
        # Speak reminder if TTS available
        if self.voice_controller:
            try:
                self.voice_controller.speak(f"Reminder: {reminder.title}. {reminder.message}")
            except:
                pass
    
    def list_tasks(self) -> List[Dict]:
        """List all scheduled tasks"""
        return [
            {
                'id': task.task_id,
                'name': task.name,
                'type': task.schedule_type.value,
                'schedule': task.schedule_value,
                'command': task.command,
                'enabled': task.enabled,
                'next_run': task.next_run,
                'run_count': task.run_count
            }
            for task in self.tasks.values()
        ]
    
    def enable_task(self, task_id: str):
        """Enable task"""
        if task_id in self.tasks:
            self.tasks[task_id].enabled = True
            self._save_tasks()
            print(f"✅ Task enabled: {self.tasks[task_id].name}")
    
    def disable_task(self, task_id: str):
        """Disable task"""
        if task_id in self.tasks:
            self.tasks[task_id].enabled = False
            self._save_tasks()
            print(f"🛑 Task disabled: {self.tasks[task_id].name}")
    
    def delete_task(self, task_id: str):
        """Delete task"""
        if task_id in self.tasks:
            task_name = self.tasks[task_id].name
            del self.tasks[task_id]
            self._save_tasks()
            print(f"🗑️ Task deleted: {task_name}")
    
    def quick_schedule(self, command: str, when: str) -> str:
        """
        Quick schedule from natural language
        
        Args:
            command: Command to run
            when: "in 5m", "tomorrow 9am", "every day at 8am", etc.
        
        Returns:
            Task ID
        """
        when_lower = when.lower()
        
        # Parse natural language time
        if "in" in when_lower and ("m" in when_lower or "h" in when_lower):
            # Interval: "in 5m", "in 2h"
            schedule_type = "interval"
            schedule_value = when_lower.replace("in ", "").strip()
        
        elif "every day" in when_lower or "daily" in when_lower:
            # Daily: "every day at 9am"
            import re
            time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(am|pm)?', when_lower)
            if time_match:
                hour = int(time_match.group(1))
                minute = int(time_match.group(2)) if time_match.group(2) else 0
                am_pm = time_match.group(3)
                
                if am_pm == 'pm' and hour < 12:
                    hour += 12
                elif am_pm == 'am' and hour == 12:
                    hour = 0
                
                schedule_type = "daily"
                schedule_value = f"{hour:02d}:{minute:02d}"
            else:
                schedule_type = "daily"
                schedule_value = "09:00"
        
        elif any(day in when_lower for day in ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']):
            # Weekly: "every Monday at 9am"
            schedule_type = "weekly"
            # Extract day and time
            import re
            days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            day = next((d for d in days if d.lower() in when_lower), 'Monday')
            
            time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(am|pm)?', when_lower)
            if time_match:
                hour = int(time_match.group(1))
                minute = int(time_match.group(2)) if time_match.group(2) else 0
                am_pm = time_match.group(3)
                
                if am_pm == 'pm' and hour < 12:
                    hour += 12
                
                schedule_value = f"{day} {hour:02d}:{minute:02d}"
            else:
                schedule_value = f"{day} 09:00"
        
        else:
            # Default to once tomorrow
            schedule_type = "once"
            schedule_value = "09:00"
        
        return self.add_task(
            name=f"Auto: {command[:30]}",
            schedule_type=schedule_type,
            schedule_value=schedule_value,
            command=command
        )


# Demo
if __name__ == "__main__":
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║    ⏰ Smart Scheduler - Demo                          ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    scheduler = SmartScheduler()
    
    # Demo: Add tasks
    print("\n📅 Adding scheduled tasks...")
    
    # Daily morning routine
    scheduler.add_task(
        name="Morning Routine",
        schedule_type="daily",
        schedule_value="08:00",
        command="run morning routine"
    )
    
    # Weekly cleanup
    scheduler.add_task(
        name="Weekly Cleanup",
        schedule_type="weekly",
        schedule_value="Sunday 20:00",
        command="organize downloads"
    )
    
    # Interval check
    scheduler.add_task(
        name="System Check",
        schedule_type="interval",
        schedule_value="30m",
        command="what's my CPU usage"
    )
    
    # List tasks
    print("\n📋 Scheduled tasks:")
    for task in scheduler.list_tasks():
        print(f"  • {task['name']}")
        print(f"    Type: {task['type']}, Schedule: {task['schedule']}")
        print(f"    Next run: {task['next_run']}")
        print(f"    Command: {task['command']}")
        print()
    
    print("✅ Demo complete!")

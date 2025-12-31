"""
🎬 JARVIS Advanced Features - Interactive Demo

Quick showcase of all 100+ advanced features!
"""

import sys
from pathlib import Path

# Add project root
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from services.automation.jarvis_advanced import JARVISAdvanced


def main():
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║        🚀 JARVIS ADVANCED FEATURES - DEMO                     ║
    ║                                                               ║
    ║        100+ New Automation Features                           ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # Initialize
    print("🔧 Initializing JARVIS Advanced...")
    jarvis = JARVISAdvanced()
    
    print("\n" + "="*70)
    print("✅ ALL ADVANCED FEATURES LOADED!")
    print("="*70)
    
    # Interactive menu
    while True:
        print("""
╔══════════════════════════════════════════════════════════════════╗
║                    ADVANCED FEATURE MENU                         ║
╚══════════════════════════════════════════════════════════════════╝

🧠 SCREEN AI:
   1. What do you see? (AI screen analysis)
   2. Read screen text (OCR)
   3. Get screen summary

⏰ SMART SCHEDULER:
   4. Schedule a command
   5. Set a reminder
   6. Start background scheduler
   7. List scheduled tasks

🌐 ADVANCED BROWSER:
   8. Open multiple tabs
   9. Extract all links
   10. Get page info

🛠️ SYSTEM OPTIMIZER:
   11. Clean system (temp files)
   12. Optimize memory
   13. Full system optimization
   14. Find large files
   15. List startup programs

🎯 SMART SESSIONS:
   16. Start work session (Pomodoro)
   17. Morning automation
   18. End of day cleanup

🔍 AUTO RESEARCH:
   19. Auto-research topic

📝 VOICE COMMANDS:
   20. Process advanced voice command

0. Exit

        """)
        
        choice = input("Select feature (0-20): ").strip()
        
        if choice == '0':
            print("\n👋 Goodbye!")
            break
        
        print("\n" + "="*70)
        
        try:
            # SCREEN AI
            if choice == '1':
                print("🧠 Analyzing screen with AI...")
                result = jarvis.what_do_you_see()
                print(f"\n{result}")
            
            elif choice == '2':
                print("📝 Reading screen text (OCR)...")
                text = jarvis.read_screen_text()
                print(f"\n📄 Extracted Text:\n{text[:500]}...")
            
            elif choice == '3':
                print("📊 Getting screen summary...")
                summary = jarvis.get_screen_summary()
                print(f"\nWindow: {summary.get('window', 'Unknown')}")
                print(f"Screen Size: {summary.get('screen_size', 'Unknown')}")
                print(f"Text Elements: {summary.get('text_elements', 0)}")
                print(f"\nText Preview:\n{summary.get('extracted_text', '')[:300]}...")
            
            # SCHEDULER
            elif choice == '4':
                command = input("Command to schedule: ").strip()
                when = input("When? (e.g., 'in 30m', 'every day at 8am'): ").strip()
                result = jarvis.schedule_command(command, when)
                print(f"\n{result}")
            
            elif choice == '5':
                title = input("Reminder title: ").strip()
                message = input("Reminder message: ").strip()
                when = input("When? (e.g., 'in 15m'): ").strip()
                result = jarvis.set_reminder(title, message, when)
                print(f"\n{result}")
            
            elif choice == '6':
                result = jarvis.start_scheduler()
                print(f"\n{result}")
            
            elif choice == '7':
                tasks = jarvis.list_scheduled_tasks()
                print(f"\n📅 Scheduled Tasks ({len(tasks)}):")
                for task in tasks:
                    print(f"\n  • {task['name']}")
                    print(f"    Type: {task['type']}")
                    print(f"    Schedule: {task['schedule']}")
                    print(f"    Next run: {task['next_run']}")
                    print(f"    Runs: {task['run_count']}")
            
            # BROWSER
            elif choice == '8':
                urls = input("Enter URLs (comma-separated): ").strip().split(',')
                urls = [url.strip() for url in urls]
                result = jarvis.open_tabs(urls)
                print(f"\n{result}")
            
            elif choice == '9':
                print("🔗 Extracting all links...")
                links = jarvis.extract_all_links()
                print(f"\nFound {len(links)} links:")
                for i, link in enumerate(links[:10], 1):
                    print(f"  {i}. {link.get('text', 'No text')[:50]}")
                    print(f"     {link.get('href', 'No URL')}")
            
            elif choice == '10':
                if jarvis.browser.browser:
                    info = jarvis.browser.get_page_info()
                    print(f"\n📄 Page Info:")
                    print(f"  Title: {info.get('title', 'N/A')}")
                    print(f"  URL: {info.get('url', 'N/A')}")
                    print(f"  HTML Length: {info.get('html_length', 0)} chars")
                    print(f"  Cookies: {info.get('cookies_count', 0)}")
                else:
                    print("\n⚠️ Browser not started. Use feature 8 first.")
            
            # OPTIMIZER
            elif choice == '11':
                print("🧹 Cleaning system...")
                result = jarvis.clean_system()
                print(f"\n{result}")
            
            elif choice == '12':
                print("🧠 Optimizing memory...")
                result = jarvis.optimize_memory()
                print(f"\n{result}")
            
            elif choice == '13':
                print("🛠️ Running full system optimization...")
                print("This may take a minute...\n")
                result = jarvis.full_system_optimization()
                print(f"\n{result}")
            
            elif choice == '14':
                print("💾 Finding large files...")
                large_files = jarvis.find_large_files()
                print(f"\n📊 Top 10 Largest Files:")
                for i, (path, size_mb) in enumerate(large_files, 1):
                    print(f"  {i}. {Path(path).name}: {size_mb:.2f} MB")
            
            elif choice == '15':
                print("🚀 Listing startup programs...")
                programs = jarvis.list_startup_programs()
                print(f"\n📋 Startup Programs ({len(programs)}):")
                for prog in programs[:15]:
                    print(f"  • {prog['name']} ({prog['location']})")
            
            # SMART SESSIONS
            elif choice == '16':
                duration = input("Work session duration (minutes, default 25): ").strip()
                duration = int(duration) if duration else 25
                result = jarvis.smart_work_session(duration)
                print(f"\n{result}")
            
            elif choice == '17':
                print("🌅 Running morning automation...")
                result = jarvis.morning_automation()
                print(f"\n{result}")
            
            elif choice == '18':
                print("🌙 Running end of day cleanup...")
                result = jarvis.end_of_day_cleanup()
                print(f"\n{result}")
            
            # AUTO RESEARCH
            elif choice == '19':
                topic = input("Research topic: ").strip()
                num = input("Number of sources (default 5): ").strip()
                num = int(num) if num else 5
                print(f"\n🔍 Researching: {topic}...")
                result = jarvis.auto_research(topic, num)
                print(f"\n✅ Research complete!")
                print(f"  Topic: {result['topic']}")
                print(f"  Sources opened: {result['sources_opened']}")
                print(f"\n  URLs:")
                for url in result['links']:
                    print(f"    - {url}")
            
            # VOICE COMMAND
            elif choice == '20':
                command = input("Enter voice command: ").strip()
                print(f"\n🎤 Processing: '{command}'")
                result = jarvis.process_advanced_command(command)
                print(f"\n{result}")
            
            else:
                print("❌ Invalid choice. Try again.")
        
        except KeyboardInterrupt:
            print("\n\n⏸️  Interrupted")
            continue
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
        
        print("\n" + "="*70)
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Demo ended. Goodbye!")

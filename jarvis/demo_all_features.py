"""
🎬 JARVIS Complete Feature Demo
Perfect for Instagram Reels & Content Creation
Shows all voice commands in action!
"""

import requests
import time
import json
from colorama import init, Fore, Back, Style

init(autoreset=True)

BASE_URL = "http://127.0.0.1:5000"

def print_header(text):
    """Print colorful section header"""
    print("\n" + "=" * 60)
    print(f"{Fore.CYAN}{Style.BRIGHT}{text.center(60)}")
    print("=" * 60 + "\n")

def send_command(command, delay=2):
    """Send command to JARVIS and display response"""
    print(f"{Fore.YELLOW}🎤 Voice Command: {Fore.WHITE}\"{command}\"")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/command",
            json={"command": command},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            action = data.get('action', 'unknown')
            message = data.get('message', 'No response')
            
            # Color code by action type
            if action == 'desktop':
                color = Fore.MAGENTA
                icon = "🖥️"
            elif action == 'tab':
                color = Fore.BLUE
                icon = "🗂️"
            elif action == 'browser':
                color = Fore.GREEN
                icon = "🌐"
            elif action == 'launch':
                color = Fore.CYAN
                icon = "🚀"
            elif action == 'volume':
                color = Fore.YELLOW
                icon = "🔊"
            elif action == 'system':
                color = Fore.RED
                icon = "⚙️"
            else:
                color = Fore.WHITE
                icon = "✨"
            
            print(f"{color}{icon} Response: {message}")
            print(f"{Fore.GREEN}✅ Status: Success\n")
        else:
            print(f"{Fore.RED}❌ Error: HTTP {response.status_code}\n")
    
    except Exception as e:
        print(f"{Fore.RED}❌ Error: {str(e)}\n")
    
    time.sleep(delay)

def demo_virtual_desktops():
    """Demo: Virtual Desktop Control (3-finger swipe)"""
    print_header("🖥️ VIRTUAL DESKTOP CONTROL")
    print(f"{Fore.CYAN}Just like 3-finger trackpad gestures!\n")
    
    send_command("create new desktop")
    send_command("switch to next desktop")
    send_command("switch to previous desktop")
    send_command("switch to next desktop")

def demo_browser_control():
    """Demo: Browser Tab Management"""
    print_header("🗂️ BROWSER TAB CONTROL")
    
    send_command("open new tab")
    send_command("switch to tab 2")
    send_command("switch to next tab")
    send_command("switch to previous tab")
    send_command("refresh tab")

def demo_app_launching():
    """Demo: Launch Applications"""
    print_header("🚀 APP LAUNCHING")
    
    send_command("open notepad")
    time.sleep(1)
    send_command("open calculator")
    time.sleep(1)
    send_command("open chrome")

def demo_browser_automation():
    """Demo: Smart Browser Navigation"""
    print_header("🌐 SMART BROWSER AUTOMATION")
    
    send_command("open youtube")
    time.sleep(2)
    send_command("search google for artificial intelligence")
    time.sleep(2)
    send_command("open github")

def demo_system_control():
    """Demo: System Controls"""
    print_header("⚙️ SYSTEM CONTROL")
    
    send_command("increase volume")
    send_command("decrease volume")
    send_command("take screenshot")

def demo_ai_chat():
    """Demo: AI Assistant"""
    print_header("🤖 AI ASSISTANT")
    
    send_command("what is artificial intelligence")
    send_command("write a hello world program in python")
    send_command("explain quantum computing in simple terms")

def demo_window_management():
    """Demo: Window Management"""
    print_header("🪟 WINDOW MANAGEMENT")
    
    send_command("switch window")
    send_command("close tab")

def main():
    """Run complete demo"""
    print(f"""
{Fore.CYAN}{Style.BRIGHT}
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║           🎬 JARVIS - Complete Feature Demo 🎬            ║
║                                                            ║
║        Perfect for Instagram Reels & Tech Demos!          ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
""")
    
    print(f"{Fore.YELLOW}📹 Recording Tips for Instagram Reels:\n")
    print("  1. Show voice command on screen")
    print("  2. Capture the action happening")
    print("  3. Add trendy music/transitions")
    print("  4. Use text overlays for commands")
    print("  5. Show before/after in split screen\n")
    
    input(f"{Fore.GREEN}Press Enter to start the demo...")
    
    try:
        # Check if server is running
        print(f"\n{Fore.YELLOW}🔍 Checking JARVIS backend...")
        response = requests.get(f"{BASE_URL}/api/stats", timeout=5)
        print(f"{Fore.GREEN}✅ Backend is running!\n")
        time.sleep(1)
        
        # Run all demos
        demo_virtual_desktops()
        demo_browser_control()
        demo_app_launching()
        demo_browser_automation()
        demo_system_control()
        demo_ai_chat()
        demo_window_management()
        
        print_header("🎉 DEMO COMPLETE!")
        print(f"{Fore.GREEN}Perfect for your Instagram reels!")
        print(f"{Fore.CYAN}\n📱 Hashtag suggestions:")
        print("  #AI #VoiceAssistant #JARVIS #TechDemo")
        print("  #Automation #Python #CodingLife #TechReels")
        print("  #AIAssistant #VoiceControl #FutureTech\n")
        
    except requests.exceptions.ConnectionError:
        print(f"{Fore.RED}❌ Error: JARVIS backend is not running!")
        print(f"{Fore.YELLOW}Start it with: python backend_server.py\n")
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Demo interrupted by user.")
    except Exception as e:
        print(f"{Fore.RED}❌ Error: {str(e)}")

if __name__ == "__main__":
    main()

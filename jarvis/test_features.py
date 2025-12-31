"""
🎬 JARVIS Quick Feature Test
Run this to test all features for your reels!
"""

import requests
import time
from colorama import init, Fore, Style

init(autoreset=True)
BASE_URL = "http://127.0.0.1:5000"

commands = [
    ("🖥️ Virtual Desktop", "create new desktop"),
    ("➡️ Switch Desktop", "switch to next desktop"),
    ("🌐 Open YouTube", "open youtube"),
    ("🗂️ New Tab", "open new tab"),
    ("🔢 Tab Control", "switch to tab 2"),
    ("🔊 Volume Up", "increase volume"),
    ("📸 Screenshot", "take screenshot"),
    ("🚀 Launch App", "open calculator"),
    ("🔄 Refresh", "refresh tab"),
    ("❌ Close Tab", "close tab"),
]

print(f"{Fore.CYAN}{Style.BRIGHT}")
print("=" * 50)
print("  🎬 JARVIS Feature Test for Instagram Reels")
print("=" * 50)
print(Style.RESET_ALL)

# Test server connection
try:
    requests.get(f"{BASE_URL}/api/stats", timeout=3)
    print(f"{Fore.GREEN}✅ Backend connected!\n")
except:
    print(f"{Fore.RED}❌ Backend not running! Start with: python backend_server.py\n")
    exit(1)

# Run tests
print(f"{Fore.YELLOW}Running feature tests...\n")

for name, cmd in commands:
    print(f"{Fore.CYAN}{name}: {Fore.WHITE}\"{cmd}\"")
    
    try:
        r = requests.post(
            f"{BASE_URL}/api/command",
            json={"command": cmd},
            timeout=10
        )
        
        if r.status_code == 200:
            data = r.json()
            msg = data.get('message', 'Done')[:60]
            print(f"{Fore.GREEN}✅ {msg}\n")
        else:
            print(f"{Fore.RED}❌ HTTP {r.status_code}\n")
    except Exception as e:
        print(f"{Fore.RED}❌ {str(e)[:60]}\n")
    
    time.sleep(1.5)

print(f"{Fore.CYAN}{Style.BRIGHT}")
print("=" * 50)
print("  ✨ Test Complete - Ready for Reels!")
print("=" * 50)
print(Style.RESET_ALL)

print(f"\n{Fore.YELLOW}📱 Next Steps:")
print("1. Screen record while running this")
print("2. Add trending audio")
print("3. Text overlay showing commands")
print("4. Post to Instagram!")
print(f"\n{Fore.GREEN}🔥 Good luck with your reels!\n")

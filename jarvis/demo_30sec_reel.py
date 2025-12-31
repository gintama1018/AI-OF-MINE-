"""
📱 JARVIS - 30 Second Reel Demo
Quick showcase of the coolest features
Perfect for Instagram/YouTube Shorts!
"""

import requests
import time
from colorama import init, Fore, Style

init(autoreset=True)
BASE_URL = "http://127.0.0.1:5000"

def cmd(text, wait=1.5):
    """Quick command sender"""
    print(f"\n{Fore.CYAN}🎤 \"{text}\"")
    try:
        r = requests.post(f"{BASE_URL}/api/command", json={"command": text}, timeout=5)
        if r.status_code == 200:
            print(f"{Fore.GREEN}✅ {r.json().get('message', 'Done')}")
        time.sleep(wait)
    except Exception as e:
        print(f"{Fore.RED}❌ {e}")

print(f"""
{Fore.CYAN}{Style.BRIGHT}
┌─────────────────────────────────────┐
│  🎬 JARVIS - 30 Second Reel Demo   │
│     Voice-Controlled Everything!    │
└─────────────────────────────────────┘
{Style.RESET_ALL}
""")

input("Press Enter to start 30-sec demo...")

# 30-second showcase
cmd("create new desktop")           # 0-2s
cmd("open youtube")                  # 2-4s
cmd("switch to next desktop")        # 4-6s
cmd("open chrome")                   # 6-8s
cmd("open new tab")                  # 8-10s
cmd("search google for AI")          # 10-12s
cmd("switch to previous desktop")    # 12-14s
cmd("open calculator")               # 14-16s
cmd("switch to next desktop")        # 16-18s
cmd("switch to tab 2")               # 18-20s
cmd("increase volume")               # 20-22s
cmd("switch to previous desktop")    # 22-24s
cmd("take screenshot")               # 24-26s
cmd("switch to next desktop")        # 26-28s
cmd("close tab")                     # 28-30s

print(f"\n{Fore.GREEN}✨ 30-Second Demo Complete!")
print(f"{Fore.YELLOW}🔥 Perfect for Instagram Reels!\n")

"""
🚀 JARVIS LAUNCHER - Minimal Arc Reactor Edition
Quick launcher for JARVIS with minimal UI
"""

import sys
import os

# Add path
sys.path.insert(0, os.path.dirname(__file__))

print("="*60)
print("  🚀 JARVIS - MINIMAL ARC REACTOR")
print("="*60)
print("\n  Loading system...\n")

try:
    from jarvis_ultimate_working import main
    main()
except KeyboardInterrupt:
    print("\n\n👋 JARVIS offline. Goodbye!")
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()

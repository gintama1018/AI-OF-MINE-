"""
🚀 JARVIS ULTIMATE LAUNCHER - Arc Reactor + Voice + Full Automation
Main entry point for .exe compilation with complete JARVIS functionality
"""

import sys
import logging
from PyQt6.QtWidgets import QApplication

# Try to import ULTIMATE WORKING system with real automation
try:
    from jarvis_ultimate_working import JARVISUltimate
    HAS_ULTIMATE = True
except ImportError as e:
    print(f"⚠️ Ultimate WORKING system not available: {e}")
    # Fallback to Smart system
    try:
        from jarvis_smart import JarvisSmartSystem
        HAS_ULTIMATE = False
        HAS_SMART = True
    except ImportError as e2:
        print(f"⚠️ Smart system not available: {e2}")
        print("📺 Running in UI-only mode")
        from jarvis_ui_pyqt6 import JarvisUIQt
        HAS_ULTIMATE = False
        HAS_SMART = False

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    """Main entry point"""
    try:
        # Create application
        app = QApplication(sys.argv)
        app.setApplicationName("JARVIS Ultimate")
        app.setOrganizationName("JARVIS AI")
        
        if HAS_ULTIMATE:
            # ULTIMATE JARVIS with full automation
            print("🚀 Starting JARVIS ULTIMATE...")
            jarvis = JARVISUltimate(app)
        elif HAS_SMART:
            # Smart JARVIS with voice
            print("🤖 Starting JARVIS SMART...")
            jarvis = JarvisSmartSystem(app)
        else:
            # UI-only fallback
            print("📺 Starting JARVIS UI-only mode...")
            ui = JarvisUIQt()
            def on_click():
                print("🎤 Reactor clicked! (Voice system not available)")
            ui.set_click_callback(on_click)
            ui.show()
        
        # Run application
        sys.exit(app.exec())
        
    except Exception as e:
        logging.error(f"❌ JARVIS failed to start: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    main()

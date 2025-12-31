"""
🎯 JARVIS LITE - Arc Reactor GUI + Basic Mic (No heavy dependencies)
Quick test version - just UI with click callbacks
"""

import sys
import logging
from PyQt6.QtWidgets import QApplication
from jarvis_ui_pyqt6 import JarvisUIQt

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main entry point - Lite version"""
    logger.info("="*60)
    logger.info("  🤖 JARVIS LITE - Arc Reactor UI")
    logger.info("="*60)
    
    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName("JARVIS Arc Reactor")
    app.setOrganizationName("JARVIS AI")
    
    # Create UI
    ui = JarvisUIQt()
    
    # Set click callback
    def on_reactor_clicked():
        logger.info("🎤 REACTOR CLICKED - Mic would activate here!")
        ui.set_state('listening')
        
        # Simulate processing after 2 seconds
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(2000, lambda: ui.set_state('processing', command="Test command"))
        QTimer.singleShot(4000, lambda: ui.set_state('speaking', response="Test response from JARVIS"))
        QTimer.singleShot(6000, lambda: ui.set_state('idle'))
    
    ui.set_click_callback(on_reactor_clicked)
    
    logger.info("✅ UI Ready!")
    logger.info("🖱️  Click reactor = Simulate voice activation")
    logger.info("🖱️  Double-click = Toggle panels\n")
    
    # Show UI
    ui.show()
    
    # Run application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

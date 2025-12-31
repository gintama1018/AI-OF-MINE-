"""
🎨 JARVIS UI Integration Module
Connects the UI overlay with JARVIS voice processor
Shows visual feedback during conversations
"""

from jarvis_ui import JarvisUI
import time

class JarvisUIManager:
    """
    Manages JARVIS UI overlay with voice processor integration
    
    Usage (Run in main thread):
        ui_manager = JarvisUIManager()
        ui_manager.create_ui()
        
        # In voice processor callbacks:
        ui_manager.on_wake_word()
        ui_manager.on_listening()
        ui_manager.on_command("open chrome")
        ui_manager.on_response("Opening Chrome, sir")
        ui_manager.on_idle()
        
        # Periodically update UI
        ui_manager.update()
    """
    
    def __init__(self):
        self.ui = None
        self.is_running = False
    
    def create_ui(self):
        """Create the UI (must be called from main thread)"""
        if self.is_running:
            return
        
        self.is_running = True
        self.ui = JarvisUI()
    
    def update(self):
        """Update UI events (call periodically from main thread)"""
        if self.ui:
            self.ui.update_ui()
    
    def stop(self):
        """Stop the UI overlay"""
        if self.ui:
            self.ui.close()
        self.is_running = False
    
    def on_wake_word(self):
        """Wake word detected - show active state"""
        if self.ui:
            self.ui.set_active()
    
    def on_listening(self):
        """Started listening for command"""
        if self.ui:
            self.ui.set_listening()
    
    def on_command(self, command_text):
        """User command received"""
        if self.ui:
            self.ui.set_processing(command_text)
    
    def on_response(self, response_text):
        """JARVIS is speaking response"""
        if self.ui:
            self.ui.set_speaking(response_text)
    
    def on_idle(self):
        """Back to idle state"""
        if self.ui:
            self.ui.set_idle()
    
    def show_conversation(self, command_text, response_text):
        """Show complete conversation exchange"""
        if self.ui:
            self.ui.show_command(command_text, response_text)


# Example integration with voice processor
def example_integration():
    """Example showing how to integrate with voice processor"""
    
    print("🎨 JARVIS UI Manager - Integration Example")
    print("=" * 60)
    
    # Create UI manager
    ui_manager = JarvisUIManager()
    ui_manager.create_ui()
    
    print("\n✅ UI created - Simulating voice interactions...\n")
    
    # States to cycle through
    states = [
        (2.0, "1. Wake word detected...", lambda: ui_manager.on_wake_word()),
        (2.0, "2. Listening for command...", lambda: ui_manager.on_listening()),
        (3.0, "3. Command received: 'Open Chrome'", lambda: ui_manager.on_command("Open Chrome")),
        (2.0, "4. JARVIS responding...", lambda: ui_manager.on_response("Opening Chrome, sir.")),
        (3.0, "5. Listening again...", lambda: ui_manager.on_listening()),
        (2.0, "6. Command: 'Search for AI news'", lambda: ui_manager.on_command("Search for AI news")),
        (2.0, "7. JARVIS responding...", lambda: ui_manager.on_response("Searching for AI news, sir.")),
        (3.0, "8. Back to idle...", lambda: ui_manager.on_idle()),
    ]
    
    state_index = [0]
    state_timer = [time.time()]
    
    def update_states():
        """Update states and UI"""
        if state_index[0] < len(states):
            duration, message, action = states[state_index[0]]
            if time.time() - state_timer[0] >= duration:
                print(message)
                action()
                state_index[0] += 1
                state_timer[0] = time.time()
        elif state_index[0] == len(states):
            print("\n✅ Demo complete - Close the UI window\n")
            state_index[0] += 1  # Only print once
        
        # Update UI
        ui_manager.update()
        
        # Schedule next update
        if ui_manager.is_running:
            ui_manager.ui.root.after(100, update_states)
    
    # Start updates
    ui_manager.ui.root.after(100, update_states)
    
    # Run UI (blocking)
    ui_manager.ui.run()


if __name__ == "__main__":
    example_integration()

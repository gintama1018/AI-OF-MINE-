"""
🎨 JARVIS UI Overlay - Iron Man Style Interface
Transparent, sleek overlay that appears when JARVIS is active
Shows: Voice animation, command text, status indicators
"""

import tkinter as tk
from tkinter import ttk
import math
import threading
import time

class JarvisUI:
    """
    JARVIS UI Overlay - Iron Man inspired
    
    Features:
    - Transparent circular voice animation (like Siri/Alexa orb)
    - Command text display
    - Status indicators
    - Smooth animations
    - Always on top
    - Click-through background
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS")
        
        # Window settings - PIP Mode
        self.root.attributes('-topmost', True)   # Always on top (PIP!)
        self.root.attributes('-alpha', 0.92)     # Slight transparency
        self.root.overrideredirect(True)         # No title bar
        self.root.attributes('-toolwindow', True) # Doesn't show in taskbar
        
        # Make window stay on top even when other apps are active
        self.root.wm_attributes("-topmost", 1)
        
        # Cleanup flag
        self.is_closing = False
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Window size and position (bottom right - PIP style)
        self.window_width = 400
        self.window_height = 200
        self.pip_x = screen_width - self.window_width - 20  # 20px from right edge
        self.pip_y = screen_height - self.window_height - 80  # 80px from bottom (above taskbar)
        
        self.root.geometry(f"{self.window_width}x{self.window_height}+{self.pip_x}+{self.pip_y}")
        
        # Enable dragging (for PIP repositioning)
        self.drag_data = {"x": 0, "y": 0}
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.on_drag)
        
        # Dark background with rounded corners effect
        self.root.configure(bg='#0a0a0a')
        
        # Main container
        self.container = tk.Frame(self.root, bg='#0a0a0a')
        self.container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # ============================================================
        # VOICE ORB (Center - Animated Circle)
        # ============================================================
        
        self.canvas = tk.Canvas(
            self.container,
            width=120,
            height=120,
            bg='#0a0a0a',
            highlightthickness=0
        )
        self.canvas.pack(pady=(10, 15))
        
        # Create circular orb
        self.orb = self.canvas.create_oval(
            20, 20, 100, 100,
            fill='#00d4ff',
            outline='#00d4ff',
            width=2
        )
        
        # Pulse animation state
        self.pulse_size = 0
        self.pulse_direction = 1
        self.is_listening = False
        self.is_speaking = False
        
        # ============================================================
        # STATUS TEXT
        # ============================================================
        
        self.status_label = tk.Label(
            self.container,
            text="🎤 Say 'Hey Jarvis' to activate",
            font=('Segoe UI', 11, 'bold'),
            fg='#00d4ff',
            bg='#0a0a0a'
        )
        self.status_label.pack(pady=5)
        
        # ============================================================
        # COMMAND TEXT (What user said)
        # ============================================================
        
        self.command_label = tk.Label(
            self.container,
            text="",
            font=('Segoe UI', 10),
            fg='#ffffff',
            bg='#0a0a0a',
            wraplength=450
        )
        self.command_label.pack(pady=5)
        
        # ============================================================
        # RESPONSE TEXT (JARVIS response)
        # ============================================================
        
        self.response_label = tk.Label(
            self.container,
            text="",
            font=('Segoe UI', 9),
            fg='#888888',
            bg='#0a0a0a',
            wraplength=450
        )
        self.response_label.pack(pady=5)
        
        # ============================================================
        # CLOSE BUTTON (Small X in corner)
        # ============================================================
        
        self.close_btn = tk.Button(
            self.root,
            text="✕",
            command=self.close,
            font=('Segoe UI', 12, 'bold'),
            fg='#888888',
            bg='#0a0a0a',
            bd=0,
            cursor='hand2',
            activebackground='#ff4444',
            activeforeground='#ffffff'
        )
        self.close_btn.place(x=self.window_width-40, y=10, width=30, height=30)
        
        # Show the window immediately
        self.root.deiconify()
        
        # Initial update to show window
        self.root.update_idletasks()
        self.root.update()
        
        # Start animation
        self.animate_orb()
    
    def start_drag(self, event):
        """Start dragging the window (PIP repositioning)"""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
    
    def on_drag(self, event):
        """Handle window dragging (PIP movement)"""
        x = self.root.winfo_x() + event.x - self.drag_data["x"]
        y = self.root.winfo_y() + event.y - self.drag_data["y"]
        self.root.geometry(f"+{x}+{y}")
    
    def animate_orb(self):
        """Animate the voice orb (pulsing effect)"""
        if self.is_listening or self.is_speaking:
            # Active pulsing (fast)
            self.pulse_size += self.pulse_direction * 3
            if self.pulse_size >= 15:
                self.pulse_direction = -1
            elif self.pulse_size <= 0:
                self.pulse_direction = 1
            
            # Update orb size
            offset = self.pulse_size
            self.canvas.coords(
                self.orb,
                20 - offset, 20 - offset,
                100 + offset, 100 + offset
            )
            
            # Change color based on state
            if self.is_listening:
                color = '#00ff88'  # Green when listening
            elif self.is_speaking:
                color = '#00d4ff'  # Blue when speaking
            else:
                color = '#888888'  # Gray idle
            
            self.canvas.itemconfig(self.orb, fill=color, outline=color)
        else:
            # Idle slow pulse
            self.pulse_size += self.pulse_direction * 1
            if self.pulse_size >= 5:
                self.pulse_direction = -1
            elif self.pulse_size <= 0:
                self.pulse_direction = 1
            
            offset = self.pulse_size
            self.canvas.coords(
                self.orb,
                20 - offset, 20 - offset,
                100 + offset, 100 + offset
            )
            
            self.canvas.itemconfig(self.orb, fill='#00d4ff', outline='#00d4ff')
        
        # Continue animation (only if not closing)
        if not self.is_closing:
            self.root.after(50, self.animate_orb)
    
    def set_listening(self):
        """Set UI to listening state"""
        self.is_listening = True
        self.is_speaking = False
        self.status_label.config(text="🎤 Listening...", fg='#00ff88')
        self.command_label.config(text="")
        self.response_label.config(text="")
    
    def set_processing(self, command_text):
        """Set UI to processing state"""
        self.is_listening = False
        self.is_speaking = False
        self.status_label.config(text="🧠 Processing...", fg='#ffaa00')
        self.command_label.config(text=f'You: "{command_text}"')
    
    def set_speaking(self, response_text):
        """Set UI to speaking state"""
        self.is_listening = False
        self.is_speaking = True
        self.status_label.config(text="🗣️ Speaking...", fg='#00d4ff')
        self.response_label.config(text=f'JARVIS: "{response_text}"')
    
    def set_idle(self):
        """Set UI to idle state"""
        self.is_listening = False
        self.is_speaking = False
        self.status_label.config(text="💤 Say 'Hey Jarvis' to activate", fg='#888888')
        self.command_label.config(text="")
        self.response_label.config(text="")
    
    def set_active(self):
        """Set UI to active/ready state"""
        self.is_listening = False
        self.is_speaking = False
        self.status_label.config(text="✨ Ready - Speak your command", fg='#00d4ff')
    
    def show_command(self, command_text, response_text):
        """Display command and response"""
        self.command_label.config(text=f'You: "{command_text}"')
        self.response_label.config(text=f'JARVIS: "{response_text}"')
    
    def close(self):
        """Close the UI"""
        self.is_closing = True
        self.root.destroy()
    
    def run(self):
        """Start the UI (blocking) - Must be called from main thread"""
        self.root.mainloop()
    
    def update_ui(self):
        """Process UI events without blocking (call periodically)"""
        try:
            if not self.is_closing:
                self.root.update_idletasks()
                self.root.update()
        except Exception as e:
            if not self.is_closing:
                pass  # Ignore errors during shutdown


def demo_ui_states():
    """Demo showing all UI states"""
    ui = JarvisUI()
    
    # Animation state
    states = [
        (2.0, lambda: (print("State: Listening"), ui.set_listening())),
        (3.0, lambda: (print("State: Processing"), ui.set_processing("Open Chrome and search for AI news"))),
        (2.0, lambda: (print("State: Speaking"), ui.set_speaking("Opening Chrome and searching for AI news, sir."))),
        (3.0, lambda: (print("State: Listening again"), ui.set_listening())),
        (2.0, lambda: (print("State: Processing"), ui.set_processing("Play some music"))),
        (2.0, lambda: (print("State: Speaking"), ui.set_speaking("Playing your favorite playlist, sir."))),
        (3.0, lambda: (print("State: Idle"), ui.set_idle())),
    ]
    
    state_index = [0]  # Mutable to modify in nested function
    state_timer = [time.time()]
    current_duration = [2.0]  # Initial wait
    
    def update_states():
        """Update states periodically"""
        if state_index[0] < len(states):
            if time.time() - state_timer[0] >= current_duration[0]:
                duration, action = states[state_index[0]]
                action()
                current_duration[0] = duration
                state_timer[0] = time.time()
                state_index[0] += 1
        
        # Schedule next update
        ui.root.after(100, update_states)
    
    # Start state updates
    ui.root.after(100, update_states)
    
    # Run UI (blocking)
    ui.run()


if __name__ == "__main__":
    print("🎨 JARVIS UI Overlay - Demo")
    print("=" * 60)
    print("\n💡 This demo shows different UI states:")
    print("   1. Idle - Waiting for 'Hey Jarvis'")
    print("   2. Listening - Green pulsing orb")
    print("   3. Processing - Orange/yellow status")
    print("   4. Speaking - Blue pulsing orb with response")
    print("\n⚠️ The UI will cycle through states automatically")
    print("   Close the window when done\n")
    
    input("Press ENTER to start UI demo...")
    
    demo_ui_states()

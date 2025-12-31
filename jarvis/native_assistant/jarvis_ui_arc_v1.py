"""
🎨 JARVIS UI Overlay - IRON MAN ARC REACTOR STYLE
Full Tony Stark experience with glowing arc reactor and HUD elements
"""

import tkinter as tk
from tkinter import ttk
import math
import time

class JarvisUI:
    """
    JARVIS UI - Arc Reactor Style
    
    Features:
    - Glowing blue arc reactor in center
    - Rotating outer rings
    - Electric blue effects
    - HUD-style corner brackets
    - Scan line effects
    - Power core animation
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS")
        
        # Window settings - PIP Mode
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.95)
        self.root.overrideredirect(True)
        self.root.attributes('-toolwindow', True)
        self.root.wm_attributes("-topmost", 1)
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Larger window for arc reactor
        self.window_width = 500
        self.window_height = 500
        self.pip_x = screen_width - self.window_width - 20
        self.pip_y = screen_height - self.window_height - 80
        
        self.root.geometry(f"{self.window_width}x{self.window_height}+{self.pip_x}+{self.pip_y}")
        
        # Cleanup flag
        self.is_closing = False
        
        # Enable dragging
        self.drag_data = {"x": 0, "y": 0}
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self.on_drag)
        
        # Dark background (transparent black)
        self.root.configure(bg='#000000')
        
        # State tracking
        self.is_listening = False
        self.is_speaking = False
        self.rotation_angle = 0
        self.pulse_size = 0
        self.pulse_direction = 1
        self.power_level = 100
        
        # Main canvas for arc reactor
        self.canvas = tk.Canvas(
            self.root,
            width=self.window_width,
            height=self.window_height,
            bg='#000000',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Center coordinates
        self.center_x = self.window_width // 2
        self.center_y = self.window_height // 2 - 50
        
        # Create arc reactor components
        self.create_arc_reactor()
        
        # HUD Elements
        self.create_hud_elements()
        
        # Status text overlay
        self.create_status_overlay()
        
        # Show window
        self.root.deiconify()
        self.root.update_idletasks()
        self.root.update()
        
        # Start animations
        self.animate_reactor()
    
    def create_arc_reactor(self):
        """Create the arc reactor core with multiple rings"""
        
        # Outer glow (largest, faint)
        self.outer_glow = self.canvas.create_oval(
            self.center_x - 150, self.center_y - 150,
            self.center_x + 150, self.center_y + 150,
            fill='', outline='#00d4ff', width=2
        )
        
        # Rotating ring 1 (outer)
        self.ring1 = []
        for i in range(8):
            angle = (360 / 8) * i
            x1 = self.center_x + 120 * math.cos(math.radians(angle))
            y1 = self.center_y + 120 * math.sin(math.radians(angle))
            x2 = self.center_x + 130 * math.cos(math.radians(angle))
            y2 = self.center_y + 130 * math.sin(math.radians(angle))
            line = self.canvas.create_line(
                x1, y1, x2, y2,
                fill='#00d4ff', width=3
            )
            self.ring1.append(line)
        
        # Rotating ring 2 (middle)
        self.ring2 = []
        for i in range(12):
            angle = (360 / 12) * i
            x1 = self.center_x + 80 * math.cos(math.radians(angle))
            y1 = self.center_y + 80 * math.sin(math.radians(angle))
            x2 = self.center_x + 90 * math.cos(math.radians(angle))
            y2 = self.center_y + 90 * math.sin(math.radians(angle))
            line = self.canvas.create_line(
                x1, y1, x2, y2,
                fill='#0099ff', width=2
            )
            self.ring2.append(line)
        
        # Core circle (main reactor)
        self.core_glow = self.canvas.create_oval(
            self.center_x - 60, self.center_y - 60,
            self.center_x + 60, self.center_y + 60,
            fill='#003366', outline='#00d4ff', width=3
        )
        
        # Inner core (brightest)
        self.inner_core = self.canvas.create_oval(
            self.center_x - 40, self.center_y - 40,
            self.center_x + 40, self.center_y + 40,
            fill='#0066cc', outline='#00ffff', width=2
        )
        
        # Center light
        self.center_light = self.canvas.create_oval(
            self.center_x - 20, self.center_y - 20,
            self.center_x + 20, self.center_y + 20,
            fill='#00d4ff', outline='#ffffff', width=1
        )
        
        # Power lines (radial)
        self.power_lines = []
        for i in range(6):
            angle = (360 / 6) * i
            x1 = self.center_x + 45 * math.cos(math.radians(angle))
            y1 = self.center_y + 45 * math.sin(math.radians(angle))
            x2 = self.center_x + 75 * math.cos(math.radians(angle))
            y2 = self.center_y + 75 * math.sin(math.radians(angle))
            line = self.canvas.create_line(
                x1, y1, x2, y2,
                fill='#00ffff', width=2
            )
            self.power_lines.append(line)
    
    def create_hud_elements(self):
        """Create HUD corner brackets and tech elements"""
        
        # Top-left corner bracket
        self.canvas.create_line(20, 20, 80, 20, fill='#00d4ff', width=2)
        self.canvas.create_line(20, 20, 20, 80, fill='#00d4ff', width=2)
        
        # Top-right corner bracket
        self.canvas.create_line(self.window_width - 80, 20, self.window_width - 20, 20, fill='#00d4ff', width=2)
        self.canvas.create_line(self.window_width - 20, 20, self.window_width - 20, 80, fill='#00d4ff', width=2)
        
        # Bottom-left corner bracket
        self.canvas.create_line(20, self.window_height - 80, 20, self.window_height - 20, fill='#00d4ff', width=2)
        self.canvas.create_line(20, self.window_height - 20, 80, self.window_height - 20, fill='#00d4ff', width=2)
        
        # Bottom-right corner bracket
        self.canvas.create_line(self.window_width - 20, self.window_height - 80, self.window_width - 20, self.window_height - 20, fill='#00d4ff', width=2)
        self.canvas.create_line(self.window_width - 80, self.window_height - 20, self.window_width - 20, self.window_height - 20, fill='#00d4ff', width=2)
        
        # Scan lines (horizontal)
        for i in range(0, self.window_height, 20):
            self.canvas.create_line(
                0, i, self.window_width, i,
                fill='#001a33', width=1
            )
        
        # Power level indicator
        self.power_text = self.canvas.create_text(
            self.window_width - 60, 50,
            text="PWR: 100%",
            fill='#00d4ff',
            font=('Courier New', 10, 'bold')
        )
    
    def create_status_overlay(self):
        """Create status text overlay below reactor"""
        
        # Status label
        self.status_text = self.canvas.create_text(
            self.center_x, self.center_y + 180,
            text="SYSTEM IDLE",
            fill='#00d4ff',
            font=('Courier New', 14, 'bold')
        )
        
        # Command text
        self.command_text = self.canvas.create_text(
            self.center_x, self.center_y + 210,
            text="",
            fill='#ffffff',
            font=('Segoe UI', 10),
            width=400
        )
        
        # Response text
        self.response_text = self.canvas.create_text(
            self.center_x, self.center_y + 240,
            text="",
            fill='#88ccff',
            font=('Segoe UI', 9, 'italic'),
            width=400
        )
        
        # Close button (top-right, small)
        self.close_btn = tk.Button(
            self.root,
            text="✕",
            command=self.close,
            font=('Segoe UI', 12, 'bold'),
            fg='#00d4ff',
            bg='#000000',
            bd=0,
            cursor='hand2',
            activebackground='#003366',
            activeforeground='#ffffff'
        )
        self.close_btn.place(x=self.window_width-45, y=10, width=35, height=35)
    
    def animate_reactor(self):
        """Animate the arc reactor - rotation and pulsing"""
        if self.is_closing:
            return
        
        try:
            # Rotate outer ring
            self.rotation_angle = (self.rotation_angle + 2) % 360
            for i, line in enumerate(self.ring1):
                angle = (360 / 8) * i + self.rotation_angle
                x1 = self.center_x + 120 * math.cos(math.radians(angle))
                y1 = self.center_y + 120 * math.sin(math.radians(angle))
                x2 = self.center_x + 130 * math.cos(math.radians(angle))
                y2 = self.center_y + 130 * math.sin(math.radians(angle))
                self.canvas.coords(line, x1, y1, x2, y2)
            
            # Rotate middle ring (opposite direction)
            for i, line in enumerate(self.ring2):
                angle = (360 / 12) * i - self.rotation_angle
                x1 = self.center_x + 80 * math.cos(math.radians(angle))
                y1 = self.center_y + 80 * math.sin(math.radians(angle))
                x2 = self.center_x + 90 * math.cos(math.radians(angle))
                y2 = self.center_y + 90 * math.sin(math.radians(angle))
                self.canvas.coords(line, x1, y1, x2, y2)
            
            # Pulse effect on core
            if self.is_listening or self.is_speaking:
                # Active pulse (large)
                self.pulse_size += self.pulse_direction * 3
                if self.pulse_size >= 15:
                    self.pulse_direction = -1
                elif self.pulse_size <= 0:
                    self.pulse_direction = 1
            else:
                # Idle pulse (small)
                self.pulse_size += self.pulse_direction * 1
                if self.pulse_size >= 5:
                    self.pulse_direction = -1
                elif self.pulse_size <= 0:
                    self.pulse_direction = 1
            
            # Update core size
            offset = self.pulse_size
            self.canvas.coords(
                self.center_light,
                self.center_x - 20 - offset, self.center_y - 20 - offset,
                self.center_x + 20 + offset, self.center_y + 20 + offset
            )
            
            # Color changes based on state
            if self.is_listening:
                # Green for listening
                self.canvas.itemconfig(self.center_light, fill='#00ff88')
                self.canvas.itemconfig(self.inner_core, fill='#006633', outline='#00ff88')
            elif self.is_speaking:
                # Bright blue for speaking
                self.canvas.itemconfig(self.center_light, fill='#00d4ff')
                self.canvas.itemconfig(self.inner_core, fill='#0066cc', outline='#00ffff')
            else:
                # Normal blue
                self.canvas.itemconfig(self.center_light, fill='#0099ff')
                self.canvas.itemconfig(self.inner_core, fill='#003366', outline='#0099ff')
            
            # Schedule next frame (30 FPS)
            self.root.after(33, self.animate_reactor)
        
        except:
            pass
    
    def start_drag(self, event):
        """Start dragging"""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
    
    def on_drag(self, event):
        """Handle dragging"""
        x = self.root.winfo_x() + event.x - self.drag_data["x"]
        y = self.root.winfo_y() + event.y - self.drag_data["y"]
        self.root.geometry(f"+{x}+{y}")
    
    def set_listening(self):
        """Set to listening state"""
        self.is_listening = True
        self.is_speaking = False
        self.canvas.itemconfig(self.status_text, text="LISTENING...", fill='#00ff88')
        self.canvas.itemconfig(self.command_text, text="")
        self.canvas.itemconfig(self.response_text, text="")
    
    def set_processing(self, command_text):
        """Set to processing state"""
        self.is_listening = False
        self.is_speaking = False
        self.canvas.itemconfig(self.status_text, text="PROCESSING...", fill='#ffaa00')
        self.canvas.itemconfig(self.command_text, text=f'You: "{command_text}"', fill='#ffffff')
    
    def set_speaking(self, response_text):
        """Set to speaking state"""
        self.is_listening = False
        self.is_speaking = True
        self.canvas.itemconfig(self.status_text, text="SPEAKING...", fill='#00d4ff')
        self.canvas.itemconfig(self.response_text, text=f'JARVIS: "{response_text}"', fill='#88ccff')
    
    def set_idle(self):
        """Set to idle state"""
        self.is_listening = False
        self.is_speaking = False
        self.canvas.itemconfig(self.status_text, text="SYSTEM IDLE", fill='#666666')
        self.canvas.itemconfig(self.command_text, text="Say 'Hey Jarvis' to activate", fill='#444444')
        self.canvas.itemconfig(self.response_text, text="")
    
    def set_active(self):
        """Set to active state"""
        self.is_listening = False
        self.is_speaking = False
        self.canvas.itemconfig(self.status_text, text="READY", fill='#00d4ff')
        self.canvas.itemconfig(self.command_text, text="Speak your command", fill='#ffffff')
        self.canvas.itemconfig(self.response_text, text="")
    
    def close(self):
        """Close the UI"""
        self.is_closing = True
        self.root.destroy()
    
    def run(self):
        """Start the UI (blocking)"""
        self.root.mainloop()
    
    def update_ui(self):
        """Process UI events without blocking"""
        try:
            if not self.is_closing:
                self.root.update_idletasks()
                self.root.update()
        except Exception as e:
            if not self.is_closing:
                pass


if __name__ == "__main__":
    print("🎨 JARVIS - ARC REACTOR UI")
    print("=" * 60)
    print("\n⚡ Iron Man style interface loading...")
    print("   - Glowing blue arc reactor")
    print("   - Rotating power rings")
    print("   - HUD corner brackets")
    print("   - Electric blue effects\n")
    
    input("Press ENTER to start arc reactor...")
    
    ui = JarvisUI()
    
    print("\n✅ Arc reactor online!")
    print("   Testing states...\n")
    
    import time
    states = [
        (2, "Idle", lambda: ui.set_idle()),
        (2, "Active", lambda: ui.set_active()),
        (3, "Listening", lambda: ui.set_listening()),
        (2, "Processing", lambda: ui.set_processing("Initialize repulsor technology")),
        (3, "Speaking", lambda: ui.set_speaking("Repulsors at 100%, sir.")),
    ]
    
    for duration, name, action in states:
        print(f"   → {name}")
        action()
        for _ in range(duration * 10):
            ui.update_ui()
            time.sleep(0.1)
    
    print("\n✅ Arc reactor test complete!")
    print("   Watch it rotate and pulse!\n")
    
    try:
        while True:
            ui.update_ui()
            time.sleep(0.033)  # 30 FPS
    except KeyboardInterrupt:
        print("\n👋 Arc reactor offline")

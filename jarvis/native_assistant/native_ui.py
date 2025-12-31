"""
Native UI Overlay - Siri-like Animation Window
Modern, transparent overlay that appears when wake word is detected
"""

import tkinter as tk
from tkinter import Canvas
import threading
import math
import time
from PIL import Image, ImageTk, ImageDraw, ImageFilter
import colorsys


class SiriLikeOverlay:
    """
    Native OS overlay window with Siri-inspired wave animation
    - Transparent background
    - Floating orb with wave animation
    - Appears on wake word, disappears when done
    - Always on top
    """
    
    def __init__(self):
        self.root = None
        self.canvas = None
        self.is_visible = False
        self.is_animating = False
        self.animation_thread = None
        
        # Animation state
        self.frame = 0
        self.state = "idle"  # idle, listening, thinking, speaking
        
        # Colors (iOS Siri-inspired)
        self.colors = {
            'idle': ['#00D4FF', '#0099FF', '#0066FF'],
            'listening': ['#00FF88', '#00DDAA', '#00BB88'],
            'thinking': ['#FF00FF', '#DD00FF', '#BB00FF'],
            'speaking': ['#FF6600', '#FF4400', '#FF2200']
        }
        
        # Window dimensions
        self.width = 400
        self.height = 400
        
    def create_window(self):
        """Create the overlay window (called once)"""
        if self.root:
            return
        
        self.root = tk.Tk()
        self.root.title("JARVIS")
        
        # Window configuration
        self.root.attributes('-topmost', True)  # Always on top
        self.root.attributes('-transparentcolor', 'black')  # Transparent background
        self.root.overrideredirect(True)  # No window frame
        
        # Position at center bottom of screen
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - self.width) // 2
        y = screen_height - self.height - 100
        
        self.root.geometry(f"{self.width}x{self.height}+{x}+{y}")
        self.root.configure(bg='black')
        
        # Create canvas for animation
        self.canvas = Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg='black',
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Initially hidden
        self.root.withdraw()
        
    def show(self, state="listening"):
        """Show the overlay with animation"""
        if not self.root:
            self.create_window()
        
        self.state = state
        self.is_visible = True
        self.root.deiconify()
        self.root.attributes('-alpha', 0.0)
        
        # Fade in
        self._fade_in()
        
        # Start animation
        if not self.is_animating:
            self.is_animating = True
            self.animation_thread = threading.Thread(target=self._animate_loop, daemon=True)
            self.animation_thread.start()
    
    def hide(self):
        """Hide the overlay with fade out"""
        if not self.is_visible:
            return
        
        self._fade_out()
        self.is_visible = False
        self.is_animating = False
        
        if self.root:
            self.root.withdraw()
    
    def update_state(self, state):
        """Update animation state (listening, thinking, speaking)"""
        self.state = state
    
    def _fade_in(self):
        """Smooth fade in animation"""
        for alpha in range(0, 11):
            if self.root:
                self.root.attributes('-alpha', alpha / 10)
                self.root.update()
                time.sleep(0.02)
    
    def _fade_out(self):
        """Smooth fade out animation"""
        for alpha in range(10, -1, -1):
            if self.root:
                self.root.attributes('-alpha', alpha / 10)
                self.root.update()
                time.sleep(0.02)
    
    def _animate_loop(self):
        """Main animation loop - creates Siri-like wave effect"""
        while self.is_animating and self.is_visible:
            try:
                self._draw_frame()
                self.frame += 1
                time.sleep(1/60)  # 60 FPS
            except Exception as e:
                print(f"Animation error: {e}")
                break
    
    def _draw_frame(self):
        """Draw one frame of the wave animation"""
        if not self.canvas:
            return
        
        self.canvas.delete("all")
        
        center_x = self.width // 2
        center_y = self.height // 2
        
        # Get colors for current state
        colors = self.colors.get(self.state, self.colors['idle'])
        
        # Draw multiple wave circles (Siri effect)
        num_waves = 3
        for i in range(num_waves):
            # Calculate wave properties
            phase = (self.frame / 30.0) + (i * 0.5)
            
            # Pulsing radius based on state
            base_radius = 60
            if self.state == "listening":
                pulse = math.sin(phase * 2) * 20
            elif self.state == "thinking":
                pulse = math.sin(phase * 4) * 15
            elif self.state == "speaking":
                pulse = math.sin(phase * 6) * 25
            else:
                pulse = math.sin(phase) * 10
            
            radius = base_radius + pulse + (i * 30)
            
            # Color with opacity
            color = colors[i % len(colors)]
            
            # Draw wave circle
            self.canvas.create_oval(
                center_x - radius,
                center_y - radius,
                center_x + radius,
                center_y + radius,
                fill='',
                outline=color,
                width=3
            )
            
            # Draw glow effect
            glow_radius = radius - 5
            self.canvas.create_oval(
                center_x - glow_radius,
                center_y - glow_radius,
                center_x + glow_radius,
                center_y + glow_radius,
                fill='',
                outline=color,
                width=1
            )
        
        # Draw center orb
        orb_radius = 40 + math.sin(self.frame / 20) * 5
        self.canvas.create_oval(
            center_x - orb_radius,
            center_y - orb_radius,
            center_x + orb_radius,
            center_y + orb_radius,
            fill=colors[0],
            outline=''
        )
        
        # Status text
        status_text = {
            'listening': '🎤 Listening...',
            'thinking': '🧠 Thinking...',
            'speaking': '🗣️ Speaking...',
            'idle': '💤 Ready'
        }
        
        self.canvas.create_text(
            center_x,
            center_y + 120,
            text=status_text.get(self.state, ''),
            fill='white',
            font=('Segoe UI', 16, 'bold')
        )
        
        self.canvas.update()
    
    def destroy(self):
        """Clean up window"""
        self.is_animating = False
        self.is_visible = False
        if self.root:
            self.root.destroy()


# Test function
if __name__ == "__main__":
    print("Testing JARVIS Native UI...")
    
    overlay = SiriLikeOverlay()
    overlay.create_window()
    
    # Test sequence
    overlay.show("listening")
    time.sleep(3)
    
    overlay.update_state("thinking")
    time.sleep(2)
    
    overlay.update_state("speaking")
    time.sleep(2)
    
    overlay.hide()
    time.sleep(1)
    
    overlay.destroy()
    print("✅ UI test complete")

"""
Minimal JARVIS Arc Reactor UI

This file provides a compact arc-reactor-only Tkinter UI. It's intentionally minimal
— no HUD or extra widgets. It keeps a click callback and simple state methods so
the main Jarvis runtime can hook into it (use `set_click_callback`).
"""

import tkinter as tk
import math


class JarvisUI:
    """Minimal arc reactor UI with rotating rings and pulse."""

    def __init__(self, width=480, height=480, topmost=True):
        self.window_width = width
        self.window_height = height

        self.root = tk.Tk()
        self.root.title("JARVIS")
        if topmost:
            try:
                self.root.attributes("-topmost", True)
            except Exception:
                pass

        self.root.geometry(f"{self.window_width}x{self.window_height}")
        self.root.configure(bg="#000000")

        self.is_closing = False
        self.click_callback = None

        self.canvas = tk.Canvas(self.root, width=self.window_width, height=self.window_height, bg="#000000", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.center_x = self.window_width // 2
        self.center_y = self.window_height // 2

        # Animation state
        self.rotation = 0
        self.pulse = 0
        self.pulse_dir = 1
        self.is_listening = False

        # Create simple reactor shapes
        self._create_reactor()

        # Interaction
        self.canvas.bind("<Button-1>", self._on_click)

        # Start animation
        self._animate()

    def _create_reactor(self):
        r = 130
        # outer glow
        self.glow_outer = self.canvas.create_oval(self.center_x - r - 20, self.center_y - r - 20, self.center_x + r + 20, self.center_y + r + 20, outline="", fill="#001822")

        # rotating rings (lines will be moved each frame)
        self.rings = []
        for i in range(12):
            angle = (360 / 12) * i
            x1 = self.center_x + (r - 15) * math.cos(math.radians(angle))
            y1 = self.center_y + (r - 15) * math.sin(math.radians(angle))
            x2 = self.center_x + (r + 5) * math.cos(math.radians(angle))
            y2 = self.center_y + (r + 5) * math.sin(math.radians(angle))
            line = self.canvas.create_line(x1, y1, x2, y2, fill="#00cfff", width=4, capstyle=tk.ROUND)
            self.rings.append(line)

        # concentric core circles
        self.core_outer = self.canvas.create_oval(self.center_x - 70, self.center_y - 70, self.center_x + 70, self.center_y + 70, fill="#002b3d", outline="#007ca8", width=3)
        self.core_mid = self.canvas.create_oval(self.center_x - 45, self.center_y - 45, self.center_x + 45, self.center_y + 45, fill="#003f5a", outline="#00b8ff", width=3)
        self.core_inner = self.canvas.create_oval(self.center_x - 20, self.center_y - 20, self.center_x + 20, self.center_y + 20, fill="#00e6ff", outline="#ffffff", width=2)

    def _animate(self):
        if self.is_closing:
            return

        # rotate
        self.rotation = (self.rotation + 3) % 360
        for i, line in enumerate(self.rings):
            angle = (360 / len(self.rings)) * i + self.rotation
            r = 130
            x1 = self.center_x + (r - 15) * math.cos(math.radians(angle))
            y1 = self.center_y + (r - 15) * math.sin(math.radians(angle))
            x2 = self.center_x + (r + 5) * math.cos(math.radians(angle))
            y2 = self.center_y + (r + 5) * math.sin(math.radians(angle))
            self.canvas.coords(line, x1, y1, x2, y2)

        # pulse
        if self.is_listening:
            self.pulse += self.pulse_dir * 2
        else:
            self.pulse += self.pulse_dir * 0.6
        if self.pulse > 8:
            self.pulse_dir = -1
        if self.pulse < 0:
            self.pulse_dir = 1

        # update inner core size
        p = int(self.pulse)
        self.canvas.coords(self.core_inner, self.center_x - 20 - p, self.center_y - 20 - p, self.center_x + 20 + p, self.center_y + 20 + p)

        # color based on state
        if self.is_listening:
            self.canvas.itemconfig(self.core_inner, fill="#80ffb8")
        else:
            self.canvas.itemconfig(self.core_inner, fill="#00e6ff")

        self.root.after(33, self._animate)

    def _on_click(self, event):
        # simple center check
        dx = event.x - self.center_x
        dy = event.y - self.center_y
        if dx * dx + dy * dy <= (140 * 140):
            if self.click_callback:
                try:
                    self.click_callback()
                except Exception:
                    pass

    def set_click_callback(self, fn):
        self.click_callback = fn

    def set_listening(self):
        self.is_listening = True

    def set_idle(self):
        self.is_listening = False

    def close(self):
        self.is_closing = True
        try:
            self.root.destroy()
        except Exception:
            pass

    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.close()
    
    # Compatibility methods for old system
    def update_ui(self):
        """Process UI events without blocking"""
        try:
            if not self.is_closing:
                self.root.update_idletasks()
                self.root.update()
        except Exception:
            pass
    
    def show(self):
        """Show window (already shown by default)"""
        pass
    
    def hide_widgets(self):
        """Compatibility stub"""
        pass
    
    def show_widgets(self):
        """Compatibility stub"""
        pass
    
    def set_processing(self, text):
        """Compatibility stub - minimal UI has no text display"""
        pass
    
    def set_speaking(self, text):
        """Compatibility stub - minimal UI has no text display"""
        pass
    
    def set_active(self):
        """Set to active/ready state"""
        self.set_idle()


if __name__ == "__main__":
    ui = JarvisUI()
    print("Minimal arc reactor UI running. Click center to call callback.")
    ui.set_click_callback(lambda: print("Reactor clicked"))
    ui.run()

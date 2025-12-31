"""
🎨 JARVIS UI - WEB-STYLE ARC REACTOR
Modern HTML/CSS inspired design in tkinter
"""

import tkinter as tk
from tkinter import ttk
import math
import time
from datetime import datetime

class JarvisUIWebStyle:
    """
    Modern Arc Reactor UI - Web Style
    
    Controls:
    - SINGLE CLICK on reactor = Activate mic
    - DOUBLE CLICK on reactor = Toggle HUD panels
    - DRAG panels = Reposition
    """
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS - Arc Reactor")
        
        # Fullscreen or large window
        self.root.attributes('-fullscreen', False)  # Set True for fullscreen
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#000000')
        
        # Window size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}")
        
        # State
        self.is_closing = False
        self.is_listening = False
        self.is_speaking = False
        self.panels_visible = False
        self.click_callback = None
        
        # Drag tracking
        self.drag_data = {"x": 0, "y": 0, "dragged": False}
        
        # Main canvas
        self.canvas = tk.Canvas(
            self.root,
            width=screen_width,
            height=screen_height,
            bg='#000000',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Center coordinates
        self.center_x = screen_width // 2
        self.center_y = screen_height // 2
        
        # Animation variables
        self.rotation_angle = 0
        self.pulse_scale = 1.0
        self.pulse_direction = 1
        
        # Create UI elements
        self.create_particles()
        self.create_arc_reactor()
        self.create_hud_panels()
        self.create_center_status()
        
        # Hide panels initially
        self.hide_panels()
        
        # Bind events
        self.canvas.bind("<Button-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Double-Button-1>", self.on_double_click)
        
        # Start animations
        self.animate()
        self.update_stats()
        self.update_time()
        
    def create_particles(self):
        """Create background particle effects"""
        self.particles = []
        for i in range(100):
            angle = (360 / 100) * i
            radius = 50 + (i % 10) * 20
            particle = self.canvas.create_oval(
                self.center_x - 1, self.center_y - 1,
                self.center_x + 1, self.center_y + 1,
                fill='#00d9ff', outline='', tags='particle'
            )
            self.particles.append({
                'id': particle,
                'angle': angle,
                'radius': radius,
                'speed': 0.5 + (i % 5) * 0.2
            })
    
    def create_arc_reactor(self):
        """Create the central arc reactor"""
        
        # Outer glow rings (5 layers)
        for i, (radius, color, width) in enumerate([
            (240, '#001a33', 2),
            (220, '#003366', 2),
            (200, '#0066cc', 3),
            (180, '#0088ff', 3),
            (160, '#00d9ff', 4)
        ]):
            self.canvas.create_oval(
                self.center_x - radius, self.center_y - radius,
                self.center_x + radius, self.center_y + radius,
                outline=color, width=width, tags='reactor'
            )
        
        # Rotating ring segments
        self.ring_segments = []
        for ring_idx, (radius, count, color) in enumerate([
            (120, 4, '#00ffff'),
            (100, 4, '#00d9ff'),
            (80, 4, '#0088ff'),
            (60, 4, '#0066cc')
        ]):
            segments = []
            for i in range(count):
                angle = (360 / count) * i
                seg = self.canvas.create_line(
                    self.center_x, self.center_y,
                    self.center_x, self.center_y,
                    fill=color, width=3, tags='reactor'
                )
                segments.append({'id': seg, 'angle': angle, 'radius': radius})
            self.ring_segments.append(segments)
        
        # Center core (gradient effect with multiple circles)
        for radius, color in [
            (90, '#001a33'),
            (75, '#003366'),
            (60, '#0066cc'),
            (45, '#0088ff'),
            (30, '#00d9ff'),
            (15, '#00ffff')
        ]:
            self.canvas.create_oval(
                self.center_x - radius, self.center_y - radius,
                self.center_x + radius, self.center_y + radius,
                fill=color, outline='', tags='reactor'
            )
        
        # Center light (will pulse)
        self.center_light = self.canvas.create_oval(
            self.center_x - 15, self.center_y - 15,
            self.center_x + 15, self.center_y + 15,
            fill='#00ffff', outline='#ffffff', width=2, tags='reactor'
        )
        
        # Triangle in center
        self.triangle = self.canvas.create_polygon(
            self.center_x, self.center_y - 20,
            self.center_x - 17, self.center_y + 10,
            self.center_x + 17, self.center_y + 10,
            fill='', outline='#ffffff', width=2, tags='reactor'
        )
        
        # Scanlines
        for y in range(0, self.root.winfo_screenheight(), 4):
            self.canvas.create_line(
                0, y, self.root.winfo_screenwidth(), y,
                fill='#001a33', width=1, tags='scanline'
            )
    
    def create_hud_panels(self):
        """Create draggable HUD panels"""
        
        # Panel 1: Power Systems (Top-Left)
        self.panel1 = self.create_panel(
            50, 50, 200, 180,
            "POWER SYSTEMS",
            [
                ("⚡ POWER OUTPUT", "3.2 GJ/s", 20),
                ("🌡️ CORE TEMP", "1247°C", 14)
            ],
            border='left-top'
        )
        
        # Panel 2: System Status (Top-Right)
        self.panel2 = self.create_panel(
            self.root.winfo_screenwidth() - 250, 50, 200, 220,
            "SYSTEM STATUS",
            [
                ("🛡️ STATUS", "OPTIMAL", 16),
                ("⚙️ EFFICIENCY", "98.7%", 14)
            ],
            border='right-top'
        )
        
        # Panel 3: Reactor Info (Bottom-Left)
        self.panel3 = self.create_panel(
            50, self.root.winfo_screenheight() - 230, 200, 180,
            "REACTOR INFO",
            [
                ("🔋 REACTOR ID", "RT-MARK-VII", 14),
                ("📡 FREQUENCY", "3.82 GHz", 14)
            ],
            border='left-bottom'
        )
        
        # Panel 4: Time & Date (Bottom-Right)
        self.panel4 = self.create_panel(
            self.root.winfo_screenwidth() - 250, 
            self.root.winfo_screenheight() - 230, 
            200, 150,
            "TIME & DATE",
            [
                ("⏰ SYSTEM TIME", "00:00:00", 16),
                ("", "00/00/0000", 12)
            ],
            border='right-bottom'
        )
    
    def create_panel(self, x, y, width, height, title, items, border='left-top'):
        """Create a single HUD panel"""
        panel = {
            'x': x, 'y': y, 'width': width, 'height': height,
            'items': []
        }
        
        # Panel background
        bg = self.canvas.create_rectangle(
            x, y, x + width, y + height,
            fill='#000000', outline='', tags='panel'
        )
        panel['bg'] = bg
        
        # Borders based on corner
        border_color = '#00d9ff'
        if 'left' in border:
            self.canvas.create_line(x, y, x, y + height, fill=border_color, width=3, tags='panel')
            if 'top' in border:
                self.canvas.create_line(x, y, x + width, y, fill=border_color, width=3, tags='panel')
            else:
                self.canvas.create_line(x, y + height, x + width, y + height, fill=border_color, width=3, tags='panel')
        else:
            self.canvas.create_line(x + width, y, x + width, y + height, fill=border_color, width=3, tags='panel')
            if 'top' in border:
                self.canvas.create_line(x, y, x + width, y, fill=border_color, width=3, tags='panel')
            else:
                self.canvas.create_line(x, y + height, x + width, y + height, fill=border_color, width=3, tags='panel')
        
        # Title
        title_text = self.canvas.create_text(
            x + 10, y + 15,
            text=title, fill='#00d9ff', 
            font=('Courier New', 8), anchor='w', tags='panel'
        )
        panel['title'] = title_text
        
        # Close button
        close_btn = self.canvas.create_rectangle(
            x + width - 20, y + 8, x + width - 5, y + 23,
            fill='#330000', outline='#ff0000', tags='panel'
        )
        close_text = self.canvas.create_text(
            x + width - 12, y + 15,
            text='×', fill='#ff0000', font=('Arial', 12), tags='panel'
        )
        panel['close'] = (close_btn, close_text)
        
        # Items
        current_y = y + 45
        for label, value, size in items:
            if label:
                lbl = self.canvas.create_text(
                    x + 10, current_y,
                    text=label, fill='#0088ff',
                    font=('Courier New', 8), anchor='w', tags='panel'
                )
                current_y += 15
            
            val = self.canvas.create_text(
                x + 10, current_y,
                text=value, fill='#00d9ff',
                font=('Courier New', size, 'bold'), anchor='w', tags='panel'
            )
            panel['items'].append(val)
            current_y += size + 15
        
        return panel
    
    def create_center_status(self):
        """Create center bottom status bar"""
        center_x = self.center_x
        bottom_y = self.root.winfo_screenheight() - 50
        
        # Background
        self.status_bg = self.canvas.create_rectangle(
            center_x - 300, bottom_y - 25,
            center_x + 300, bottom_y + 25,
            fill='#000000', outline='#00d9ff', width=2, tags='status'
        )
        
        # Status indicator (green dot)
        self.status_dot = self.canvas.create_oval(
            center_x - 250, bottom_y - 8,
            center_x - 240, bottom_y + 8,
            fill='#00ff00', outline='', tags='status'
        )
        
        # Status texts
        status_items = [
            ("ONLINE", -220),
            ("SHIELD: 100%", -80),
            ("REPULSOR: READY", 60),
            ("JARVIS: ACTIVE", 200)
        ]
        
        self.status_texts = []
        for text, offset in status_items:
            txt = self.canvas.create_text(
                center_x + offset, bottom_y,
                text=text, fill='#00d9ff',
                font=('Courier New', 10), tags='status'
            )
            self.status_texts.append(txt)
    
    def animate(self):
        """Main animation loop"""
        if self.is_closing:
            return
        
        try:
            # Rotate angle
            self.rotation_angle = (self.rotation_angle + 2) % 360
            
            # Animate particles
            for p in self.particles:
                p['angle'] = (p['angle'] + p['speed']) % 360
                rad = math.radians(p['angle'])
                x = self.center_x + p['radius'] * math.cos(rad)
                y = self.center_y + p['radius'] * math.sin(rad)
                self.canvas.coords(p['id'], x-1, y-1, x+1, y+1)
            
            # Animate ring segments
            for ring_idx, segments in enumerate(self.ring_segments):
                direction = 1 if ring_idx % 2 == 0 else -1
                for seg in segments:
                    angle = seg['angle'] + (self.rotation_angle * direction)
                    rad = math.radians(angle)
                    radius = seg['radius']
                    
                    # Inner point
                    x1 = self.center_x + (radius - 20) * math.cos(rad)
                    y1 = self.center_y + (radius - 20) * math.sin(rad)
                    
                    # Outer point
                    x2 = self.center_x + radius * math.cos(rad)
                    y2 = self.center_y + radius * math.sin(rad)
                    
                    self.canvas.coords(seg['id'], x1, y1, x2, y2)
            
            # Pulse effect
            if self.is_listening or self.is_speaking:
                self.pulse_scale += self.pulse_direction * 0.05
                if self.pulse_scale >= 1.3:
                    self.pulse_direction = -1
                elif self.pulse_scale <= 1.0:
                    self.pulse_direction = 1
            else:
                self.pulse_scale += self.pulse_direction * 0.02
                if self.pulse_scale >= 1.1:
                    self.pulse_direction = -1
                elif self.pulse_scale <= 1.0:
                    self.pulse_direction = 1
            
            # Update center light
            size = 15 * self.pulse_scale
            self.canvas.coords(
                self.center_light,
                self.center_x - size, self.center_y - size,
                self.center_x + size, self.center_y + size
            )
            
            # Update colors based on state
            if self.is_listening:
                self.canvas.itemconfig(self.center_light, fill='#00ff88', outline='#00ff00')
            elif self.is_speaking:
                self.canvas.itemconfig(self.center_light, fill='#00ffff', outline='#ffffff')
            else:
                self.canvas.itemconfig(self.center_light, fill='#00d9ff', outline='#00ffff')
            
            # Rotate triangle
            triangle_angle = math.radians(self.rotation_angle)
            points = []
            for angle_offset in [0, 120, 240]:
                angle = triangle_angle + math.radians(angle_offset)
                x = self.center_x + 20 * math.cos(angle)
                y = self.center_y + 20 * math.sin(angle)
                points.extend([x, y])
            self.canvas.coords(self.triangle, *points)
            
            # Blink status dot
            if int(time.time() * 2) % 2 == 0:
                self.canvas.itemconfig(self.status_dot, fill='#00ff00')
            else:
                self.canvas.itemconfig(self.status_dot, fill='#003300')
            
            # Schedule next frame (30 FPS)
            self.root.after(33, self.animate)
        
        except:
            pass
    
    def update_stats(self):
        """Update panel statistics"""
        if self.is_closing:
            return
        
        try:
            import random
            
            # Update power
            power = 2.8 + random.random() * 0.6
            temp = 1200 + random.randint(0, 100)
            efficiency = 97 + random.random() * 2
            
            # Update panel texts (if visible)
            # This would need references to specific text items
            
            self.root.after(2000, self.update_stats)
        except:
            pass
    
    def update_time(self):
        """Update time display"""
        if self.is_closing:
            return
        
        try:
            now = datetime.now()
            time_str = now.strftime("%H:%M:%S")
            date_str = now.strftime("%d/%m/%Y")
            
            # Update panel 4 items
            if hasattr(self, 'panel4') and self.panel4['items']:
                self.canvas.itemconfig(self.panel4['items'][0], text=time_str)
                if len(self.panel4['items']) > 1:
                    self.canvas.itemconfig(self.panel4['items'][1], text=date_str)
            
            self.root.after(1000, self.update_time)
        except:
            pass
    
    def on_press(self, event):
        """Handle mouse press"""
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y
        self.drag_data["dragged"] = False
    
    def on_drag(self, event):
        """Handle dragging"""
        if abs(event.x - self.drag_data["x"]) > 5 or abs(event.y - self.drag_data["y"]) > 5:
            self.drag_data["dragged"] = True
    
    def on_release(self, event):
        """SINGLE CLICK = Activate mic"""
        if not self.drag_data["dragged"]:
            distance = math.sqrt((event.x - self.center_x)**2 + (event.y - self.center_y)**2)
            if distance < 150:
                print("🎤 REACTOR CLICKED - MIC ACTIVATED!")
                self.set_listening()
                if self.click_callback:
                    self.click_callback()
    
    def on_double_click(self, event):
        """DOUBLE CLICK = Toggle panels"""
        distance = math.sqrt((event.x - self.center_x)**2 + (event.y - self.center_y)**2)
        if distance < 150:
            print("📊 REACTOR DOUBLE-CLICKED - TOGGLE PANELS!")
            self.toggle_panels()
    
    def hide_panels(self):
        """Hide all HUD panels"""
        self.panels_visible = False
        self.canvas.itemconfig('panel', state='hidden')
    
    def show_panels(self):
        """Show all HUD panels"""
        self.panels_visible = True
        self.canvas.itemconfig('panel', state='normal')
    
    def toggle_panels(self):
        """Toggle panel visibility"""
        if self.panels_visible:
            self.hide_panels()
        else:
            self.show_panels()
    
    def set_listening(self):
        """Set to listening state"""
        self.is_listening = True
        self.is_speaking = False
        # Update status bar
        if self.status_texts:
            self.canvas.itemconfig(self.status_texts[0], text="LISTENING...")
    
    def set_speaking(self):
        """Set to speaking state"""
        self.is_listening = False
        self.is_speaking = True
        if self.status_texts:
            self.canvas.itemconfig(self.status_texts[0], text="SPEAKING...")
    
    def set_idle(self):
        """Set to idle state"""
        self.is_listening = False
        self.is_speaking = False
        if self.status_texts:
            self.canvas.itemconfig(self.status_texts[0], text="ONLINE")
    
    def set_click_callback(self, callback):
        """Set callback for reactor click"""
        self.click_callback = callback
    
    def close(self):
        """Close the UI"""
        self.is_closing = True
        self.root.destroy()
    
    def update_ui(self):
        """Process UI events without blocking"""
        try:
            if not self.is_closing:
                self.root.update_idletasks()
                self.root.update()
        except:
            pass
    
    def run(self):
        """Start the UI (blocking)"""
        self.root.mainloop()


if __name__ == "__main__":
    print("🎨 JARVIS - WEB-STYLE ARC REACTOR UI")
    print("=" * 60)
    print("\n⚡ Controls:")
    print("   - SINGLE CLICK reactor = Activate mic")
    print("   - DOUBLE CLICK reactor = Toggle HUD panels")
    print("   - Press ESC to exit\n")
    
    input("Press ENTER to start...")
    
    ui = JarvisUIWebStyle()
    
    # Bind ESC to close
    ui.root.bind('<Escape>', lambda e: ui.close())
    
    print("\n✅ Arc reactor online!")
    print("   Click the reactor to test!\n")
    
    ui.run()

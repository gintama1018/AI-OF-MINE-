"""
🎨 JARVIS UI - PyQt6 ARC REACTOR (PROFESSIONAL)
Modern, GPU-accelerated, glass effects, true transparency
"""

from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, 
                              QPushButton, QVBoxLayout, QHBoxLayout, QFrame)
from PyQt6.QtCore import Qt, QTimer, QPoint, QPropertyAnimation, QEasingCurve, pyqtSignal
from PyQt6.QtGui import (QPainter, QColor, QPen, QBrush, QRadialGradient, 
                          QLinearGradient, QPainterPath, QFont, QMouseEvent)
import sys
import math
import time
from datetime import datetime

class ArcReactorWidget(QWidget):
    """Central Arc Reactor with animations"""
    
    clicked = pyqtSignal()
    double_clicked = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        
        # State
        self.rotation_angle = 0
        self.pulse_scale = 1.0
        self.pulse_direction = 1
        self.is_listening = False
        self.is_speaking = False
        
        # Mouse tracking
        self.last_click_time = 0
        self.click_timer = QTimer()
        self.click_timer.setSingleShot(True)
        self.click_timer.timeout.connect(self.handle_single_click)
        
        # Transparent background
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setMinimumSize(600, 600)
        
        # Animation timer (60 FPS)
        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(16)  # ~60 FPS
        
    def paintEvent(self, event):
        """Draw the arc reactor"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height()
        center_x = width // 2
        center_y = height // 2 - 50
        
        # Draw glow layers (5 layers for depth)
        for i, (radius, color, alpha) in enumerate([
            (180, QColor(0, 26, 51), 0.3),
            (170, QColor(0, 51, 102), 0.4),
            (160, QColor(0, 102, 204), 0.5),
            (155, QColor(0, 153, 255), 0.6),
            (150, QColor(0, 212, 255), 0.8)
        ]):
            color.setAlphaF(alpha)
            pen = QPen(color, 3 + i)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawEllipse(center_x - radius, center_y - radius, 
                               radius * 2, radius * 2)
        
        # Draw rotating ring segments
        for ring_idx, (radius, count, color) in enumerate([
            (120, 12, QColor(0, 255, 255)),
            (100, 16, QColor(0, 217, 255)),
            (80, 24, QColor(0, 136, 255))
        ]):
            direction = 1 if ring_idx % 2 == 0 else -1
            angle_offset = self.rotation_angle * direction
            
            pen = QPen(color, 5 - ring_idx)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            
            for i in range(count):
                angle = math.radians((360 / count) * i + angle_offset)
                x1 = center_x + (radius - 15) * math.cos(angle)
                y1 = center_y + (radius - 15) * math.sin(angle)
                x2 = center_x + radius * math.cos(angle)
                y2 = center_y + radius * math.sin(angle)
                painter.drawLine(int(x1), int(y1), int(x2), int(y2))
        
        # Draw core circles (gradient effect)
        for radius, inner_color, outer_color in [
            (55, QColor(0, 26, 51), QColor(0, 153, 255)),
            (45, QColor(0, 51, 102), QColor(0, 212, 255)),
            (35, QColor(0, 102, 204), QColor(0, 255, 255)),
        ]:
            gradient = QRadialGradient(center_x, center_y, radius)
            gradient.setColorAt(0, inner_color)
            gradient.setColorAt(1, outer_color)
            painter.setBrush(QBrush(gradient))
            painter.setPen(QPen(outer_color, 3))
            painter.drawEllipse(center_x - radius, center_y - radius,
                               radius * 2, radius * 2)
        
        # Draw center light (pulsing)
        pulse_radius = int(15 * self.pulse_scale)
        
        # Color based on state
        if self.is_listening:
            center_color = QColor(0, 255, 136)  # Green
        elif self.is_speaking:
            center_color = QColor(0, 255, 255)  # Cyan
        else:
            center_color = QColor(0, 153, 255)  # Blue
        
        # Glow effect
        for glow_radius in range(pulse_radius + 30, pulse_radius, -3):
            alpha = 1.0 - (glow_radius - pulse_radius) / 30
            glow_color = QColor(center_color)
            glow_color.setAlphaF(alpha * 0.3)
            painter.setBrush(QBrush(glow_color))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(center_x - glow_radius, center_y - glow_radius,
                               glow_radius * 2, glow_radius * 2)
        
        # Center light
        gradient = QRadialGradient(center_x, center_y, pulse_radius)
        gradient.setColorAt(0, QColor(255, 255, 255))
        gradient.setColorAt(0.5, center_color)
        gradient.setColorAt(1, center_color.darker(150))
        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(QColor(255, 255, 255), 2))
        painter.drawEllipse(center_x - pulse_radius, center_y - pulse_radius,
                           pulse_radius * 2, pulse_radius * 2)
        
        # Draw power lines
        for i in range(8):
            angle = math.radians((360 / 8) * i)
            x1 = center_x + 30 * math.cos(angle)
            y1 = center_y + 30 * math.sin(angle)
            x2 = center_x + 80 * math.cos(angle)
            y2 = center_y + 80 * math.sin(angle)
            
            pen = QPen(center_color, 4)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            painter.drawLine(int(x1), int(y1), int(x2), int(y2))
        
    def animate(self):
        """Animation loop"""
        # Rotate
        self.rotation_angle = (self.rotation_angle + 2) % 360
        
        # Pulse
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
        
        self.update()
    
    def mousePressEvent(self, event: QMouseEvent):
        """Handle mouse press for click detection"""
        center_x = self.width() // 2
        center_y = self.height() // 2 - 50
        
        # Check if click is inside reactor
        dx = event.pos().x() - center_x
        dy = event.pos().y() - center_y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance < 150:
            current_time = time.time()
            
            # Double click detection (within 300ms)
            if current_time - self.last_click_time < 0.3:
                self.click_timer.stop()
                self.double_clicked.emit()
                self.last_click_time = 0
            else:
                # Wait to see if it's a double click
                self.last_click_time = current_time
                self.click_timer.start(300)
    
    def handle_single_click(self):
        """Handle single click after delay"""
        self.clicked.emit()
    
    def set_listening(self):
        """Set listening state"""
        self.is_listening = True
        self.is_speaking = False
    
    def set_speaking(self):
        """Set speaking state"""
        self.is_listening = False
        self.is_speaking = True
    
    def set_idle(self):
        """Set idle state"""
        self.is_listening = False
        self.is_speaking = False


class HUDPanel(QFrame):
    """Glass-effect HUD panel"""
    
    def __init__(self, title, parent=None):
        super().__init__(parent)
        
        # Glass effect style
        self.setStyleSheet("""
            QFrame {
                background: rgba(0, 0, 0, 180);
                border: 2px solid #00d9ff;
                border-radius: 5px;
            }
            QLabel {
                color: #00d9ff;
                background: transparent;
            }
        """)
        
        # Make draggable
        self.dragging = False
        self.offset = QPoint()
        
        # Layout
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 10, 15, 10)
        
        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Consolas", 10, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #00d9ff; font-size: 10px;")
        layout.addWidget(title_label)
        
        # Close button
        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(20, 20)
        self.close_btn.setStyleSheet("""
            QPushButton {
                background: rgba(255, 0, 0, 50);
                color: #ff0000;
                border: 1px solid #ff0000;
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: rgba(255, 0, 0, 100);
            }
        """)
        self.close_btn.clicked.connect(self.hide)
        
        # Header layout
        header = QHBoxLayout()
        header.addWidget(title_label)
        header.addStretch()
        header.addWidget(self.close_btn)
        
        layout.insertLayout(0, header)
        self.setLayout(layout)
        
        # Set fixed size
        self.setFixedSize(220, 200)
        
    def mousePressEvent(self, event):
        """Start dragging"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = True
            self.offset = event.pos()
    
    def mouseMoveEvent(self, event):
        """Handle dragging"""
        if self.dragging:
            new_pos = self.mapToParent(event.pos() - self.offset)
            self.move(new_pos)
    
    def mouseReleaseEvent(self, event):
        """Stop dragging"""
        self.dragging = False


class JarvisUIQt(QMainWindow):
    """Main JARVIS UI Window - PyQt6 Version"""
    
    def __init__(self):
        super().__init__()
        
        # State
        self.click_callback = None
        self.panels_visible = False
        
        # Window setup
        self.setWindowTitle("JARVIS - Arc Reactor")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Get screen size
        screen = QApplication.primaryScreen().geometry()
        
        # Set window size and position (PIP mode)
        window_size = 600
        self.setGeometry(
            screen.width() - window_size - 20,
            screen.height() - window_size - 80,
            window_size,
            window_size
        )
        
        # Central widget
        central = QWidget()
        central.setStyleSheet("background: rgba(0, 0, 0, 250);")
        self.setCentralWidget(central)
        
        # Arc reactor
        self.reactor = ArcReactorWidget()
        self.reactor.clicked.connect(self.on_reactor_click)
        self.reactor.double_clicked.connect(self.on_reactor_double_click)
        
        # Layout
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.reactor)
        central.setLayout(layout)
        
        # Create HUD panels
        self.create_panels()
        
        # Make window draggable
        self.dragging = False
        self.offset = QPoint()
        
        # Show window
        self.show()
    
    def create_panels(self):
        """Create HUD panels"""
        # Panel 1: Power Systems (Top-Left)
        self.panel1 = HUDPanel("POWER SYSTEMS", self)
        power_layout = QVBoxLayout()
        
        power_label = QLabel("⚡ POWER OUTPUT")
        power_label.setFont(QFont("Consolas", 8))
        power_value = QLabel("3.2 GJ/s")
        power_value.setFont(QFont("Consolas", 16, QFont.Weight.Bold))
        power_value.setStyleSheet("color: #00ffff;")
        
        temp_label = QLabel("🌡️ CORE TEMP")
        temp_label.setFont(QFont("Consolas", 8))
        temp_value = QLabel("1247°C")
        temp_value.setFont(QFont("Consolas", 14, QFont.Weight.Bold))
        
        power_layout.addWidget(power_label)
        power_layout.addWidget(power_value)
        power_layout.addSpacing(10)
        power_layout.addWidget(temp_label)
        power_layout.addWidget(temp_value)
        power_layout.addStretch()
        
        self.panel1.layout().addLayout(power_layout)
        self.panel1.move(30, 30)
        self.panel1.hide()
        
        # Panel 2: System Status (Top-Right)
        self.panel2 = HUDPanel("SYSTEM STATUS", self)
        status_layout = QVBoxLayout()
        
        status_label = QLabel("🛡️ STATUS")
        status_label.setFont(QFont("Consolas", 8))
        self.status_value = QLabel("OPTIMAL")
        self.status_value.setFont(QFont("Consolas", 14, QFont.Weight.Bold))
        self.status_value.setStyleSheet("color: #00ff00;")
        
        eff_label = QLabel("⚙️ EFFICIENCY")
        eff_label.setFont(QFont("Consolas", 8))
        eff_value = QLabel("98.7%")
        eff_value.setFont(QFont("Consolas", 14, QFont.Weight.Bold))
        
        status_layout.addWidget(status_label)
        status_layout.addWidget(self.status_value)
        status_layout.addSpacing(10)
        status_layout.addWidget(eff_label)
        status_layout.addWidget(eff_value)
        status_layout.addStretch()
        
        self.panel2.layout().addLayout(status_layout)
        self.panel2.move(self.width() - 250, 30)
        self.panel2.hide()
        
        # Panel 3: Reactor Info (Bottom-Left)
        self.panel3 = HUDPanel("REACTOR INFO", self)
        info_layout = QVBoxLayout()
        
        id_label = QLabel("🔋 REACTOR ID")
        id_label.setFont(QFont("Consolas", 8))
        id_value = QLabel("RT-MARK-VII")
        id_value.setFont(QFont("Consolas", 12, QFont.Weight.Bold))
        
        freq_label = QLabel("📡 FREQUENCY")
        freq_label.setFont(QFont("Consolas", 8))
        freq_value = QLabel("3.82 GHz")
        freq_value.setFont(QFont("Consolas", 12, QFont.Weight.Bold))
        
        info_layout.addWidget(id_label)
        info_layout.addWidget(id_value)
        info_layout.addSpacing(10)
        info_layout.addWidget(freq_label)
        info_layout.addWidget(freq_value)
        info_layout.addStretch()
        
        self.panel3.layout().addLayout(info_layout)
        self.panel3.move(30, self.height() - 230)
        self.panel3.hide()
        
        # Panel 4: Time (Bottom-Right)
        self.panel4 = HUDPanel("TIME & DATE", self)
        time_layout = QVBoxLayout()
        
        time_label = QLabel("⏰ SYSTEM TIME")
        time_label.setFont(QFont("Consolas", 8))
        self.time_value = QLabel("00:00:00")
        self.time_value.setFont(QFont("Consolas", 16, QFont.Weight.Bold))
        
        self.date_value = QLabel("00/00/0000")
        self.date_value.setFont(QFont("Consolas", 10))
        self.date_value.setStyleSheet("color: #0088ff;")
        
        time_layout.addWidget(time_label)
        time_layout.addWidget(self.time_value)
        time_layout.addWidget(self.date_value)
        time_layout.addStretch()
        
        self.panel4.layout().addLayout(time_layout)
        self.panel4.move(self.width() - 250, self.height() - 230)
        self.panel4.hide()
        
        # Update time
        self.time_timer = QTimer()
        self.time_timer.timeout.connect(self.update_time)
        self.time_timer.start(1000)
        self.update_time()
    
    def update_time(self):
        """Update time display"""
        now = datetime.now()
        self.time_value.setText(now.strftime("%H:%M:%S"))
        self.date_value.setText(now.strftime("%d/%m/%Y"))
    
    def on_reactor_click(self):
        """Handle single click"""
        print("🎤 REACTOR CLICKED - MIC ACTIVATED!")
        self.reactor.set_listening()
        self.status_value.setText("LISTENING")
        self.status_value.setStyleSheet("color: #00ff88;")
        if self.click_callback:
            self.click_callback()
    
    def on_reactor_double_click(self):
        """Handle double click"""
        print("📊 REACTOR DOUBLE-CLICKED - TOGGLE PANELS!")
        self.toggle_panels()
    
    def toggle_panels(self):
        """Toggle HUD panels"""
        self.panels_visible = not self.panels_visible
        
        if self.panels_visible:
            self.panel1.show()
            self.panel2.show()
            self.panel3.show()
            self.panel4.show()
        else:
            self.panel1.hide()
            self.panel2.hide()
            self.panel3.hide()
            self.panel4.hide()
    
    def set_listening(self):
        """Set listening state"""
        self.reactor.set_listening()
        self.status_value.setText("LISTENING")
        self.status_value.setStyleSheet("color: #00ff88;")
    
    def set_speaking(self):
        """Set speaking state"""
        self.reactor.set_speaking()
        self.status_value.setText("SPEAKING")
        self.status_value.setStyleSheet("color: #00ffff;")
    
    def set_idle(self):
        """Set idle state"""
        self.reactor.set_idle()
        self.status_value.setText("OPTIMAL")
        self.status_value.setStyleSheet("color: #00ff00;")
    
    def set_state(self, state, **kwargs):
        """Universal state setter - works with 'listening', 'processing', 'speaking', 'idle'"""
        if state == 'listening':
            self.set_listening()
        elif state == 'processing':
            # Set processing state with command text
            self.reactor.set_idle()  # Reset to default blue
            self.status_value.setText("PROCESSING")
            self.status_value.setStyleSheet("color: #ffaa00;")
            if 'command' in kwargs:
                logger_msg = f"Processing: {kwargs['command']}"
        elif state == 'speaking':
            self.set_speaking()
            if 'response' in kwargs:
                logger_msg = f"Speaking: {kwargs['response']}"
        elif state == 'idle':
            self.set_idle()
        else:
            # Default to idle
            self.set_idle()
    
    def set_click_callback(self, callback):
        """Set callback for reactor click"""
        self.click_callback = callback
    
    def mousePressEvent(self, event):
        """Start window drag"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = True
            self.offset = event.pos()
    
    def mouseMoveEvent(self, event):
        """Handle window drag"""
        if self.dragging:
            self.move(self.pos() + event.pos() - self.offset)
    
    def mouseReleaseEvent(self, event):
        """Stop window drag"""
        self.dragging = False


def main():
    """Run the UI"""
    print("🎨 JARVIS - PyQt6 ARC REACTOR UI")
    print("=" * 60)
    print("\n⚡ Professional GPU-accelerated interface")
    print("   - True transparency")
    print("   - Smooth 60 FPS animations")
    print("   - Glass-effect panels")
    print("   - Modern design\n")
    print("📋 CONTROLS:")
    print("   - SINGLE CLICK reactor = Activate mic")
    print("   - DOUBLE CLICK reactor = Toggle HUD panels")
    print("   - DRAG window = Reposition")
    print("   - ESC = Exit\n")
    
    app = QApplication(sys.argv)
    
    ui = JarvisUIQt()
    
    print("✅ Arc reactor online!")
    print("   Click to test!\n")
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

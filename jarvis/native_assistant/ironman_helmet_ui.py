"""
🎭 IRON MAN HELMET UI - Pixel-Perfect CodePen Design in Python
Exact replica of HTML/CSS Iron Man helmet with mask animation
"""

from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QRectF, QPointF
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QLinearGradient, QRadialGradient, QPainterPath, QTransform
import sys
import math


class IronManHelmet(QWidget):
    """
    Professional Iron Man Helmet UI with:
    - Animated mask open/close
    - Glowing arc reactor eyes
    - Click detection
    - State management
    """
    
    # Signals for voice integration
    clicked = pyqtSignal()
    double_clicked = pyqtSignal()
    
    # Color palette - EXACT from CSS
    RED_LIGHT = QColor(0xbf, 0x2c, 0x25)          # #bf2c25
    RED = QColor(0xad, 0x1f, 0x26)                # #ad1f26
    RED_DARK = QColor(0x97, 0x1b, 0x25)           # #971b25
    RED_BORDER = QColor(0x6e, 0x0e, 0x31)         # #6e0e31
    RED_BORDER_INTERNAL = QColor(0x7a, 0x16, 0x2f) # #7a162f
    GOLD_LIGHT = QColor(0xca, 0xb5, 0x8c)         # #cab58c
    GOLD = QColor(0xbf, 0xa8, 0x74)               # #bfa874
    GOLD_DARK = QColor(0xb7, 0x9a, 0x62)          # #b79a62
    GOLD_BORDER = QColor(0x98, 0x6f, 0x44)        # #986f44
    BLUE_GLOW = QColor(0x96, 0xcb, 0xd9)          # #96cbd9
    SKIN = QColor(0xf7, 0xc4, 0xa5)               # #f7c4a5
    SKIN_SHADOW = QColor(0xee, 0x97, 0x6b)        # #ee976b
    HAIR = QColor(0x29, 0x26, 0x26)               # #292626
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Size and position - match CSS (240x351)
        self.scale = 2.0  # Scale up for visibility
        self.helmet_width = int(240 * self.scale)
        self.helmet_height = int(351 * self.scale)
        self.resize(self.helmet_width + 40, self.helmet_height + 40)
        self._center_on_screen()
        
        # State
        self.mask_closed = True
        self.eyes_on = False
        self.is_listening = False
        self.is_speaking = False
        self.mask_rotation = 0  # 0 = closed, 60 = open
        self.eye_glow = 0  # 0 = off, 100 = full glow
        self.animation_progress = 0  # For smooth animations
        
        # Animation timers
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self._animate)
        self.animation_timer.start(33)  # 30 FPS
        
        # Click tracking
        self.last_click_time = 0
        self.click_count = 0
        
        # Dragging
        self.dragging = False
        self.drag_position = None
        
    def _center_on_screen(self):
        """Position window in bottom-right corner"""
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - self.width() - 50
        y = screen.height() - self.height() - 100
        self.move(x, y)
    
    def set_state(self, state: str, **kwargs):
        """
        Set helmet state
        
        States:
        - 'idle': Mask closed, eyes off
        - 'listening': Mask open, eyes glowing blue
        - 'processing': Mask open, eyes pulsing
        - 'speaking': Mask open, eyes bright
        """
        if state == 'idle':
            self._close_mask()
            self._eyes_off()
            self.is_listening = False
            self.is_speaking = False
            
        elif state == 'listening':
            self._open_mask()
            self._eyes_on()
            self.is_listening = True
            self.is_speaking = False
            
        elif state == 'processing':
            self._open_mask()
            self._eyes_on()
            self.is_listening = False
            self.is_speaking = False
            
        elif state == 'speaking':
            self._open_mask()
            self._eyes_on()
            self.is_listening = False
            self.is_speaking = True
    
    def _open_mask(self):
        """Animate mask opening"""
        self.mask_closed = False
    
    def _close_mask(self):
        """Animate mask closing"""
        self.mask_closed = True
    
    def _eyes_on(self):
        """Turn eyes on with glow"""
        self.eyes_on = True
    
    def _eyes_off(self):
        """Turn eyes off"""
        self.eyes_on = False
    
    def _animate(self):
        """Animation loop"""
        # Smooth mask rotation
        target_rotation = 0 if self.mask_closed else 60
        if self.mask_rotation < target_rotation:
            self.mask_rotation = min(self.mask_rotation + 3, target_rotation)
        elif self.mask_rotation > target_rotation:
            self.mask_rotation = max(self.mask_rotation - 3, target_rotation)
        
        # Smooth eye glow
        target_glow = 100 if self.eyes_on else 0
        if self.eye_glow < target_glow:
            self.eye_glow = min(self.eye_glow + 5, target_glow)
        elif self.eye_glow > target_glow:
            self.eye_glow = max(self.eye_glow - 5, target_glow)
        
        self.update()
    
    def paintEvent(self, event):
        """Draw the Iron Man helmet - EXACT CSS replica"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Base position (centered with margin)
        base_x = 20
        base_y = 20
        s = self.scale
        
        painter.save()
        painter.translate(base_x, base_y)
        painter.scale(s, s)
        
        # Draw layers in order (z-index)
        self._draw_helmet_top(painter)
        self._draw_helmet_center(painter)
        self._draw_helmet_ears(painter)
        self._draw_helmet_mandible(painter)
        self._draw_tony_face(painter)
        self._draw_mask(painter)
        
        painter.restore()
        
    def _draw_helmet_base(self, painter, cx, cy):
        """Draw red helmet base with detailed armor plates"""
        painter.setPen(QPen(self.RED_BORDER, 3))
        
        # Main helmet dome (top)
        top_gradient = QRadialGradient(cx, cy - 80, 120)
        top_gradient.setColorAt(0, self.RED)
        top_gradient.setColorAt(0.7, self.RED_DARK)
        top_gradient.setColorAt(1, self.RED_BORDER)
        painter.setBrush(QBrush(top_gradient))
        
        top_dome = QRectF(cx - 90, cy - 160, 180, 120)
        painter.drawEllipse(top_dome)
        
        # Forehead plate (angular)
        forehead_path = QPainterPath()
        forehead_path.moveTo(cx - 80, cy - 100)
        forehead_path.lineTo(cx - 70, cy - 120)
        forehead_path.lineTo(cx + 70, cy - 120)
        forehead_path.lineTo(cx + 80, cy - 100)
        forehead_path.closeSubpath()
        painter.fillPath(forehead_path, QBrush(self.RED_LIGHT))
        painter.drawPath(forehead_path)
        
        # Side panels (ears)
        ear_gradient_left = QLinearGradient(cx - 120, cy - 50, cx - 90, cy - 50)
        ear_gradient_left.setColorAt(0, self.RED_DARK)
        ear_gradient_left.setColorAt(1, self.RED)
        painter.setBrush(QBrush(ear_gradient_left))
        ear_left = QRectF(cx - 125, cy - 60, 45, 110)
        painter.drawRoundedRect(ear_left, 15, 15)
        
        ear_gradient_right = QLinearGradient(cx + 90, cy - 50, cx + 120, cy - 50)
        ear_gradient_right.setColorAt(0, self.RED)
        ear_gradient_right.setColorAt(1, self.RED_DARK)
        painter.setBrush(QBrush(ear_gradient_right))
        ear_right = QRectF(cx + 80, cy - 60, 45, 110)
        painter.drawRoundedRect(ear_right, 15, 15)
        
        # Cheek armor plates
        painter.setBrush(QBrush(self.RED))
        left_cheek = QRectF(cx - 95, cy - 40, 55, 90)
        right_cheek = QRectF(cx + 40, cy - 40, 55, 90)
        painter.drawRoundedRect(left_cheek, 20, 20)
        painter.drawRoundedRect(right_cheek, 20, 20)
        
        # Jaw/chin armor
        jaw_path = QPainterPath()
        jaw_path.moveTo(cx - 75, cy + 50)
        jaw_path.quadTo(cx - 65, cy + 90, cx - 50, cy + 110)
        jaw_path.lineTo(cx + 50, cy + 110)
        jaw_path.quadTo(cx + 65, cy + 90, cx + 75, cy + 50)
        jaw_path.lineTo(cx + 60, cy + 45)
        jaw_path.lineTo(cx - 60, cy + 45)
        jaw_path.closeSubpath()
        
        jaw_gradient = QLinearGradient(cx, cy + 50, cx, cy + 110)
        jaw_gradient.setColorAt(0, self.RED)
        jaw_gradient.setColorAt(1, self.RED_DARK)
        painter.setBrush(QBrush(jaw_gradient))
        painter.drawPath(jaw_path)
        
        # Neck guard
        neck_rect = QRectF(cx - 40, cy + 105, 80, 25)
        painter.setBrush(QBrush(self.RED_DARK))
        painter.drawRoundedRect(neck_rect, 10, 10)
    
    def _draw_face(self, painter, cx, cy):
        """Draw Tony Stark's face"""
        painter.setPen(QPen(self.RED_BORDER, 2))
        painter.setBrush(QBrush(self.SKIN))
        
        # Face oval
        face_rect = QRectF(cx - 60, cy - 60, 120, 160)
        painter.drawEllipse(face_rect)
        
        # Hair
        painter.setBrush(QBrush(self.HAIR))
        hair_rect = QRectF(cx - 50, cy - 80, 100, 50)
        painter.drawEllipse(hair_rect)
        
        # Eyebrows
        painter.setPen(QPen(self.HAIR, 4))
        painter.drawLine(cx - 35, cy - 20, cx - 10, cy - 25)
        painter.drawLine(cx + 10, cy - 25, cx + 35, cy - 20)
        
        # Nose shadow
        nose_grad = QLinearGradient(cx - 10, cy, cx + 10, cy + 20)
        nose_grad.setColorAt(0, Qt.GlobalColor.transparent)
        nose_grad.setColorAt(1, self.SKIN_SHADOW)
        painter.setBrush(QBrush(nose_grad))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QRectF(cx - 8, cy, 16, 30))
        
        # Beard
        painter.setBrush(QBrush(self.HAIR))
        painter.setPen(QPen(self.HAIR, 2))
        beard_path = QPainterPath()
        beard_path.moveTo(cx - 30, cy + 60)
        beard_path.quadTo(cx, cy + 75, cx + 30, cy + 60)
        beard_path.lineTo(cx + 25, cy + 50)
        beard_path.lineTo(cx - 25, cy + 50)
        beard_path.closeSubpath()
        painter.drawPath(beard_path)
    
    def _draw_mask(self, painter, cx, cy):
        """Draw detailed gold mask with rotation effect"""
        painter.save()
        
        # Apply 3D rotation effect
        scale_y = 1.0 - (self.mask_rotation / 150.0)  # Perspective scale
        offset_y = -self.mask_rotation * 2  # Move up when opening
        
        painter.translate(cx, cy + offset_y)
        painter.scale(1.0, scale_y)
        painter.translate(-cx, -cy)
        
        # Mask opacity based on rotation
        opacity = max(0, 255 - int(self.mask_rotation * 2.5))
        
        if opacity > 10:  # Only draw if visible
            painter.setPen(QPen(self.GOLD_BORDER, 4))
            
            # Gold gradient for metallic effect
            gold_gradient = QLinearGradient(cx - 80, cy - 100, cx + 80, cy + 80)
            gold_light = QColor(self.GOLD_LIGHT)
            gold_mid = QColor(self.GOLD)
            gold_dark = QColor(self.GOLD_DARK)
            gold_light.setAlpha(opacity)
            gold_mid.setAlpha(opacity)
            gold_dark.setAlpha(opacity)
            gold_gradient.setColorAt(0, gold_light)
            gold_gradient.setColorAt(0.5, gold_mid)
            gold_gradient.setColorAt(1, gold_dark)
            
            # Forehead center piece (triangular)
            forehead_path = QPainterPath()
            forehead_path.moveTo(cx, cy - 130)
            forehead_path.lineTo(cx - 35, cy - 95)
            forehead_path.lineTo(cx + 35, cy - 95)
            forehead_path.closeSubpath()
            painter.setBrush(QBrush(gold_gradient))
            painter.drawPath(forehead_path)
            
            # Forehead left plate
            left_forehead = QPainterPath()
            left_forehead.moveTo(cx - 35, cy - 95)
            left_forehead.lineTo(cx - 75, cy - 105)
            left_forehead.lineTo(cx - 70, cy - 60)
            left_forehead.lineTo(cx - 35, cy - 70)
            left_forehead.closeSubpath()
            painter.drawPath(left_forehead)
            
            # Forehead right plate
            right_forehead = QPainterPath()
            right_forehead.moveTo(cx + 35, cy - 95)
            right_forehead.lineTo(cx + 75, cy - 105)
            right_forehead.lineTo(cx + 70, cy - 60)
            right_forehead.lineTo(cx + 35, cy - 70)
            right_forehead.closeSubpath()
            painter.drawPath(right_forehead)
            
            # Left cheek plate (angular)
            left_cheek_path = QPainterPath()
            left_cheek_path.moveTo(cx - 85, cy - 50)
            left_cheek_path.lineTo(cx - 40, cy - 60)
            left_cheek_path.lineTo(cx - 40, cy + 30)
            left_cheek_path.lineTo(cx - 70, cy + 40)
            left_cheek_path.closeSubpath()
            painter.drawPath(left_cheek_path)
            
            # Right cheek plate (angular)
            right_cheek_path = QPainterPath()
            right_cheek_path.moveTo(cx + 85, cy - 50)
            right_cheek_path.lineTo(cx + 40, cy - 60)
            right_cheek_path.lineTo(cx + 40, cy + 30)
            right_cheek_path.lineTo(cx + 70, cy + 40)
            right_cheek_path.closeSubpath()
            painter.drawPath(right_cheek_path)
            
            # Eyes (with glow) - BEFORE other mask parts so they show through
            if self.eye_glow > 0:
                self._draw_eyes(painter, cx, cy, opacity)
            
            # Nose bridge (center vertical)
            nose_bridge = QRectF(cx - 8, cy - 30, 16, 50)
            painter.drawRoundedRect(nose_bridge, 5, 5)
            
            # Mouth area (angular)
            mouth_path = QPainterPath()
            mouth_path.moveTo(cx - 55, cy + 45)
            mouth_path.lineTo(cx - 35, cy + 65)
            mouth_path.lineTo(cx + 35, cy + 65)
            mouth_path.lineTo(cx + 55, cy + 45)
            mouth_path.lineTo(cx + 35, cy + 35)
            mouth_path.lineTo(cx - 35, cy + 35)
            mouth_path.closeSubpath()
            painter.drawPath(mouth_path)
            
            # Chin plate (bottom)
            chin_path = QPainterPath()
            chin_path.moveTo(cx - 40, cy + 65)
            chin_path.lineTo(cx - 30, cy + 95)
            chin_path.lineTo(cx + 30, cy + 95)
            chin_path.lineTo(cx + 40, cy + 65)
            chin_path.closeSubpath()
            painter.drawPath(chin_path)
            
            # Detail lines (panel separations)
            border_color = QColor(self.GOLD_BORDER)
            border_color.setAlpha(opacity)
            painter.setPen(QPen(border_color, 2))
            
            # Vertical center line
            painter.drawLine(cx, cy - 95, cx, cy + 95)
            
            # Horizontal lines
            painter.drawLine(cx - 70, cy - 30, cx + 70, cy - 30)
            painter.drawLine(cx - 60, cy + 10, cx + 60, cy + 10)
        
        painter.restore()
    
    def _draw_eyes(self, painter, cx, cy, mask_opacity):
        """Draw glowing eyes"""
        # Glow effect
        glow_alpha = int((self.eye_glow / 100) * 255)
        glow_alpha = min(glow_alpha, mask_opacity)
        
        # Left eye
        left_eye_center = QPointF(cx - 35, cy - 15)
        self._draw_single_eye(painter, left_eye_center, glow_alpha)
        
        # Right eye
        right_eye_center = QPointF(cx + 35, cy - 15)
        self._draw_single_eye(painter, right_eye_center, glow_alpha)
    
    def _draw_single_eye(self, painter, center, alpha):
        """Draw a single glowing arc reactor eye - BRIGHT AND VISIBLE"""
        # Massive outer glow
        glow_gradient = QRadialGradient(center, 40)
        glow_color = QColor(self.BLUE_GLOW)
        glow_color.setAlpha(min(alpha, 200))
        glow_gradient.setColorAt(0, glow_color)
        glow_gradient.setColorAt(0.5, QColor(self.BLUE_GLOW.red(), self.BLUE_GLOW.green(), self.BLUE_GLOW.blue(), alpha // 2))
        glow_gradient.setColorAt(1, Qt.GlobalColor.transparent)
        painter.setBrush(QBrush(glow_gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(center, 40, 40)
        
        # Mid glow layer
        mid_glow = QRadialGradient(center, 30)
        mid_color = QColor(255, 255, 255)
        mid_color.setAlpha(alpha)
        mid_glow.setColorAt(0, mid_color)
        mid_glow.setColorAt(1, Qt.GlobalColor.transparent)
        painter.setBrush(QBrush(mid_glow))
        painter.drawEllipse(center, 30, 30)
        
        # Eye shape (Iron Man angular style)
        eye_path = QPainterPath()
        eye_path.moveTo(center.x() - 28, center.y())
        eye_path.lineTo(center.x() - 10, center.y() - 12)
        eye_path.lineTo(center.x() + 10, center.y() - 12)
        eye_path.lineTo(center.x() + 28, center.y())
        eye_path.lineTo(center.x() + 10, center.y() + 12)
        eye_path.lineTo(center.x() - 10, center.y() + 12)
        eye_path.closeSubpath()
        
        # Bright white eye fill
        eye_color = QColor(255, 255, 255)
        eye_color.setAlpha(alpha)
        painter.setBrush(QBrush(eye_color))
        painter.setPen(QPen(QColor(self.BLUE_GLOW), 2))
        painter.drawPath(eye_path)
        
        # Inner core (super bright)
        core_gradient = QRadialGradient(center, 15)
        core_white = QColor(255, 255, 255)
        core_white.setAlpha(alpha)
        core_blue = QColor(self.BLUE_GLOW)
        core_blue.setAlpha(alpha)
        core_gradient.setColorAt(0, core_white)
        core_gradient.setColorAt(0.6, core_blue)
        core_gradient.setColorAt(1, Qt.GlobalColor.transparent)
        painter.setBrush(QBrush(core_gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(center, 15, 15)
        
        # Center bright spot
        center_spot = QRadialGradient(center, 8)
        spot_color = QColor(255, 255, 255)
        spot_color.setAlpha(alpha)
        center_spot.setColorAt(0, spot_color)
        center_spot.setColorAt(1, QColor(self.BLUE_GLOW.red(), self.BLUE_GLOW.green(), self.BLUE_GLOW.blue(), alpha))
        painter.setBrush(QBrush(center_spot))
        painter.drawEllipse(center, 8, 8)
    
    def mousePressEvent(self, event):
        """Handle mouse press"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.pos()
            self.dragging = False
    
    def mouseMoveEvent(self, event):
        """Handle dragging"""
        if event.buttons() == Qt.MouseButton.LeftButton and self.drag_position:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            self.dragging = True
    
    def mouseReleaseEvent(self, event):
        """Handle click (single/double)"""
        if event.button() == Qt.MouseButton.LeftButton and not self.dragging:
            from time import time
            current_time = time()
            
            # Check if within face area
            cx = self.width() // 2
            cy = self.height() // 2
            dx = event.position().x() - cx
            dy = event.position().y() - cy
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance < 100:  # Within face area
                if current_time - self.last_click_time < 0.3:
                    # Double click
                    self.double_clicked.emit()
                    self.click_count = 0
                else:
                    # Single click
                    self.clicked.emit()
                    self.click_count = 1
                
                self.last_click_time = current_time
        
        self.drag_position = None


# Test the helmet
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    helmet = IronManHelmet()
    helmet.show()
    
    # Test animation sequence
    def test_sequence():
        import time
        states = [
            ('idle', 2),
            ('listening', 3),
            ('speaking', 2),
            ('idle', 2),
        ]
        
        for state, duration in states:
            helmet.set_state(state)
            QApplication.processEvents()
            time.sleep(duration)
    
    # Run test after 1 second
    QTimer.singleShot(1000, test_sequence)
    
    sys.exit(app.exec())

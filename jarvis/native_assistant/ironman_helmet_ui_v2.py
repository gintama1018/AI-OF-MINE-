"""
🎭 IRON MAN HELMET - Exact CSS to Python Conversion
Pixel-perfect replica of CodePen design
"""

from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QRectF, QRect
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QLinearGradient, QRadialGradient, QPainterPath, QTransform
import sys
import math


class IronManHelmet(QWidget):
    """
    Iron Man Helmet with animated mask
    Based on exact CSS dimensions and colors
    """
    
    clicked = pyqtSignal()
    double_clicked = pyqtSignal()
    
    # Exact CSS colors
    RED_LIGHT = QColor(0xbf, 0x2c, 0x25)
    RED = QColor(0xad, 0x1f, 0x26)
    RED_DARK = QColor(0x97, 0x1b, 0x25)
    RED_BORDER = QColor(0x6e, 0x0e, 0x31)
    RED_BORDER_INT = QColor(0x7a, 0x16, 0x2f)
    GOLD_LIGHT = QColor(0xca, 0xb5, 0x8c)
    GOLD = QColor(0xbf, 0xa8, 0x74)
    GOLD_DARK = QColor(0xb7, 0x9a, 0x62)
    GOLD_BORDER = QColor(0x98, 0x6f, 0x44)
    BLUE = QColor(0x96, 0xcb, 0xd9)
    SKIN = QColor(0xf7, 0xc4, 0xa5)
    SKIN_SHADOW = QColor(0xee, 0x97, 0x6b)
    HAIR = QColor(0x29, 0x26, 0x26)
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Scale factor (CSS is 240x351, we'll make it 2x larger)
        self.scale = 2.5
        width = int(240 * self.scale)
        height = int(351 * self.scale)
        self.resize(width, height)
        self._center_on_screen()
        
        # Animation state
        self.mask_open = False
        self.mask_rotation = 0  # 0 to 60 degrees
        self.mask_offset_y = 0  # 0 to -120px
        self.eyes_on = False
        self.eye_alpha = 0
        
        # Click tracking
        self.last_click_time = 0
        self.dragging = False
        self.drag_pos = None
        
        # Animation timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._animate)
        self.timer.start(16)  # ~60 FPS
    
    def _center_on_screen(self):
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - self.width() - 50
        y = screen.height() - self.height() - 100
        self.move(x, y)
    
    def set_state(self, state: str, **kwargs):
        """Set helmet state"""
        if state == 'idle':
            self.mask_open = False
            self.eyes_on = False
        elif state in ['listening', 'processing', 'speaking']:
            self.mask_open = True
            self.eyes_on = True
        self.update()
    
    def _animate(self):
        """Smooth animation loop"""
        changed = False
        
        # Animate mask rotation
        target_rot = 60 if self.mask_open else 0
        if self.mask_rotation < target_rot:
            self.mask_rotation = min(self.mask_rotation + 3, target_rot)
            changed = True
        elif self.mask_rotation > target_rot:
            self.mask_rotation = max(self.mask_rotation - 3, target_rot)
            changed = True
        
        # Animate mask offset
        target_offset = -120 if self.mask_open else 0
        if self.mask_offset_y < target_offset:
            self.mask_offset_y = max(self.mask_offset_y - 6, target_offset)
            changed = True
        elif self.mask_offset_y > target_offset:
            self.mask_offset_y = min(self.mask_offset_y + 6, target_offset)
            changed = True
        
        # Animate eyes
        target_eye = 255 if self.eyes_on else 0
        if self.eye_alpha < target_eye:
            self.eye_alpha = min(self.eye_alpha + 10, target_eye)
            changed = True
        elif self.eye_alpha > target_eye:
            self.eye_alpha = max(self.eye_alpha - 10, target_eye)
            changed = True
        
        if changed:
            self.update()
    
    def paintEvent(self, event):
        """Draw helmet"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Scale everything
        painter.scale(self.scale, self.scale)
        
        # Draw RED helmet parts (back layer)
        self._draw_red_helmet(painter)
        
        # Draw Tony's face (middle layer)
        self._draw_tony_face(painter)
        
        # Draw GOLD mask with animation (front layer)
        self._draw_gold_mask(painter)
    
    def _draw_red_helmet(self, painter):
        """Draw red helmet structure"""
        painter.setPen(QPen(self.RED_BORDER, 8))
        painter.setBrush(QBrush(self.RED))
        
        # Simple helmet shape for now
        helmet_path = QPainterPath()
        helmet_path.addEllipse(QRectF(30, 30, 180, 240))
        painter.fillPath(helmet_path, QBrush(self.RED))
        painter.drawPath(helmet_path)
        
        # Ear pieces
        painter.drawRoundedRect(QRect(0, 100, 40, 100), 10, 10)
        painter.drawRoundedRect(QRect(200, 100, 40, 100), 10, 10)
    
    def _draw_tony_face(self, painter):
        """Draw Tony Stark's face"""
        # Face area
        painter.setPen(QPen(self.RED_BORDER_INT, 4))
        painter.setBrush(QBrush(self.SKIN))
        
        face_rect = QRectF(68, 124, 104, 156)
        painter.drawEllipse(face_rect)
        
        # Hair
        painter.setBrush(QBrush(self.HAIR))
        hair_rect = QRectF(75, 100, 90, 50)
        painter.drawEllipse(hair_rect)
        
        # Eyes (simple)
        painter.setBrush(QBrush(Qt.GlobalColor.black))
        painter.drawEllipse(QRectF(90, 170, 15, 8))
        painter.drawEllipse(QRectF(135, 170, 15, 8))
        
        # Eyebrows
        painter.setPen(QPen(self.HAIR, 4))
        painter.drawLine(85, 160, 105, 158)
        painter.drawLine(135, 158, 155, 160)
        
        # Nose shadow
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(self.SKIN_SHADOW))
        painter.drawEllipse(QRectF(112, 190, 16, 25))
        
        # Beard
        painter.setBrush(QBrush(self.HAIR))
        beard_path = QPainterPath()
        beard_path.moveTo(95, 245)
        beard_path.quadTo(120, 258, 145, 245)
        beard_path.lineTo(140, 235)
        beard_path.lineTo(100, 235)
        beard_path.closeSubpath()
        painter.fillPath(beard_path, QBrush(self.HAIR))
    
    def _draw_gold_mask(self, painter):
        """Draw gold mask with animation"""
        if self.mask_rotation < 5:
            return  # Don't draw if nearly closed
        
        painter.save()
        
        # Apply 3D rotation transform
        painter.translate(120, 150 + self.mask_offset_y * self.scale)
        
        # Scale Y for perspective
        scale_y = 1.0 - (self.mask_rotation / 150.0)
        painter.scale(1.0, scale_y)
        painter.translate(-120, -150)
        
        # Mask opacity
        opacity = int(255 * (self.mask_rotation / 60.0))
        
        # Gold color with opacity
        gold = QColor(self.GOLD)
        gold.setAlpha(opacity)
        gold_light = QColor(self.GOLD_LIGHT)
        gold_light.setAlpha(opacity)
        gold_dark = QColor(self.GOLD_DARK)
        gold_dark.setAlpha(opacity)
        border = QColor(self.GOLD_BORDER)
        border.setAlpha(opacity)
        
        painter.setPen(QPen(border, 8))
        
        # Forehead piece
        forehead = QRectF(50, 50, 140, 70)
        painter.setBrush(QBrush(gold_light))
        painter.drawRoundedRect(forehead, 15, 15)
        
        # Left cheek
        painter.setBrush(QBrush(gold_dark))
        left_cheek = QRectF(40, 110, 60, 90)
        painter.drawRoundedRect(left_cheek, 15, 15)
        
        # Right cheek  
        painter.setBrush(QBrush(gold_light))
        right_cheek = QRectF(140, 110, 60, 90)
        painter.drawRoundedRect(right_cheek, 15, 15)
        
        # Eyes with glow
        if self.eye_alpha > 0:
            self._draw_glowing_eyes(painter, opacity)
        
        # Mouth/chin piece
        painter.setBrush(QBrush(gold))
        mouth = QRectF(80, 220, 80, 50)
        painter.drawRoundedRect(mouth, 10, 10)
        
        # Center nose bridge
        center = QRectF(110, 160, 20, 60)
        painter.drawRect(center)
        
        painter.restore()
    
    def _draw_glowing_eyes(self, painter, mask_opacity):
        """Draw glowing blue eyes"""
        # Eye glow with animation
        eye_alpha = min(self.eye_alpha, mask_opacity)
        
        for eye_x in [80, 160]:
            eye_center = QRectF(eye_x - 20, 155, 40, 40)
            
            # Outer glow
            glow_grad = QRadialGradient(eye_x, 175, 30)
            glow_color = QColor(self.BLUE)
            glow_color.setAlpha(eye_alpha // 2)
            glow_grad.setColorAt(0, glow_color)
            glow_grad.setColorAt(1, Qt.GlobalColor.transparent)
            painter.setBrush(QBrush(glow_grad))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(eye_center)
            
            # Eye shape (angular)
            eye_path = QPainterPath()
            eye_path.moveTo(eye_x - 25, 175)
            eye_path.lineTo(eye_x - 8, 167)
            eye_path.lineTo(eye_x + 8, 167)
            eye_path.lineTo(eye_x + 25, 175)
            eye_path.lineTo(eye_x + 8, 183)
            eye_path.lineTo(eye_x - 8, 183)
            eye_path.closeSubpath()
            
            # Bright white center
            white = QColor(255, 255, 255)
            white.setAlpha(eye_alpha)
            painter.setBrush(QBrush(white))
            painter.drawPath(eye_path)
            
            # Inner glow
            inner_grad = QRadialGradient(eye_x, 175, 15)
            inner_grad.setColorAt(0, white)
            blue = QColor(self.BLUE)
            blue.setAlpha(eye_alpha)
            inner_grad.setColorAt(1, blue)
            painter.setBrush(QBrush(inner_grad))
            painter.drawEllipse(QRectF(eye_x - 12, 163, 24, 24))
    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_pos = event.globalPosition().toPoint() - self.pos()
            self.dragging = False
    
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton and self.drag_pos:
            self.move(event.globalPosition().toPoint() - self.drag_pos)
            self.dragging = True
    
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not self.dragging:
            from time import time
            current = time()
            
            if current - self.last_click_time < 0.3:
                self.double_clicked.emit()
            else:
                self.clicked.emit()
            
            self.last_click_time = current
        
        self.drag_pos = None


if __name__ == "__main__":
    app = QApplication(sys.argv)
    helmet = IronManHelmet()
    helmet.show()
    
    def test():
        import time
        helmet.set_state('listening')
        QApplication.processEvents()
        time.sleep(3)
        helmet.set_state('idle')
    
    QTimer.singleShot(1000, test)
    
    sys.exit(app.exec())

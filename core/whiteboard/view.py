"""
Whiteboard View - zoom, pan, grid, touch support
"""
from PySide6.QtWidgets import QGraphicsView
from PySide6.QtGui import QPainter, QPen, QColor
from PySide6.QtCore import Qt, QRectF

class WhiteboardView(QGraphicsView):
    def __init__(self, scene, parent=None):
        super().__init__(scene, parent)
        self.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        self.setViewportUpdateMode(QGraphicsView.ViewportUpdateMode.FullViewportUpdate)
        self.setDragMode(QGraphicsView.DragMode.RubberBandDrag)
        self.setBackgroundBrush(QColor("#ffffff"))
        self._zoom = 1.0
        self._pan = False
        self._last_pan_point = None
        self.grid_enabled = True
        self.grid_type = "dots"
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)

    def set_grid(self, enabled=True, grid_type="dots"):
        self.grid_enabled = enabled
        self.grid_type = grid_type
        self.viewport().update()

    def wheelEvent(self, event):
        # Ctrl + wheel zoom
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            angle = event.angleDelta().y()
            factor = 1.15 if angle > 0 else 1/1.15
            self.zoom(factor)
        else:
            super().wheelEvent(event)

    def zoom(self, factor):
        self._zoom *= factor
        self._zoom = max(0.1, min(5.0, self._zoom))
        self.scale(factor, factor)

    def zoom_in(self):
        self.zoom(1.25)

    def zoom_out(self):
        self.zoom(1/1.25)

    def reset_zoom(self):
        self.resetTransform()
        self._zoom = 1.0

    def set_hand_mode(self, enabled):
        if enabled:
            self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        else:
            self.setDragMode(QGraphicsView.DragMode.RubberBandDrag)

    def drawBackground(self, painter, rect):
        super().drawBackground(painter, rect)
        if not self.grid_enabled:
            return
        # grid drawing - light
        left = int(rect.left()) - (int(rect.left()) % 25)
        top = int(rect.top()) - (int(rect.top()) % 25)
        if self.grid_type == "dots":
            painter.setPen(QPen(QColor("#e2e8f0"), 1))
            for x in range(left, int(rect.right()), 25):
                for y in range(top, int(rect.bottom()), 25):
                    painter.drawPoint(x,y)
        elif self.grid_type == "lines":
            painter.setPen(QPen(QColor("#f1f5f9"), 1))
            for x in range(left, int(rect.right()), 25):
                painter.drawLine(x, int(rect.top()), x, int(rect.bottom()))
            for y in range(top, int(rect.bottom()), 25):
                painter.drawLine(int(rect.left()), y, int(rect.right()), y)
        elif self.grid_type == "ruled":
            painter.setPen(QPen(QColor("#dbeafe"), 1))
            for y in range(top, int(rect.bottom()), 35):
                painter.drawLine(int(rect.left()), y, int(rect.right()), y)
            # margin line
            painter.setPen(QPen(QColor("#fecaca"), 1))
            painter.drawLine(left+50, int(rect.top()), left+50, int(rect.bottom()))

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.MiddleButton or (event.button() == Qt.MouseButton.LeftButton and event.modifiers() & Qt.KeyboardModifier.SpaceModifier):
            self._pan = True
            self._last_pan_point = event.pos()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._pan:
            delta = event.pos() - self._last_pan_point
            self._last_pan_point = event.pos()
            self.horizontalScrollBar().setValue(self.horizontalScrollBar().value() - delta.x())
            self.verticalScrollBar().setValue(self.verticalScrollBar().value() - delta.y())
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if self._pan:
            self._pan = False
            self.setCursor(Qt.CursorShape.ArrowCursor)
            return
        super().mouseReleaseEvent(event)

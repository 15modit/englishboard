"""
Custom QGraphicsItems for MODIT EnglishBoard
"""
from PySide6.QtWidgets import QGraphicsItem, QGraphicsTextItem, QGraphicsPathItem, QGraphicsRectItem
from PySide6.QtGui import QPen, QBrush, QPainterPath, QColor, QFont
from PySide6.QtCore import QRectF, Qt

class ResizableTextItem(QGraphicsTextItem):
    """Text item with formatting support"""
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable, True)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable, True)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsFocusable, True)
        self.setTextInteractionFlags(Qt.TextInteractionFlag.TextEditorInteraction)
        font = QFont("Segoe UI", 16)
        self.setFont(font)
        self.setDefaultTextColor(QColor("#0f172a"))

    def to_dict(self):
        pos = self.pos()
        return {
            "type":"text",
            "x": pos.x(), "y": pos.y(),
            "text": self.toPlainText(),
            "font_family": self.font().family(),
            "font_size": self.font().pointSize(),
            "bold": self.font().bold(),
            "italic": self.font().italic(),
            "color": self.defaultTextColor().name(),
            "z": self.zValue()
        }

    @staticmethod
    def from_dict(d):
        item = ResizableTextItem(d.get("text",""))
        item.setPos(d.get("x",0), d.get("y",0))
        font = QFont(d.get("font_family","Segoe UI"), d.get("font_size",16))
        font.setBold(d.get("bold",False))
        font.setItalic(d.get("italic",False))
        item.setFont(font)
        item.setDefaultTextColor(QColor(d.get("color","#0f172a")))
        item.setZValue(d.get("z",0))
        return item

class ShapeItem(QGraphicsPathItem):
    """Generic shape item"""
    def __init__(self, shape_type="rectangle", rect=QRectF(0,0,120,80), pen_color=QColor("#2563eb"), brush_color=QColor("transparent"), pen_width=2, parent=None):
        super().__init__(parent)
        self.shape_type = shape_type
        self._rect = rect
        self.pen_color = pen_color
        self.brush_color = brush_color
        self.pen_width = pen_width
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable, True)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable, True)
        self.rebuild_path()
    
    def rebuild_path(self):
        path = QPainterPath()
        r = self._rect
        if self.shape_type == "rectangle":
            path.addRect(r)
        elif self.shape_type == "circle":
            path.addEllipse(r)
        elif self.shape_type == "triangle":
            path.moveTo(r.center().x(), r.top())
            path.lineTo(r.right(), r.bottom())
            path.lineTo(r.left(), r.bottom())
            path.closeSubpath()
        elif self.shape_type == "line":
            path.moveTo(r.topLeft())
            path.lineTo(r.bottomRight())
        elif self.shape_type == "arrow":
            path.moveTo(r.left(), r.center().y())
            path.lineTo(r.right()-20, r.center().y())
            path.lineTo(r.right()-20, r.top())
            path.lineTo(r.right(), r.center().y())
            path.lineTo(r.right()-20, r.bottom())
            path.lineTo(r.right()-20, r.center().y())
        elif self.shape_type == "polygon":
            import math
            cx, cy = r.center().x(), r.center().y()
            rx, ry = r.width()/2, r.height()/2
            points = 5
            for i in range(points+1):
                angle = math.radians(72*i - 90)
                x = cx + rx*math.cos(angle)
                y = cy + ry*math.sin(angle)
                if i==0:
                    path.moveTo(x,y)
                else:
                    path.lineTo(x,y)
        elif self.shape_type == "speech_bubble":
            # rounded rect + tail
            path.addRoundedRect(r.adjusted(0,0,-20,0), 12, 12)
            path.moveTo(r.right()-30, r.bottom()-20)
            path.lineTo(r.right()+5, r.bottom()+10)
            path.lineTo(r.right()-10, r.bottom()-10)
        self.setPath(path)
        self.setPen(QPen(self.pen_color, self.pen_width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        if self.brush_color.alpha() > 0 or self.brush_color.name() != "#00000000":
            self.setBrush(QBrush(self.brush_color))
        else:
            self.setBrush(QBrush(Qt.BrushStyle.NoBrush))

    def to_dict(self):
        pos = self.pos()
        return {
            "type":"shape",
            "shape_type": self.shape_type,
            "x": pos.x(), "y": pos.y(),
            "w": self._rect.width(), "h": self._rect.height(),
            "pen_color": self.pen_color.name(),
            "brush_color": self.brush_color.name() if self.brush_color.isValid() else "transparent",
            "pen_width": self.pen_width,
            "z": self.zValue()
        }

    @staticmethod
    def from_dict(d):
        rect = QRectF(0,0,d.get("w",120), d.get("h",80))
        pen_c = QColor(d.get("pen_color","#2563eb"))
        brush_s = d.get("brush_color","transparent")
        brush_c = QColor(brush_s) if brush_s != "transparent" else QColor("transparent")
        item = ShapeItem(d.get("shape_type","rectangle"), rect, pen_c, brush_c, d.get("pen_width",2))
        item.setPos(d.get("x",0), d.get("y",0))
        item.setZValue(d.get("z",0))
        return item

class PenStrokeItem(QGraphicsPathItem):
    """Freehand pen stroke"""
    def __init__(self, path: QPainterPath, color=QColor("#0f172a"), width=3, opacity=1.0, parent=None):
        super().__init__(parent)
        self.setPath(path)
        pen = QPen(color, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        self.setPen(pen)
        self.setOpacity(opacity)
        self._color = color
        self._width = width
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable, True)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable, False)

    def to_dict(self):
        # Simplify: store path as SVG-ish points
        path = self.path()
        points = []
        for i in range(path.elementCount()):
            e = path.elementAt(i)
            points.append((e.x, e.y, e.type))
        return {
            "type":"stroke",
            "points": points,
            "color": self._color.name(),
            "width": self._width,
            "opacity": self.opacity(),
            "x": self.pos().x(), "y": self.pos().y(),
            "z": self.zValue()
        }

    @staticmethod
    def from_dict(d):
        path = QPainterPath()
        pts = d.get("points",[])
        for idx, (x,y,typ) in enumerate(pts):
            if idx==0:
                path.moveTo(x,y)
            else:
                # typ: 0 MoveTo, 1 LineTo, 2 CurveTo etc simplified to line
                path.lineTo(x,y)
        color = QColor(d.get("color","#0f172a"))
        width = d.get("width",3)
        item = PenStrokeItem(path, color, width, d.get("opacity",1.0))
        item.setPos(d.get("x",0), d.get("y",0))
        item.setZValue(d.get("z",0))
        return item

"""
Whiteboard Scene - handles drawing, tools, undo/redo
"""
from PySide6.QtWidgets import QGraphicsScene
from PySide6.QtGui import QPainterPath, QPen, QColor, QUndoStack, QUndoCommand
from PySide6.QtCore import Qt, QPointF
from .tools import ToolType
from .items import ResizableTextItem, ShapeItem, PenStrokeItem

class AddItemCommand(QUndoCommand):
    def __init__(self, scene, item, description="Add Item"):
        super().__init__(description)
        self.scene = scene
        self.item = item
    def undo(self):
        self.scene.removeItem(self.item)
    def redo(self):
        self.scene.addItem(self.item)

class RemoveItemsCommand(QUndoCommand):
    def __init__(self, scene, items):
        super().__init__("Remove Items")
        self.scene = scene
        self.items = items
    def undo(self):
        for it in self.items:
            self.scene.addItem(it)
    def redo(self):
        for it in self.items:
            self.scene.removeItem(it)

class WhiteboardScene(QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSceneRect(-5000, -5000, 10000, 10000)  # infinite-ish
        self.current_tool = ToolType.PEN
        self.pen_color = QColor("#0f172a")
        self.pen_width = 3
        self.is_drawing = False
        self.current_path = None
        self.current_path_item = None
        self.start_pos = QPointF()
        self.preview_item = None
        self.undo_stack = QUndoStack(self)
        self.grid_enabled = False
        self.grid_type = "dots"  # dots, lines, none

        # For shape drawing
        self.shape_start = QPointF()

    def set_tool(self, tool: ToolType):
        self.current_tool = tool

    def set_pen_color(self, color: QColor):
        self.pen_color = color

    def set_pen_width(self, width: int):
        self.pen_width = width

    def mousePressEvent(self, event):
        pos = event.scenePos()
        self.start_pos = pos
        self.shape_start = pos

        if self.current_tool in (ToolType.PEN, ToolType.PENCIL, ToolType.MARKER, ToolType.HIGHLIGHTER, ToolType.LASER):
            self.is_drawing = True
            self.current_path = QPainterPath()
            self.current_path.moveTo(pos)
            width = self.pen_width
            opacity = 1.0
            if self.current_tool == ToolType.MARKER:
                width = self.pen_width + 3
            elif self.current_tool == ToolType.HIGHLIGHTER:
                width = 18
                opacity = 0.4
            elif self.current_tool == ToolType.PENCIL:
                width = 1
            elif self.current_tool == ToolType.LASER:
                width = 4
            self.current_path_item = PenStrokeItem(self.current_path, self.pen_color, width, opacity)
            self.addItem(self.current_path_item)
        elif self.current_tool in (ToolType.RECTANGLE, ToolType.CIRCLE, ToolType.TRIANGLE, ToolType.LINE, ToolType.ARROW, ToolType.POLYGON, ToolType.SPEECH_BUBBLE):
            self.is_drawing = True
            # preview
            shape_map = {
                ToolType.RECTANGLE: "rectangle",
                ToolType.CIRCLE: "circle",
                ToolType.TRIANGLE: "triangle",
                ToolType.LINE: "line",
                ToolType.ARROW: "arrow",
                ToolType.POLYGON: "polygon",
                ToolType.SPEECH_BUBBLE: "speech_bubble"
            }
            st = shape_map.get(self.current_tool, "rectangle")
            from PySide6.QtCore import QRectF
            rect = QRectF(pos, pos)
            self.preview_item = ShapeItem(st, rect, self.pen_color, QColor("transparent"), self.pen_width)
            self.addItem(self.preview_item)
        elif self.current_tool == ToolType.TEXT:
            # Create text at click
            item = ResizableTextItem("Type English text here...", None)
            item.setPos(pos)
            self.undo_stack.push(AddItemCommand(self, item, "Add Text"))
            item.setFocus()
        elif self.current_tool == ToolType.ERASER:
            # Delete items under cursor
            items = self.items(pos)
            for it in items:
                if it != self.preview_item and not isinstance(it, PenStrokeItem) is False or True:
                    if it.flags() & it.GraphicsItemFlag.ItemIsSelectable:
                        self.removeItem(it)
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        pos = event.scenePos()
        if self.is_drawing:
            if self.current_tool in (ToolType.PEN, ToolType.PENCIL, ToolType.MARKER, ToolType.HIGHLIGHTER, ToolType.LASER):
                if self.current_path:
                    self.current_path.lineTo(pos)
                    self.current_path_item.setPath(self.current_path)
            elif self.preview_item:
                from PySide6.QtCore import QRectF
                rect = QRectF(self.shape_start, pos).normalized()
                # ensure min size
                if rect.width() < 5:
                    rect.setWidth(5)
                if rect.height() < 5:
                    rect.setHeight(5)
                self.preview_item._rect = rect
                self.preview_item.rebuild_path()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if self.is_drawing:
            self.is_drawing = False
            if self.current_path_item:
                # push undo
                item = self.current_path_item
                self.current_path_item = None
                self.current_path = None
                # remove then add via command to make undoable
                self.removeItem(item)
                self.undo_stack.push(AddItemCommand(self, item, "Pen Stroke"))
            if self.preview_item:
                item = self.preview_item
                self.preview_item = None
                self.removeItem(item)
                self.undo_stack.push(AddItemCommand(self, item, f"Add {item.shape_type}"))
        else:
            super().mouseReleaseEvent(event)

    def to_dict_list(self):
        """Serialize all items to list of dicts"""
        data = []
        for item in self.items():
            if hasattr(item, "to_dict"):
                try:
                    data.append(item.to_dict())
                except Exception as e:
                    print(f"serialize error {e}")
        return data

    def from_dict_list(self, data_list):
        self.clear()
        for d in data_list:
            try:
                t = d.get("type")
                if t == "text":
                    item = ResizableTextItem.from_dict(d)
                elif t == "shape":
                    item = ShapeItem.from_dict(d)
                elif t == "stroke":
                    item = PenStrokeItem.from_dict(d)
                else:
                    continue
                self.addItem(item)
            except Exception as e:
                print(f"deserialize error {e}: {d}")

    def clear_scene(self):
        self.clear()
        self.undo_stack.clear()

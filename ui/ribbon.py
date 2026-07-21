"""
Ribbon Toolbar - context-aware actions per module
"""
from PySide6.QtWidgets import QWidget, QHBoxLayout, QPushButton, QFrame, QLabel, QComboBox, QColorDialog, QSlider
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QColor
from core.whiteboard.tools import ToolType

class WhiteboardRibbon(QWidget):
    tool_changed = Signal(ToolType)
    color_changed = Signal(QColor)
    width_changed = Signal(int)
    action_triggered = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Ribbon")
        self.setFixedHeight(64)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)
        layout.setSpacing(6)

        self.buttons = {}

        # Tool groups
        tools = [
            (ToolType.SELECT, "Select"),
            (ToolType.HAND, "Hand"),
            (ToolType.PEN, "Pen"),
            (ToolType.MARKER, "Marker"),
            (ToolType.HIGHLIGHTER, "Highlight"),
            (ToolType.TEXT, "Text"),
            (ToolType.ERASER, "Eraser"),
            (ToolType.RECTANGLE, "Rect"),
            (ToolType.CIRCLE, "Circle"),
            (ToolType.ARROW, "Arrow"),
            (ToolType.LINE, "Line"),
            (ToolType.SPEECH_BUBBLE, "Bubble"),
        ]
        for ttype, label in tools:
            btn = QPushButton(label)
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, tt=ttype: self._select_tool(tt))
            layout.addWidget(btn)
            self.buttons[ttype] = btn

        # Separator
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(sep)

        # Color picker
        self.color_btn = QPushButton("🎨 Color")
        self.color_btn.clicked.connect(self._pick_color)
        layout.addWidget(self.color_btn)
        self.current_color = QColor("#0f172a")

        # Width slider label
        layout.addWidget(QLabel("Size:"))
        # We'll use simple buttons for width
        for w in [2,4,6,10]:
            b = QPushButton(str(w))
            b.setFixedWidth(32)
            b.clicked.connect(lambda checked, ww=w: self.width_changed.emit(ww))
            layout.addWidget(b)

        layout.addStretch()

        # Actions
        for act, txt in [("undo","↩ Undo"), ("redo","↪ Redo"), ("grid","# Grid"), ("clear","🗑 Clear"), ("save","💾 Save .meb"), ("export_pdf","📄 PDF"), ("export_png","🖼 PNG")]:
            btn = QPushButton(txt)
            btn.setObjectName("SecondaryButton" if act not in ("save",) else "PrimaryButton")
            btn.clicked.connect(lambda checked, a=act: self.action_triggered.emit(a))
            layout.addWidget(btn)

        # default select pen
        self._select_tool(ToolType.PEN)

    def _select_tool(self, ttype):
        for tt, btn in self.buttons.items():
            btn.setChecked(tt == ttype)
        self.tool_changed.emit(ttype)

    def _pick_color(self):
        col = QColorDialog.getColor(self.current_color, self, "Choose Pen Color")
        if col.isValid():
            self.current_color = col
            self.color_changed.emit(col)
            self.color_btn.setStyleSheet(f"background: {col.name()}; color: white; border-radius: 6px;")

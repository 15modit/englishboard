"""
Whiteboard tool definitions
"""
from enum import Enum, auto

class ToolType(Enum):
    SELECT = auto()
    HAND = auto()
    PEN = auto()
    PENCIL = auto()
    MARKER = auto()
    HIGHLIGHTER = auto()
    ERASER = auto()
    LASER = auto()
    TEXT = auto()
    RECTANGLE = auto()
    CIRCLE = auto()
    TRIANGLE = auto()
    LINE = auto()
    ARROW = auto()
    POLYGON = auto()
    SPEECH_BUBBLE = auto()

TOOL_GROUPS = {
    "Drawing": [ToolType.PEN, ToolType.PENCIL, ToolType.MARKER, ToolType.HIGHLIGHTER],
    "Annotation": [ToolType.TEXT, ToolType.SPEECH_BUBBLE],
    "Shapes": [ToolType.RECTANGLE, ToolType.CIRCLE, ToolType.TRIANGLE, ToolType.LINE, ToolType.ARROW, ToolType.POLYGON],
    "Navigation": [ToolType.SELECT, ToolType.HAND, ToolType.ERASER, ToolType.LASER]
}

TOOL_ICONS = {
    ToolType.SELECT: "↖",
    ToolType.HAND: "✋",
    ToolType.PEN: "🖊",
    ToolType.PENCIL: "✏",
    ToolType.MARKER: "🖍",
    ToolType.HIGHLIGHTER: "🌟",
    ToolType.ERASER: "🧹",
    ToolType.LASER: "🔴",
    ToolType.TEXT: "T",
    ToolType.RECTANGLE: "▭",
    ToolType.CIRCLE: "○",
    ToolType.TRIANGLE: "△",
    ToolType.LINE: "╱",
    ToolType.ARROW: "→",
    ToolType.POLYGON: "⬠",
    ToolType.SPEECH_BUBBLE: "💬",
}

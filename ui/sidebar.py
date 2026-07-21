"""
Sidebar Navigation - OneNote style
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QScrollArea, QFrame
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QFont

NAV_ITEMS = [
    ("dashboard", "🏠  Dashboard"),
    ("whiteboard", "🎨  Whiteboard"),
    ("lesson_planner", "📅  Lesson Planner"),
    ("grammar", "📖  Grammar Centre"),
    ("vocabulary", "🔤  Vocabulary Centre"),
    ("reading", "📚  Reading Centre"),
    ("literature", "🎭  Literature Centre"),
    ("writing", "✍️  Writing Centre"),
    ("speaking", "🎙️  Speaking & Listening"),
    ("assessment", "📝  Assessment Centre"),
    ("resources", "📁  Resource Library"),
    ("tools", "🛠️  Classroom Tools"),
    ("settings", "⚙️  Settings"),
]

class Sidebar(QWidget):
    navigate = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setFixedWidth(240)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Brand header
        header = QFrame()
        header.setStyleSheet("background: #020617;")
        hl = QVBoxLayout(header)
        hl.setContentsMargins(16, 16, 16, 16)
        brand = QLabel("MODIT\nEnglishBoard")
        brand.setObjectName("BrandLabel")
        brand.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        brand.setStyleSheet("color: white; line-height: 1.1;")
        tagline = QLabel("Digital Classroom • v1.0")
        tagline.setObjectName("TaglineLabel")
        hl.addWidget(brand)
        hl.addWidget(tagline)
        layout.addWidget(header)

        # Scrollable nav
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        nav_widget = QWidget()
        nav_layout = QVBoxLayout(nav_widget)
        nav_layout.setContentsMargins(0, 12, 0, 12)
        nav_layout.setSpacing(2)

        self.buttons = {}
        for key, label in NAV_ITEMS:
            btn = QPushButton(label)
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, k=key: self._on_nav(k))
            nav_layout.addWidget(btn)
            self.buttons[key] = btn

        nav_layout.addStretch()
        # footer
        foot = QLabel("© 2026 MODIT Technologies\nOffline • Secure • Fast")
        foot.setStyleSheet("color: #475569; font-size: 8pt; padding: 12px;")
        nav_layout.addWidget(foot)

        scroll.setWidget(nav_widget)
        layout.addWidget(scroll)

        # select dashboard by default
        self.buttons["dashboard"].setChecked(True)

    def _on_nav(self, key):
        for k, btn in self.buttons.items():
            btn.setChecked(k == key)
        self.navigate.emit(key)

    def set_active(self, key):
        for k, btn in self.buttons.items():
            btn.setChecked(k == key)

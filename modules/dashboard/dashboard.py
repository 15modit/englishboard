"""
Dashboard Module
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame, QScrollArea, QGridLayout
from PySide6.QtGui import QFont
from PySide6.QtCore import Signal, Qt
from core.database.db_manager import DatabaseManager

class DashboardCard(QFrame):
    def __init__(self, title, value, subtitle, color="#2563eb"):
        super().__init__()
        self.setObjectName("DashboardCard")
        self.setFixedHeight(110)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16,12,16,12)
        t = QLabel(title)
        t.setStyleSheet("color: #64748b; font-size: 9pt; font-weight: 600; text-transform: uppercase;")
        v = QLabel(value)
        v.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        v.setStyleSheet(f"color: {color};")
        s = QLabel(subtitle)
        s.setStyleSheet("color: #94a3b8; font-size: 9pt;")
        layout.addWidget(t)
        layout.addWidget(v)
        layout.addWidget(s)
        layout.addStretch()

class DashboardModule(QWidget):
    navigate_requested = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        v = QVBoxLayout(content)
        v.setSpacing(16)
        v.setContentsMargins(16,16,16,16)

        # Header
        header = QLabel("Welcome back, Teacher! 👋")
        header.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        v.addWidget(header)
        sub = QLabel("Your digital English classroom is ready. Continue teaching or create something new.")
        sub.setStyleSheet("color: #64748b;")
        v.addWidget(sub)

        # Quick stats
        grid = QGridLayout()
        grid.setSpacing(12)

        self._load_stats(grid)
        v.addLayout(grid)

        # Quick actions
        v.addWidget(QLabel("<b>⚡ Quick Start</b>"))
        quick_row = QHBoxLayout()
        actions = [
            ("🎨 New Whiteboard", "whiteboard", "#2563eb"),
            ("📅 New Lesson Plan", "lesson_planner", "#059669"),
            ("📖 Open Grammar", "grammar", "#7c3aed"),
            ("📝 Create Assessment", "assessment", "#dc2626"),
            ("🔤 Vocabulary Search", "vocabulary", "#ea580c"),
        ]
        for label, target, color in actions:
            btn = QPushButton(label)
            btn.setObjectName("PrimaryButton")
            btn.setStyleSheet(f"background: {color}; color: white; padding: 12px; border-radius: 8px; font-weight: 600;")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, t=target: self.navigate_requested.emit(t))
            quick_row.addWidget(btn)
        quick_row.addStretch()
        v.addLayout(quick_row)

        # Recent lessons
        v.addWidget(QLabel("<b>📚 Recent Lessons</b>"))
        self.recent_frame = QFrame()
        self.recent_frame.setObjectName("Card")
        rf_layout = QVBoxLayout(self.recent_frame)
        self.recent_label = QLabel("No recent lessons yet. Create your first lesson plan!")
        self.recent_label.setStyleSheet("color: #64748b; padding: 12px;")
        rf_layout.addWidget(self.recent_label)
        v.addWidget(self.recent_frame)

        # MODIT branding footer
        brand = QLabel("MODIT Technologies • Building Tools for African Education • Offline-First • © 2026")
        brand.setStyleSheet("color: #94a3b8; font-size: 8pt; padding: 16px;")
        brand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        v.addWidget(brand)

        v.addStretch()
        scroll.setWidget(content)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0,0,0,0)
        main_layout.addWidget(scroll)

        self.refresh()

    def _load_stats(self, grid):
        try:
            session = self.db.get_session()
            from core.database.models import Lesson, GrammarTopic, VocabularyWord, Resource
            lessons = session.query(Lesson).count()
            grammar = session.query(GrammarTopic).count()
            vocab = session.query(VocabularyWord).count()
            resources = session.query(Resource).count()
            session.close()

            cards = [
                (0,0, DashboardCard("LESSON PLANS", str(lessons), "Saved & ready", "#2563eb")),
                (0,1, DashboardCard("GRAMMAR TOPICS", str(grammar), "Offline database", "#059669")),
                (0,2, DashboardCard("VOCABULARY", str(vocab), "Words with IPA", "#7c3aed")),
                (0,3, DashboardCard("RESOURCES", str(resources), "PDFs, media", "#ea580c")),
            ]
            for r,c,widget in cards:
                grid.addWidget(widget, r, c)
        except Exception as e:
            err = QLabel(f"Stats error: {e}")
            grid.addWidget(err,0,0)

    def refresh(self):
        try:
            session = self.db.get_session()
            from core.database.models import Lesson, WhiteboardFile
            recent_lessons = session.query(Lesson).order_by(Lesson.created_at.desc()).limit(5).all()
            session.close()
            if recent_lessons:
                # clear layout
                layout = self.recent_frame.layout()
                # remove old widgets except first?
                # simplify: recreate
                # Clear
                while layout.count():
                    child = layout.takeAt(0)
                    if child.widget():
                        child.widget().deleteLater()
                for les in recent_lessons:
                    lbl = QLabel(f"• {les.class_name or 'General'} | {les.topic} - {les.sub_topic or ''}  ({les.created_at.strftime('%Y-%m-%d') if les.created_at else ''})")
                    lbl.setStyleSheet("padding: 4px 8px;")
                    layout.addWidget(lbl)
            else:
                self.recent_label.setText("No lessons yet. Go to Lesson Planner to create one.")
        except Exception as e:
            self.recent_label.setText(f"Error loading: {e}")

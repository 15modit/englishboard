"""
Common dialogs
"""
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QTextEdit, QPushButton, QHBoxLayout
from PySide6.QtGui import QFont

class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("About MODIT EnglishBoard")
        self.setFixedSize(520, 420)
        layout = QVBoxLayout(self)

        title = QLabel("MODIT EnglishBoard")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        title.setStyleSheet("color: #2563eb;")
        layout.addWidget(title)

        tag = QLabel("The Digital English Classroom for High Schools")
        tag.setStyleSheet("color: #64748b; font-size: 11pt;")
        layout.addWidget(tag)

        info = QTextEdit()
        info.setReadOnly(True)
        info.setText(
            "Version: 1.0.0\n"
            "Developer: MODIT Technologies\n"
            "Build: 2026.07.21 Offline Release\n"
            "Python: 3.13+ | PySide6 (Qt6) | SQLite | SQLAlchemy\n\n"
            "MODIT EnglishBoard is a complete offline interactive English teaching platform designed for high school teachers in Uganda and East Africa.\n\n"
            "Features:\n"
            "• Interactive Whiteboard with .meb format\n"
            "• Lesson Planner (CBC/CPD compliant)\n"
            "• Grammar Centre (25+ topics)\n"
            "• Vocabulary Centre with IPA & collocations\n"
            "• Reading, Literature, Writing, Speaking & Listening\n"
            "• Assessment Centre - 6 question types\n"
            "• Resource Library\n"
            "• Classroom Tools - Timer, Picker, Clock\n\n"
            "All data stays offline on your device. No internet required.\n\n"
            "© 2026 MODIT Technologies. All rights reserved.\n"
            "Support: support@modit.ug • www.modit.ug"
        )
        layout.addWidget(info)

        btn = QPushButton("Close")
        btn.setObjectName("PrimaryButton")
        btn.clicked.connect(self.accept)
        layout.addWidget(btn)

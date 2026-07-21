"""
Writing Centre
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QTextEdit, QLabel, QComboBox, QSplitter
from PySide6.QtGui import QFont
from core.database.db_manager import DatabaseManager
from core.database.models import WritingTemplate

class WritingCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        splitter = QSplitter()

        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>✍️ Writing Templates</b>"))
        self.type_filter = QComboBox()
        self.type_filter.addItems(["All","Narrative writing","Descriptive writing","Argumentative essays","Formal letters","Informal letters","Reports","Speeches","Articles","Dialogues"])
        self.type_filter.currentTextChanged.connect(self.load_templates)
        lv.addWidget(self.type_filter)

        self.list = QListWidget()
        self.list.itemClicked.connect(self.on_select)
        lv.addWidget(self.list)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title = QLabel("Select template")
        self.title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.title.setStyleSheet("color:#059669;")
        rv.addWidget(self.title)

        self.details = QTextEdit()
        self.details.setReadOnly(True)
        rv.addWidget(self.details)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([260,720])

        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.load_templates()

    def load_templates(self):
        self.list.clear()
        try:
            session = self.db.get_session()
            q = session.query(WritingTemplate)
            t = self.type_filter.currentText()
            if t != "All":
                q = q.filter(WritingTemplate.type.ilike(f"%{t}%"))
            temps = q.all()
            for temp in temps:
                self.list.addItem(f"{temp.id}: {temp.type} - {temp.title}")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            wid = int(item.text().split(":")[0])
            session = self.db.get_session()
            w = session.query(WritingTemplate).filter(WritingTemplate.id==wid).first()
            if w:
                self.title.setText(f"{w.type}: {w.title}")
                html = f"""
                <h2>{w.title}</h2>
                <p><b>Type:</b> {w.type} | <b>Word limit:</b> {w.word_limit}</p>
                <h3>🏗 Structure</h3><p style='background:#ecfdf5; padding:8px; white-space:pre-wrap;'>{w.structure or ''}</p>
                <h3>💡 Example</h3><p style='background:#f8fafc; padding:8px; border-left:3px solid #059669; white-space:pre-wrap;'>{w.example or ''}</p>
                <h3>🧭 Guide</h3><p>{w.guide or ''}</p>
                <h3>📊 Marking Guide</h3><p>{w.marking_guide or ''}</p>
                """
                self.details.setHtml(html)
            session.close()
        except Exception as e:
            print(e)

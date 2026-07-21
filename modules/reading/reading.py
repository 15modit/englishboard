"""
Reading Centre
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QTextEdit, QLineEdit, QLabel, QSplitter, QPushButton, QMessageBox, QInputDialog
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from core.database.db_manager import DatabaseManager
from core.database.models import ReadingPassage
import json

class ReadingCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        splitter = QSplitter(Qt.Orientation.Horizontal)
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>📚 Reading Passages</b>"))
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search passages...")
        self.search.textChanged.connect(self.load_passages)
        lv.addWidget(self.search)
        self.list = QListWidget()
        self.list.itemClicked.connect(self.on_select)
        lv.addWidget(self.list)
        self.new_btn = QPushButton("➕ New Passage")
        self.new_btn.setObjectName("PrimaryButton")
        self.new_btn.clicked.connect(self.new_passage)
        lv.addWidget(self.new_btn)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title = QLabel("Select passage")
        self.title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.title.setStyleSheet("color:#2563eb;")
        rv.addWidget(self.title)

        self.content = QTextEdit()
        self.content.setReadOnly(False)
        self.content.setPlaceholderText("Passage content editable...")
        rv.addWidget(self.content)

        self.vocab_label = QLabel("<b>Vocabulary notes</b>")
        rv.addWidget(self.vocab_label)
        self.vocab_edit = QTextEdit()
        self.vocab_edit.setFixedHeight(80)
        rv.addWidget(self.vocab_edit)

        self.q_label = QLabel("<b>Comprehension Questions (JSON)</b>")
        rv.addWidget(self.q_label)
        self.q_edit = QTextEdit()
        self.q_edit.setFixedHeight(120)
        rv.addWidget(self.q_edit)

        btn_row = QHBoxLayout()
        self.save_btn = QPushButton("💾 Save")
        self.save_btn.setObjectName("PrimaryButton")
        self.save_btn.clicked.connect(self.save_current)
        btn_row.addWidget(self.save_btn)
        btn_row.addStretch()
        rv.addLayout(btn_row)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([250, 730])
        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.current_id = None
        self.load_passages()

    def load_passages(self):
        self.list.clear()
        try:
            session = self.db.get_session()
            q = session.query(ReadingPassage)
            txt = self.search.text().lower()
            if txt:
                q = q.filter(ReadingPassage.title.ilike(f"%{txt}%"))
            passages = q.order_by(ReadingPassage.created_at.desc()).all()
            for p in passages:
                self.list.addItem(f"{p.id}: {p.title} ({p.word_count or 0} words)")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            pid = int(item.text().split(":")[0])
            session = self.db.get_session()
            p = session.query(ReadingPassage).filter(ReadingPassage.id==pid).first()
            if p:
                self.current_id = p.id
                self.title.setText(p.title)
                self.content.setText(p.content)
                self.vocab_edit.setText(p.vocabulary_notes or "")
                self.q_edit.setText(p.questions or "")
            session.close()
        except Exception as e:
            print(e)

    def new_passage(self):
        title, ok = QInputDialog.getText(self, "New Passage", "Enter title:")
        if ok and title:
            self.current_id = None
            self.title.setText(title)
            self.content.clear()
            self.vocab_edit.clear()
            self.q_edit.clear()

    def save_current(self):
        title = self.title.text()
        content = self.content.toPlainText()
        if not title or not content:
            QMessageBox.warning(self, "Validation", "Title and content required")
            return
        try:
            session = self.db.get_session()
            if self.current_id:
                p = session.query(ReadingPassage).filter(ReadingPassage.id==self.current_id).first()
                if p:
                    p.title = title
                    p.content = content
                    p.vocabulary_notes = self.vocab_edit.toPlainText()
                    p.questions = self.q_edit.toPlainText()
                    p.word_count = len(content.split())
            else:
                p = ReadingPassage(title=title, content=content, vocabulary_notes=self.vocab_edit.toPlainText(), questions=self.q_edit.toPlainText(), word_count=len(content.split()))
                session.add(p)
            session.commit()
            if p:
                self.current_id = p.id
            session.close()
            QMessageBox.information(self, "Saved", "Passage saved")
            self.load_passages()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

"""
Grammar Centre Module
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QTextEdit, QLabel, QLineEdit, QSplitter, QPushButton
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from core.database.db_manager import DatabaseManager
from core.database.models import GrammarTopic

class GrammarCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()

        splitter = QSplitter(Qt.Orientation.Horizontal)
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>📖 Grammar Topics (25+)</b>"))
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search grammar e.g., tenses, nouns...")
        self.search.textChanged.connect(self.load_topics)
        lv.addWidget(self.search)

        self.topic_list = QListWidget()
        self.topic_list.itemClicked.connect(self.on_select)
        lv.addWidget(self.topic_list)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title_label = QLabel("Select a grammar topic")
        self.title_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.title_label.setStyleSheet("color: #2563eb;")
        rv.addWidget(self.title_label)

        # content
        self.content = QTextEdit()
        self.content.setReadOnly(True)
        rv.addWidget(self.content)

        # buttons to send to whiteboard
        btn_row = QHBoxLayout()
        self.to_board_btn = QPushButton("🎨 Send to Whiteboard")
        self.to_board_btn.setObjectName("PrimaryButton")
        btn_row.addWidget(self.to_board_btn)
        btn_row.addStretch()
        rv.addLayout(btn_row)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([280, 700])

        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.load_topics()

    def load_topics(self):
        self.topic_list.clear()
        try:
            session = self.db.get_session()
            query = session.query(GrammarTopic)
            txt = self.search.text().lower()
            if txt:
                query = query.filter((GrammarTopic.title.ilike(f"%{txt}%")) | (GrammarTopic.category.ilike(f"%{txt}%")) | (GrammarTopic.explanation.ilike(f"%{txt}%")))
            topics = query.order_by(GrammarTopic.category, GrammarTopic.title).all()
            for t in topics:
                self.topic_list.addItem(f"{t.id}: {t.category} - {t.title}")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            tid = int(item.text().split(":")[0])
            session = self.db.get_session()
            topic = session.query(GrammarTopic).filter(GrammarTopic.id==tid).first()
            if topic:
                self.title_label.setText(f"{topic.title} [{topic.category}]")
                html = f"""
                <h2>{topic.title}</h2>
                <p><b>Category:</b> {topic.category} | <b>Level:</b> {topic.level}</p>
                <h3>📘 Explanation</h3>
                <p>{topic.explanation.replace(chr(10), '<br>')}</p>
                <h3>💡 Examples</h3>
                <p style='background:#f1f5f9; padding:8px; border-radius:6px;'>{topic.examples.replace(chr(10), '<br>') if topic.examples else ''}</p>
                <h3>🎯 Classroom Activities</h3>
                <p>{topic.activities.replace(chr(10), '<br>') if topic.activities else ''}</p>
                <h3>📝 Exercises</h3>
                <p>{topic.exercises or 'See whiteboard activities'}</p>
                <h3>🧑‍🏫 Teacher Notes</h3>
                <p><i>{topic.teacher_notes or ''}</i></p>
                <h3>⚠️ Common Mistakes</h3>
                <p style='color:#dc2626;'><b>{topic.common_mistakes or ''}</b></p>
                """
                self.content.setHtml(html)
            session.close()
        except Exception as e:
            print(e)

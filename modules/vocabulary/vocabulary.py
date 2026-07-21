"""
Vocabulary Centre - offline dictionary
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QTextEdit, QLineEdit, QLabel, QSplitter, QPushButton, QMessageBox
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from core.database.db_manager import DatabaseManager
from core.database.models import VocabularyWord

class VocabularyCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        splitter = QSplitter(Qt.Orientation.Horizontal)

        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>🔤 Vocabulary - Offline Dictionary</b>"))
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search word e.g., eloquent, diligent...")
        self.search.textChanged.connect(self.load_words)
        lv.addWidget(self.search)

        self.word_list = QListWidget()
        self.word_list.itemClicked.connect(self.on_select)
        lv.addWidget(self.word_list)

        # add favourite
        self.fav_btn = QPushButton("⭐ Favourite / Unfavourite")
        self.fav_btn.clicked.connect(self.toggle_fav)
        lv.addWidget(self.fav_btn)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title = QLabel("Select a word")
        self.title.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        self.title.setStyleSheet("color: #2563eb;")
        rv.addWidget(self.title)

        self.details = QTextEdit()
        self.details.setReadOnly(True)
        rv.addWidget(self.details)

        # exercises
        btn_row = QHBoxLayout()
        send_btn = QPushButton("🎨 Teach on Whiteboard")
        send_btn.setObjectName("PrimaryButton")
        btn_row.addWidget(send_btn)
        btn_row.addStretch()
        rv.addLayout(btn_row)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([260, 720])

        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.current_word = None
        self.load_words()

    def load_words(self):
        self.word_list.clear()
        try:
            session = self.db.get_session()
            query = session.query(VocabularyWord)
            txt = self.search.text().lower()
            if txt:
                query = query.filter(VocabularyWord.word.ilike(f"%{txt}%"))
            words = query.order_by(VocabularyWord.word).limit(200).all()
            for w in words:
                star = "⭐ " if w.is_favourite else ""
                self.word_list.addItem(f"{w.id}: {star}{w.word} ({w.part_of_speech})")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            wid = int(item.text().split(":")[0])
            session = self.db.get_session()
            w = session.query(VocabularyWord).filter(VocabularyWord.id==wid).first()
            if w:
                self.current_word = w.id
                self.title.setText(f"{w.word} {w.ipa or ''}")
                html = f"""
                <h2>{w.word} <span style='color:#64748b; font-size:12pt;'>{w.ipa or ''} {w.pronunciation or ''}</span></h2>
                <p><b>Part of Speech:</b> {w.part_of_speech} | <b>Level:</b> {w.level} {'⭐ Favourite' if w.is_favourite else ''}</p>
                <h3>📖 Definition</h3>
                <p style='font-size:13pt;'>{w.definition}</p>
                <h3>🗣 Example Sentences</h3>
                <p style='background:#f8fafc; padding:8px; border-left:3px solid #2563eb;'>{w.example_sentences.replace(';','<br>• ') if w.example_sentences else ''}</p>
                <h3>🔗 Synonyms</h3><p>{w.synonyms or ''}</p>
                <h3>↔️ Antonyms</h3><p>{w.antonyms or ''}</p>
                <h3>👨‍👩‍👧 Word Family</h3><p>{w.word_family or ''}</p>
                <h3>🧩 Collocations</h3><p><i>{w.collocations or ''}</i></p>
                <hr>
                <p><b>Teaching tip:</b> Use in sentence, ask students to create own examples, drill pronunciation {w.ipa or ''}.</p>
                """
                self.details.setHtml(html)
            session.close()
        except Exception as e:
            print(f"vocab select error {e}")

    def toggle_fav(self):
        if not self.current_word:
            return
        try:
            session = self.db.get_session()
            w = session.query(VocabularyWord).filter(VocabularyWord.id==self.current_word).first()
            if w:
                w.is_favourite = not w.is_favourite
                session.commit()
                QMessageBox.information(self, "Favourite", f"{w.word} {'added to' if w.is_favourite else 'removed from'} favourites")
            session.close()
            self.load_words()
        except Exception as e:
            print(e)

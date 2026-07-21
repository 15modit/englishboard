"""
Literature Centre
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QTextEdit, QLineEdit, QLabel, QSplitter, QComboBox
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from core.database.db_manager import DatabaseManager
from core.database.models import LiteratureWork

class LiteratureCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        splitter = QSplitter(Qt.Orientation.Horizontal)

        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>🎭 Literature - Poetry, Novel, Play</b>"))
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search title, author...")
        self.search.textChanged.connect(self.load_works)
        lv.addWidget(self.search)
        self.filter_genre = QComboBox()
        self.filter_genre.addItems(["All","Novel","Poetry","Play","Short Story"])
        self.filter_genre.currentTextChanged.connect(self.load_works)
        lv.addWidget(self.filter_genre)

        self.list = QListWidget()
        self.list.itemClicked.connect(self.on_select)
        lv.addWidget(self.list)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title = QLabel("Select literature work")
        self.title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.title.setStyleSheet("color:#7c3aed;")
        rv.addWidget(self.title)

        self.details = QTextEdit()
        self.details.setReadOnly(True)
        rv.addWidget(self.details)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([260, 720])
        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.load_works()

    def load_works(self):
        self.list.clear()
        try:
            session = self.db.get_session()
            q = session.query(LiteratureWork)
            txt = self.search.text().lower()
            if txt:
                q = q.filter((LiteratureWork.title.ilike(f"%{txt}%")) | (LiteratureWork.author.ilike(f"%{txt}%")))
            genre = self.filter_genre.currentText()
            if genre != "All":
                q = q.filter(LiteratureWork.genre==genre)
            works = q.all()
            for w in works:
                self.list.addItem(f"{w.id}: {w.title} by {w.author} [{w.genre}]")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            wid = int(item.text().split(":")[0])
            session = self.db.get_session()
            w = session.query(LiteratureWork).filter(LiteratureWork.id==wid).first()
            if w:
                self.title.setText(f"{w.title} - {w.author}")
                html = f"""
                <h2>{w.title}</h2>
                <p><b>Author:</b> {w.author} | <b>Genre:</b> {w.genre} | <b>Period:</b> {w.period}</p>
                <h3>📖 Summary</h3><p>{w.summary or ''}</p>
                <h3>📈 Plot</h3><p>{w.plot or ''}</p>
                <h3>👥 Characters</h3><p style='background:#f5f3ff; padding:8px;'>{w.characters or ''}</p>
                <h3>🎯 Themes</h3><p>{w.themes or ''}</p>
                <h3>✨ Literary Devices</h3><p>{w.literary_devices or ''}</p>
                <h3>🔍 Symbolism</h3><p>{w.symbolism or ''}</p>
                <h3>🏞 Setting Analysis</h3><p>{w.setting_analysis or ''}</p>
                <h3>🧑‍🏫 Teacher Notes</h3><p><i>{w.teacher_notes or ''}</i></p>
                """
                self.details.setHtml(html)
            session.close()
        except Exception as e:
            print(e)

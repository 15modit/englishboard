"""
Resource Library Module
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QLabel, QPushButton, QLineEdit, QComboBox, QFileDialog, QMessageBox, QSplitter, QTextEdit
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from core.database.db_manager import DatabaseManager
from core.database.models import Resource
from pathlib import Path
import shutil, os

class ResourceLibraryModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        self.resources_dir = Path(__file__).parent.parent.parent / "data" / "resources"
        self.resources_dir.mkdir(parents=True, exist_ok=True)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>📁 Resource Library - Offline Files</b>"))
        filter_row = QHBoxLayout()
        self.type_filter = QComboBox()
        self.type_filter.addItems(["All","PDF","Word","Image","Audio","Video","Worksheet","Past Paper","Notes","Other"])
        self.type_filter.currentTextChanged.connect(self.load_resources)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search resources...")
        self.search.textChanged.connect(self.load_resources)
        filter_row.addWidget(self.type_filter)
        filter_row.addWidget(self.search)
        lv.addLayout(filter_row)

        self.list = QListWidget()
        self.list.itemClicked.connect(self.on_select)
        lv.addWidget(self.list)

        btn_row = QHBoxLayout()
        self.add_btn = QPushButton("➕ Add File")
        self.add_btn.setObjectName("PrimaryButton")
        self.add_btn.clicked.connect(self.add_file)
        self.open_btn = QPushButton("📂 Open")
        self.delete_btn = QPushButton("🗑 Delete")
        btn_row.addWidget(self.add_btn)
        btn_row.addWidget(self.open_btn)
        btn_row.addWidget(self.delete_btn)
        lv.addLayout(btn_row)

        self.open_btn.clicked.connect(self.open_resource)
        self.delete_btn.clicked.connect(self.delete_resource)

        right = QWidget()
        rv = QVBoxLayout(right)
        self.title_label = QLabel("Select a resource")
        self.title_label.setStyleSheet("font-size: 14pt; font-weight: bold; color: #2563eb;")
        rv.addWidget(self.title_label)
        self.details = QTextEdit()
        self.details.setReadOnly(True)
        rv.addWidget(self.details)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([350, 650])

        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.current_id = None
        self.load_resources()

    def load_resources(self):
        self.list.clear()
        try:
            session = self.db.get_session()
            q = session.query(Resource)
            t = self.type_filter.currentText()
            if t != "All":
                q = q.filter(Resource.category==t)
            txt = self.search.text().lower()
            if txt:
                q = q.filter(Resource.title.ilike(f"%{txt}%"))
            resources = q.order_by(Resource.created_at.desc()).all()
            for r in resources:
                self.list.addItem(f"{r.id}: [{r.category}] {r.title}")
            session.close()
        except Exception as e:
            print(e)

    def on_select(self, item):
        try:
            rid = int(item.text().split(":")[0])
            session = self.db.get_session()
            r = session.query(Resource).filter(Resource.id==rid).first()
            if r:
                self.current_id = r.id
                self.title_label.setText(r.title)
                html = f"<h2>{r.title}</h2><p><b>Category:</b> {r.category}<br><b>Path:</b> {r.file_path}<br><b>Size:</b> {r.file_size or 0} bytes</p><p>{r.description or ''}</p><p><b>Tags:</b> {r.tags or ''}</p>"
                self.details.setHtml(html)
            session.close()
        except Exception as e:
            print(e)

    def add_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select Resource", "", "All Files (*.*);;PDF (*.pdf);;Word (*.docx *.doc);;Images (*.png *.jpg *.jpeg)")
        if not path:
            return
        try:
            src = Path(path)
            dest = self.resources_dir / src.name
            shutil.copy2(src, dest)
            # guess category
            ext = src.suffix.lower()
            cat = "Other"
            if ext == ".pdf":
                cat = "PDF"
            elif ext in (".docx",".doc"):
                cat = "Word"
            elif ext in (".png",".jpg",".jpeg"):
                cat = "Image"
            elif ext in (".mp3",".wav",".m4a"):
                cat = "Audio"
            elif ext in (".mp4",".avi",".mov"):
                cat = "Video"

            session = self.db.get_session()
            res = Resource(title=src.name, category=cat, file_path=str(dest), file_size=dest.stat().st_size, description=f"Imported {src.name}", tags=cat)
            session.add(res)
            session.commit()
            session.close()
            self.load_resources()
            QMessageBox.information(self, "Added", f"Resource added: {src.name}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def open_resource(self):
        if not self.current_id:
            return
        try:
            session = self.db.get_session()
            r = session.query(Resource).filter(Resource.id==self.current_id).first()
            if r and r.file_path and Path(r.file_path).exists():
                QDesktopServices.openUrl(QUrl.fromLocalFile(r.file_path))
            else:
                QMessageBox.warning(self, "Not found", "File not found")
            session.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def delete_resource(self):
        if not self.current_id:
            return
        if QMessageBox.question(self, "Delete", "Delete resource? File will remain on disk.") != QMessageBox.StandardButton.Yes:
            return
        try:
            session = self.db.get_session()
            r = session.query(Resource).filter(Resource.id==self.current_id).first()
            if r:
                session.delete(r)
                session.commit()
            session.close()
            self.current_id = None
            self.load_resources()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

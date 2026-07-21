"""
MODIT EnglishBoard - Main Window
Premium interface similar to OneNote + Whiteboard + PowerPoint
"""
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget, QLabel, QVBoxLayout, QPushButton, QStatusBar, QMessageBox
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon

from .sidebar import Sidebar
from .ribbon import WhiteboardRibbon
from core.whiteboard.scene import WhiteboardScene
from core.whiteboard.view import WhiteboardView
from core.whiteboard.tools import ToolType
from core.themes.theme_manager import ThemeManager, Theme
from core.settings.settings_manager import SettingsManager
from core.database.db_manager import DatabaseManager

# Module imports
from modules.dashboard.dashboard import DashboardModule
from modules.lesson_planner.planner import LessonPlannerModule
from modules.grammar.grammar import GrammarCentreModule
from modules.vocabulary.vocabulary import VocabularyCentreModule
from modules.reading.reading import ReadingCentreModule
from modules.literature.literature import LiteratureCentreModule
from modules.writing.writing import WritingCentreModule
from modules.speaking_listening.speaking import SpeakingListeningModule
from modules.assessment.assessment import AssessmentCentreModule
from modules.resources.resources import ResourceLibraryModule
from ui.widgets.classroom_tools import ClassroomToolsWidget
from ui.widgets.dialogs import AboutDialog

import os
from pathlib import Path

class WhiteboardContainer(QWidget):
    """Whiteboard with ribbon + pages"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.scene = WhiteboardScene()
        self.view = WhiteboardView(self.scene)

        self.ribbon = WhiteboardRibbon()

        # Page system
        self.pages = [self.scene]  # list of scenes
        self.current_page_idx = 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(0)
        layout.addWidget(self.ribbon)
        layout.addWidget(self.view)

        # Connect ribbon
        self.ribbon.tool_changed.connect(self.on_tool_changed)
        self.ribbon.color_changed.connect(lambda c: self.scene.set_pen_color(c))
        self.ribbon.width_changed.connect(lambda w: self.scene.set_pen_width(w))
        self.ribbon.action_triggered.connect(self.on_action)

        # bottom status: pages
        self.page_bar = QWidget()
        self.page_bar.setFixedHeight(40)
        self.page_bar.setStyleSheet("background: white; border-top: 1px solid #e2e8f0;")
        hb = QHBoxLayout(self.page_bar)
        hb.setContentsMargins(12,4,12,4)
        self.page_label = QLabel("Page 1 / 1")
        hb.addWidget(self.page_label)
        self.add_page_btn = QPushButton("➕ Add Page")
        self.prev_page_btn = QPushButton("◀ Prev")
        self.next_page_btn = QPushButton("Next ▶")
        hb.addWidget(self.prev_page_btn)
        hb.addWidget(self.next_page_btn)
        hb.addWidget(self.add_page_btn)
        hb.addStretch()
        layout.addWidget(self.page_bar)

        self.add_page_btn.clicked.connect(self.add_page)
        self.prev_page_btn.clicked.connect(self.prev_page)
        self.next_page_btn.clicked.connect(self.next_page)

    def on_tool_changed(self, tool: ToolType):
        self.scene.set_tool(tool)
        # switch view mode
        if tool == ToolType.HAND:
            self.view.set_hand_mode(True)
        else:
            self.view.set_hand_mode(False)
            if tool == ToolType.SELECT:
                self.view.setDragMode(self.view.DragMode.RubberBandDrag)
            else:
                self.view.setDragMode(self.view.DragMode.NoDrag)

    def on_action(self, action: str):
        if action == "undo":
            self.scene.undo_stack.undo()
        elif action == "redo":
            self.scene.undo_stack.redo()
        elif action == "clear":
            if QMessageBox.question(self, "Clear", "Clear current page?") == QMessageBox.StandardButton.Yes:
                self.scene.clear_scene()
        elif action == "grid":
            # toggle grid
            self.view.grid_enabled = not self.view.grid_enabled
            self.view.viewport().update()
        elif action == "save":
            self.save_meb()
        elif action == "export_pdf":
            self.export_pdf()
        elif action == "export_png":
            self.export_png()

    def add_page(self):
        from core.whiteboard.scene import WhiteboardScene
        new_scene = WhiteboardScene()
        self.pages.append(new_scene)
        self.current_page_idx = len(self.pages)-1
        self.view.setScene(new_scene)
        self.scene = new_scene
        self.update_page_label()

    def prev_page(self):
        if self.current_page_idx > 0:
            self.current_page_idx -= 1
            self.scene = self.pages[self.current_page_idx]
            self.view.setScene(self.scene)
            self.update_page_label()

    def next_page(self):
        if self.current_page_idx < len(self.pages)-1:
            self.current_page_idx += 1
            self.scene = self.pages[self.current_page_idx]
            self.view.setScene(self.scene)
            self.update_page_label()

    def update_page_label(self):
        self.page_label.setText(f"Page {self.current_page_idx+1} / {len(self.pages)}")

    def save_meb(self):
        from PySide6.QtWidgets import QFileDialog
        from core.export.meb_format import MEBFormat
        path, _ = QFileDialog.getSaveFileName(self, "Save Whiteboard", "lesson.meb", "MODIT EnglishBoard (*.meb)")
        if not path:
            return
        # collect all pages
        pages_data = []
        for sc in self.pages:
            pages_data.append(sc.to_dict_list())
        metadata = {"title": Path(path).stem, "pages": len(pages_data)}
        try:
            MEBFormat.save(path, pages_data, metadata)
            QMessageBox.information(self, "Saved", f"Saved to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def export_png(self):
        from PySide6.QtWidgets import QFileDialog
        from PySide6.QtGui import QImage, QPainter
        from PySide6.QtCore import QRect
        path, _ = QFileDialog.getSaveFileName(self, "Export PNG", "whiteboard.png", "PNG (*.png)")
        if not path:
            return
        try:
            # Render scene to image
            rect = self.scene.itemsBoundingRect()
            if rect.isNull():
                rect = self.scene.sceneRect()
            # add margin
            rect = rect.adjusted(-20,-20,20,20)
            img = QImage(int(rect.width()), int(rect.height()), QImage.Format.Format_ARGB32)
            img.fill(Qt.GlobalColor.white)
            painter = QPainter(img)
            self.scene.render(painter, QRect(0,0,int(rect.width()), int(rect.height())), rect)
            painter.end()
            img.save(path)
            QMessageBox.information(self, "Exported", f"PNG saved to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def export_pdf(self):
        from PySide6.QtWidgets import QFileDialog
        from core.export.pdf_exporter import PDFExporter
        # first export png temp then to pdf
        import tempfile, os
        tmp = tempfile.mktemp(suffix=".png")
        self.export_png_to_path(tmp)
        path, _ = QFileDialog.getSaveFileName(self, "Export PDF", "whiteboard.pdf", "PDF (*.pdf)")
        if not path:
            return
        try:
            PDFExporter.export_whiteboard_image(tmp, path)
            QMessageBox.information(self, "Exported", f"PDF saved to {path}")
            os.remove(tmp)
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def export_png_to_path(self, path):
        from PySide6.QtGui import QImage, QPainter
        from PySide6.QtCore import QRect
        rect = self.scene.itemsBoundingRect()
        if rect.isNull():
            rect = self.scene.sceneRect()
        rect = rect.adjusted(-20,-20,20,20)
        img = QImage(int(rect.width()), int(rect.height()), QImage.Format.Format_ARGB32)
        img.fill(Qt.GlobalColor.white)
        painter = QPainter(img)
        self.scene.render(painter, QRect(0,0,int(rect.width()), int(rect.height())), rect)
        painter.end()
        img.save(path)


class SettingsModule(QWidget):
    def __init__(self, theme_manager: ThemeManager, parent=None):
        super().__init__(parent)
        self.theme_manager = theme_manager
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24,24,24,24)
        layout.setSpacing(16)

        title = QLabel("⚙️ Settings - MODIT EnglishBoard")
        from PySide6.QtGui import QFont
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #2563eb;")
        layout.addWidget(title)

        # Appearance
        appearance = QWidget()
        appearance.setObjectName("Card")
        av = QVBoxLayout(appearance)
        av.addWidget(QLabel("<b>🎨 Appearance</b>"))
        theme_row = QHBoxLayout()
        theme_row.addWidget(QLabel("Theme:"))
        self.light_btn = QPushButton("☀ Light Mode")
        self.light_btn.setCheckable(True)
        self.dark_btn = QPushButton("🌙 Dark Mode")
        self.dark_btn.setCheckable(True)
        theme_row.addWidget(self.light_btn)
        theme_row.addWidget(self.dark_btn)
        theme_row.addStretch()
        av.addLayout(theme_row)
        layout.addWidget(appearance)

        self.light_btn.clicked.connect(lambda: self.set_theme(Theme.LIGHT))
        self.dark_btn.clicked.connect(lambda: self.set_theme(Theme.DARK))

        # About
        about = QWidget()
        about.setObjectName("Card")
        av2 = QVBoxLayout(about)
        av2.addWidget(QLabel("<b>ℹ️ About</b>"))
        av2.addWidget(QLabel("MODIT EnglishBoard v1.0.0\nMODIT Technologies\nThe Digital English Classroom\nOffline • Secure • Made for Ugandan High Schools"))
        self.about_btn = QPushButton("Open About Dialog")
        self.about_btn.setObjectName("PrimaryButton")
        self.about_btn.clicked.connect(self.open_about)
        av2.addWidget(self.about_btn)
        layout.addWidget(about)

        layout.addStretch()

        # set current
        if self.theme_manager.current == Theme.DARK:
            self.dark_btn.setChecked(True)
        else:
            self.light_btn.setChecked(True)

    def set_theme(self, theme):
        self.theme_manager.apply(self.window().app, theme)
        # update buttons
        self.light_btn.setChecked(theme==Theme.LIGHT)
        self.dark_btn.setChecked(theme==Theme.DARK)
        # save
        SettingsManager().set_theme(theme.value)

    def open_about(self):
        dlg = AboutDialog(self)
        dlg.exec()


class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setWindowTitle("MODIT EnglishBoard - The Digital English Classroom for High Schools | MODIT Technologies")
        self.setMinimumSize(1280, 760)
        self.resize(1440, 900)

        self.db_manager = DatabaseManager()
        self.theme_manager = ThemeManager()
        self.settings_manager = SettingsManager()

        # Apply saved theme
        saved_theme = self.settings_manager.get_theme()
        theme = Theme.DARK if saved_theme == "dark" else Theme.LIGHT
        self.theme_manager.apply(app, theme)

        # Main layout
        central = QWidget()
        self.setCentralWidget(central)
        hbox = QHBoxLayout(central)
        hbox.setContentsMargins(0,0,0,0)
        hbox.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.navigate.connect(self.on_navigate)
        hbox.addWidget(self.sidebar)

        # Stacked content
        self.stack = QStackedWidget()
        hbox.addWidget(self.stack)

        # Modules
        self.modules = {}

        self.dashboard = DashboardModule()
        self.dashboard.navigate_requested.connect(self.on_navigate)
        self.stack.addWidget(self.dashboard)
        self.modules["dashboard"] = self.dashboard

        self.whiteboard = WhiteboardContainer()
        self.stack.addWidget(self.whiteboard)
        self.modules["whiteboard"] = self.whiteboard

        self.lesson_planner = LessonPlannerModule()
        self.stack.addWidget(self.lesson_planner)
        self.modules["lesson_planner"] = self.lesson_planner

        self.grammar = GrammarCentreModule()
        self.stack.addWidget(self.grammar)
        self.modules["grammar"] = self.grammar

        self.vocabulary = VocabularyCentreModule()
        self.stack.addWidget(self.vocabulary)
        self.modules["vocabulary"] = self.vocabulary

        self.reading = ReadingCentreModule()
        self.stack.addWidget(self.reading)
        self.modules["reading"] = self.reading

        self.literature = LiteratureCentreModule()
        self.stack.addWidget(self.literature)
        self.modules["literature"] = self.literature

        self.writing = WritingCentreModule()
        self.stack.addWidget(self.writing)
        self.modules["writing"] = self.writing

        self.speaking = SpeakingListeningModule()
        self.stack.addWidget(self.speaking)
        self.modules["speaking"] = self.speaking

        self.assessment = AssessmentCentreModule()
        self.stack.addWidget(self.assessment)
        self.modules["assessment"] = self.assessment

        self.resources = ResourceLibraryModule()
        self.stack.addWidget(self.resources)
        self.modules["resources"] = self.resources

        self.classroom_tools = ClassroomToolsWidget()
        self.stack.addWidget(self.classroom_tools)
        self.modules["tools"] = self.classroom_tools

        self.settings_module = SettingsModule(self.theme_manager)
        self.stack.addWidget(self.settings_module)
        self.modules["settings"] = self.settings_module

        # Status bar
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage("MODIT EnglishBoard • Offline Ready • v1.0.0 • MODIT Technologies")

        # default page
        self.on_navigate("dashboard")

    def on_navigate(self, key):
        # map keys
        idx_map = {
            "dashboard": 0,
            "whiteboard": 1,
            "lesson_planner": 2,
            "grammar": 3,
            "vocabulary": 4,
            "reading": 5,
            "literature": 6,
            "writing": 7,
            "speaking": 8,
            "assessment": 9,
            "resources": 10,
            "tools": 11,
            "settings": 12,
        }
        idx = idx_map.get(key, 0)
        self.stack.setCurrentIndex(idx)
        self.sidebar.set_active(key if key in idx_map else "dashboard")
        self.status.showMessage(f"MODIT EnglishBoard • {key.replace('_',' ').title()} • Offline")
        # refresh dashboard if needed
        if key == "dashboard":
            self.dashboard.refresh()

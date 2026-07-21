"""
Lesson Planner Module - CBC compliant
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QTextEdit, QPushButton, QListWidget, QSplitter, QComboBox, QSpinBox, QMessageBox, QFileDialog
from PySide6.QtCore import Qt
from core.database.db_manager import DatabaseManager
from core.database.models import Lesson
from core.export.pdf_exporter import PDFExporter
from core.export.docx_exporter import DOCXExporter
from datetime import datetime

class LessonPlannerModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        self.current_lesson_id = None

        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left - list
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>📅 Lesson Plans</b>"))
        search = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search topic, class...")
        self.search_input.textChanged.connect(self.load_lessons)
        search.addWidget(self.search_input)
        lv.addLayout(search)

        self.lesson_list = QListWidget()
        self.lesson_list.itemClicked.connect(self.on_select_lesson)
        lv.addWidget(self.lesson_list)

        btn_row = QHBoxLayout()
        self.new_btn = QPushButton("➕ New")
        self.new_btn.setObjectName("PrimaryButton")
        self.new_btn.clicked.connect(self.new_lesson)
        self.delete_btn = QPushButton("🗑 Delete")
        self.duplicate_btn = QPushButton("📋 Duplicate")
        btn_row.addWidget(self.new_btn)
        btn_row.addWidget(self.duplicate_btn)
        btn_row.addWidget(self.delete_btn)
        lv.addLayout(btn_row)
        self.delete_btn.clicked.connect(self.delete_lesson)
        self.duplicate_btn.clicked.connect(self.duplicate_lesson)

        # Right - form
        right = QWidget()
        rv = QVBoxLayout(right)

        # top fields
        top_grid = QHBoxLayout()
        self.class_input = QLineEdit()
        self.class_input.setPlaceholderText("Class e.g., S2, S3")
        self.topic_input = QLineEdit()
        self.topic_input.setPlaceholderText("Topic e.g., Grammar")
        self.subtopic_input = QLineEdit()
        self.subtopic_input.setPlaceholderText("Sub-topic e.g., Tenses")
        self.duration_spin = QSpinBox()
        self.duration_spin.setRange(20, 180)
        self.duration_spin.setValue(40)
        self.duration_spin.setSuffix(" min")
        top_grid.addWidget(QLabel("Class:"))
        top_grid.addWidget(self.class_input)
        top_grid.addWidget(QLabel("Topic:"))
        top_grid.addWidget(self.topic_input)
        top_grid.addWidget(QLabel("Sub:"))
        top_grid.addWidget(self.subtopic_input)
        top_grid.addWidget(self.duration_spin)
        rv.addLayout(top_grid)

        # fields
        self.fields = {}
        field_defs = [
            ("title","Lesson Title (brief)"),
            ("learning_objectives","Learning Objectives (What learners will achieve)"),
            ("competencies","Competencies / Skills"),
            ("materials","Teaching Materials (Charts, textbooks, whiteboard...)"),
            ("introduction","Introduction / Warm-up (5 min)"),
            ("development","Lesson Development (Step-by-step)"),
            ("teacher_activities","Teacher Activities"),
            ("student_activities","Student Activities"),
            ("assessment","Assessment (How you will check learning)"),
            ("homework","Homework / Follow-up"),
            ("reflection","Teacher Reflection (After lesson)"),
        ]
        from PySide6.QtWidgets import QScrollArea
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        for key, placeholder in field_defs:
            form_layout.addWidget(QLabel(f"<b>{placeholder}</b>"))
            edit = QTextEdit()
            edit.setPlaceholderText(placeholder)
            edit.setFixedHeight(70 if key not in ("development","reflection") else 110)
            self.fields[key] = edit
            form_layout.addWidget(edit)
        scroll.setWidget(form_widget)
        rv.addWidget(scroll)

        # bottom actions
        action_row = QHBoxLayout()
        self.save_btn = QPushButton("💾 Save Lesson")
        self.save_btn.setObjectName("PrimaryButton")
        self.save_btn.clicked.connect(self.save_lesson)
        self.export_pdf_btn = QPushButton("📄 Export PDF")
        self.export_docx_btn = QPushButton("📝 Export DOCX")
        action_row.addWidget(self.save_btn)
        action_row.addWidget(self.export_pdf_btn)
        action_row.addWidget(self.export_docx_btn)
        action_row.addStretch()
        self.export_pdf_btn.clicked.connect(self.export_pdf)
        self.export_docx_btn.clicked.connect(self.export_docx)
        rv.addLayout(action_row)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([280, 720])

        main_layout = QVBoxLayout(self)
        main_layout.addWidget(splitter)

        self.load_lessons()
        self.new_lesson()

    def load_lessons(self):
        self.lesson_list.clear()
        try:
            session = self.db.get_session()
            query = session.query(Lesson)
            txt = self.search_input.text().lower()
            if txt:
                query = query.filter((Lesson.topic.ilike(f"%{txt}%")) | (Lesson.class_name.ilike(f"%{txt}%")) | (Lesson.title.ilike(f"%{txt}%")))
            lessons = query.order_by(Lesson.updated_at.desc()).all()
            for les in lessons:
                self.lesson_list.addItem(f"{les.id}: {les.class_name} - {les.topic} | {les.title or les.sub_topic or ''}")
            session.close()
        except Exception as e:
            print(e)

    def on_select_lesson(self, item):
        try:
            lesson_id = int(item.text().split(":")[0])
            session = self.db.get_session()
            les = session.query(Lesson).filter(Lesson.id==lesson_id).first()
            if les:
                self.current_lesson_id = les.id
                self.class_input.setText(les.class_name or "")
                self.topic_input.setText(les.topic or "")
                self.subtopic_input.setText(les.sub_topic or "")
                self.duration_spin.setValue(les.duration or 40)
                self.fields["title"].setText(les.title or "")
                self.fields["learning_objectives"].setText(les.learning_objectives or "")
                self.fields["competencies"].setText(les.competencies or "")
                self.fields["materials"].setText(les.materials or "")
                self.fields["introduction"].setText(les.introduction or "")
                self.fields["development"].setText(les.development or "")
                self.fields["teacher_activities"].setText(les.teacher_activities or "")
                self.fields["student_activities"].setText(les.student_activities or "")
                self.fields["assessment"].setText(les.assessment or "")
                self.fields["homework"].setText(les.homework or "")
                self.fields["reflection"].setText(les.reflection or "")
            session.close()
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def new_lesson(self):
        self.current_lesson_id = None
        self.class_input.clear()
        self.topic_input.clear()
        self.subtopic_input.clear()
        self.duration_spin.setValue(40)
        for edit in self.fields.values():
            edit.clear()

    def collect_data(self):
        return {
            "title": self.fields["title"].toPlainText(),
            "class_name": self.class_input.text(),
            "topic": self.topic_input.text(),
            "sub_topic": self.subtopic_input.text(),
            "duration": self.duration_spin.value(),
            "learning_objectives": self.fields["learning_objectives"].toPlainText(),
            "competencies": self.fields["competencies"].toPlainText(),
            "materials": self.fields["materials"].toPlainText(),
            "introduction": self.fields["introduction"].toPlainText(),
            "development": self.fields["development"].toPlainText(),
            "teacher_activities": self.fields["teacher_activities"].toPlainText(),
            "student_activities": self.fields["student_activities"].toPlainText(),
            "assessment": self.fields["assessment"].toPlainText(),
            "homework": self.fields["homework"].toPlainText(),
            "reflection": self.fields["reflection"].toPlainText(),
        }

    def save_lesson(self):
        data = self.collect_data()
        if not data["topic"]:
            QMessageBox.warning(self, "Validation", "Please enter Topic")
            return
        try:
            session = self.db.get_session()
            if self.current_lesson_id:
                les = session.query(Lesson).filter(Lesson.id==self.current_lesson_id).first()
                if les:
                    for k,v in data.items():
                        setattr(les, k, v)
                    les.updated_at = datetime.now()
            else:
                les = Lesson(**data)
                session.add(les)
            session.commit()
            self.current_lesson_id = les.id
            session.close()
            QMessageBox.information(self, "Saved", f"Lesson saved: {data['topic']}")
            self.load_lessons()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def delete_lesson(self):
        if not self.current_lesson_id:
            return
        if QMessageBox.question(self, "Delete", "Delete this lesson?") != QMessageBox.StandardButton.Yes:
            return
        try:
            session = self.db.get_session()
            les = session.query(Lesson).filter(Lesson.id==self.current_lesson_id).first()
            if les:
                session.delete(les)
                session.commit()
            session.close()
            self.new_lesson()
            self.load_lessons()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def duplicate_lesson(self):
        if not self.current_lesson_id:
            return
        data = self.collect_data()
        data["title"] = data["title"] + " (Copy)"
        self.current_lesson_id = None
        # fill UI then save
        self.fields["title"].setText(data["title"])
        self.save_lesson()

    def export_pdf(self):
        if not self.current_lesson_id:
            QMessageBox.warning(self, "Export", "Save lesson first")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Export PDF", f"Lesson_{self.topic_input.text()}.pdf", "PDF Files (*.pdf)")
        if not path:
            return
        try:
            session = self.db.get_session()
            les = session.query(Lesson).filter(Lesson.id==self.current_lesson_id).first()
            PDFExporter.export_lesson_plan(les, path)
            session.close()
            QMessageBox.information(self, "Exported", f"PDF saved to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def export_docx(self):
        if not self.current_lesson_id:
            QMessageBox.warning(self, "Export", "Save lesson first")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Export DOCX", f"Lesson_{self.topic_input.text()}.docx", "Word Documents (*.docx)")
        if not path:
            return
        try:
            session = self.db.get_session()
            les = session.query(Lesson).filter(Lesson.id==self.current_lesson_id).first()
            DOCXExporter.export_lesson_plan(les, path)
            session.close()
            QMessageBox.information(self, "Exported", f"DOCX saved")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

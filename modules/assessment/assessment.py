"""
Assessment Centre - Question bank and test generator
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QLabel, QPushButton, QTextEdit, QLineEdit, QComboBox, QSpinBox, QMessageBox, QFileDialog, QSplitter
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from core.database.db_manager import DatabaseManager
from core.database.models import Question, Assessment
from core.export.pdf_exporter import PDFExporter
import json
from datetime import datetime

class AssessmentCentreModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.db = DatabaseManager()
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left - Question Bank
        left = QWidget()
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>📚 Question Bank</b>"))
        filter_row = QHBoxLayout()
        self.type_filter = QComboBox()
        self.type_filter.addItems(["All","Multiple choice","Fill blanks","True/False","Short answer","Essay questions","Matching"])
        self.type_filter.currentTextChanged.connect(self.load_questions)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search topic/questions...")
        self.search.textChanged.connect(self.load_questions)
        filter_row.addWidget(self.type_filter)
        filter_row.addWidget(self.search)
        lv.addLayout(filter_row)

        self.q_list = QListWidget()
        self.q_list.itemClicked.connect(self.on_select_q)
        lv.addWidget(self.q_list)

        # add question form
        lv.addWidget(QLabel("<b>➕ Add New Question</b>"))
        self.q_type_input = QComboBox()
        self.q_type_input.addItems(["Multiple choice","Fill blanks","Matching","True/False","Short answer","Essay questions"])
        self.q_topic_input = QLineEdit()
        self.q_topic_input.setPlaceholderText("Topic e.g., Tenses")
        self.q_text_input = QTextEdit()
        self.q_text_input.setPlaceholderText("Question text")
        self.q_text_input.setFixedHeight(80)
        self.q_options_input = QTextEdit()
        self.q_options_input.setPlaceholderText('Options JSON e.g., ["A","B","C"] for MCQ')
        self.q_options_input.setFixedHeight(60)
        self.q_answer_input = QLineEdit()
        self.q_answer_input.setPlaceholderText("Answer")
        self.q_marks_spin = QSpinBox()
        self.q_marks_spin.setRange(1,100)
        self.q_marks_spin.setValue(1)
        self.add_q_btn = QPushButton("Add to Bank")
        self.add_q_btn.setObjectName("PrimaryButton")
        self.add_q_btn.clicked.connect(self.add_question)
        lv.addWidget(self.q_type_input)
        lv.addWidget(self.q_topic_input)
        lv.addWidget(self.q_text_input)
        lv.addWidget(self.q_options_input)
        lv.addWidget(self.q_answer_input)
        lv.addWidget(QLabel("Marks:"))
        lv.addWidget(self.q_marks_spin)
        lv.addWidget(self.add_q_btn)

        # Right - Test builder
        right = QWidget()
        rv = QVBoxLayout(right)
        rv.addWidget(QLabel("<b>📝 Build Assessment / Exam</b>"))
        title_row = QHBoxLayout()
        self.test_title = QLineEdit()
        self.test_title.setPlaceholderText("Test Title e.g., S2 Mid-Term English")
        self.class_input = QLineEdit()
        self.class_input.setPlaceholderText("Class")
        self.duration_spin = QSpinBox()
        self.duration_spin.setRange(10, 180)
        self.duration_spin.setValue(60)
        self.duration_spin.setSuffix(" min")
        title_row.addWidget(self.test_title)
        title_row.addWidget(self.class_input)
        title_row.addWidget(self.duration_spin)
        rv.addLayout(title_row)

        self.test_instructions = QTextEdit()
        self.test_instructions.setPlaceholderText("Instructions for students...")
        self.test_instructions.setFixedHeight(60)
        rv.addWidget(self.test_instructions)

        rv.addWidget(QLabel("<b>Selected Questions (Click question bank to add)</b>"))
        self.selected_list = QListWidget()
        rv.addWidget(self.selected_list)
        self.selected_questions = []  # list of Question objects

        btn_row = QHBoxLayout()
        self.clear_test_btn = QPushButton("Clear Test")
        self.random_btn = QPushButton("🎲 Random 10 Questions")
        self.save_test_btn = QPushButton("💾 Save Assessment")
        self.save_test_btn.setObjectName("PrimaryButton")
        self.export_test_btn = QPushButton("📄 Export PDF")
        btn_row.addWidget(self.clear_test_btn)
        btn_row.addWidget(self.random_btn)
        btn_row.addWidget(self.save_test_btn)
        btn_row.addWidget(self.export_test_btn)
        rv.addLayout(btn_row)

        self.clear_test_btn.clicked.connect(self.clear_test)
        self.random_btn.clicked.connect(self.random_test)
        self.save_test_btn.clicked.connect(self.save_assessment)
        self.export_test_btn.clicked.connect(self.export_pdf)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([380, 620])

        main = QVBoxLayout(self)
        main.addWidget(splitter)

        self.load_questions()
        self.current_question_id = None

    def load_questions(self):
        self.q_list.clear()
        try:
            session = self.db.get_session()
            q = session.query(Question)
            t = self.type_filter.currentText()
            if t != "All":
                q = q.filter(Question.type==t)
            txt = self.search.text().lower()
            if txt:
                q = q.filter((Question.topic.ilike(f"%{txt}%")) | (Question.question_text.ilike(f"%{txt}%")))
            qs = q.order_by(Question.created_at.desc()).limit(200).all()
            for qu in qs:
                self.q_list.addItem(f"{qu.id}: [{qu.type}] {qu.question_text[:80]} ({qu.marks}m)")
            session.close()
        except Exception as e:
            print(e)

    def on_select_q(self, item):
        try:
            qid = int(item.text().split(":")[0])
            session = self.db.get_session()
            qu = session.query(Question).filter(Question.id==qid).first()
            if qu:
                # add to selected test
                self.selected_questions.append(qu)
                self.selected_list.addItem(f"{qu.id}: {qu.question_text[:100]} ({qu.marks}m)")
            session.close()
        except Exception as e:
            print(e)

    def add_question(self):
        topic = self.q_topic_input.text()
        qtext = self.q_text_input.toPlainText()
        if not qtext:
            QMessageBox.warning(self, "Validation", "Question text required")
            return
        try:
            session = self.db.get_session()
            qu = Question(
                type=self.q_type_input.currentText(),
                topic=topic,
                question_text=qtext,
                options=self.q_options_input.toPlainText() or "[]",
                answer=self.q_answer_input.text(),
                marks=self.q_marks_spin.value()
            )
            session.add(qu)
            session.commit()
            session.close()
            QMessageBox.information(self, "Added", "Question added to bank")
            self.load_questions()
            self.q_text_input.clear()
            self.q_answer_input.clear()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def clear_test(self):
        self.selected_questions = []
        self.selected_list.clear()

    def random_test(self):
        self.clear_test()
        try:
            session = self.db.get_session()
            import random
            qs = session.query(Question).all()
            chosen = random.sample(qs, min(10, len(qs)))
            for qu in chosen:
                self.selected_questions.append(qu)
                self.selected_list.addItem(f"{qu.id}: {qu.question_text[:100]} ({qu.marks}m)")
            session.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def save_assessment(self):
        title = self.test_title.text()
        if not title or not self.selected_questions:
            QMessageBox.warning(self, "Validation", "Title and at least 1 question required")
            return
        try:
            session = self.db.get_session()
            q_ids = [q.id for q in self.selected_questions]
            total = sum(q.marks for q in self.selected_questions)
            assess = Assessment(
                title=title,
                class_name=self.class_input.text(),
                duration=self.duration_spin.value(),
                total_marks=total,
                instructions=self.test_instructions.toPlainText(),
                questions_data=json.dumps(q_ids)
            )
            session.add(assess)
            session.commit()
            session.close()
            QMessageBox.information(self, "Saved", f"Assessment saved - {total} marks")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def export_pdf(self):
        if not self.selected_questions:
            QMessageBox.warning(self, "Export", "No questions selected")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Export Assessment PDF", "assessment.pdf", "PDF Files (*.pdf)")
        if not path:
            return
        try:
            # create dummy Assessment object for exporter
            class Dummy:
                pass
            dummy = Dummy()
            dummy.title = self.test_title.text() or "English Assessment"
            dummy.class_name = self.class_input.text() or "S2"
            dummy.duration = self.duration_spin.value()
            dummy.total_marks = sum(q.marks for q in self.selected_questions)
            dummy.instructions = self.test_instructions.toPlainText()
            PDFExporter.export_assessment(dummy, self.selected_questions, path)
            QMessageBox.information(self, "Exported", f"Saved to {path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

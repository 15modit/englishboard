"""
Classroom Tools Widget - Timer, Stopwatch, Random Picker, Clock
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QListWidget, QSpinBox, QFrame, QLineEdit
from PySide6.QtCore import QTimer, QTime, Qt
from PySide6.QtGui import QFont
import random
from datetime import datetime

class ClassroomToolsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setSpacing(16)

        # Left column - Timer & Stopwatch
        left = QFrame()
        left.setObjectName("Card")
        lv = QVBoxLayout(left)

        # Timer
        lv.addWidget(QLabel("<b>⏱ Classroom Timer</b>"))
        timer_row = QHBoxLayout()
        self.timer_spin = QSpinBox()
        self.timer_spin.setRange(1, 120)
        self.timer_spin.setValue(5)
        self.timer_spin.setSuffix(" min")
        timer_row.addWidget(self.timer_spin)
        self.timer_label = QLabel("05:00")
        self.timer_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        self.timer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.timer_label.setStyleSheet("color: #2563eb;")
        self.timer_start_btn = QPushButton("Start Timer")
        self.timer_start_btn.setObjectName("PrimaryButton")
        self.timer_reset_btn = QPushButton("Reset")
        timer_row.addWidget(self.timer_start_btn)
        timer_row.addWidget(self.timer_reset_btn)
        lv.addLayout(timer_row)
        lv.addWidget(self.timer_label)

        self.timer = QTimer()
        self.timer.timeout.connect(self._tick_timer)
        self.timer_remaining = 0
        self.timer_start_btn.clicked.connect(self._start_timer)
        self.timer_reset_btn.clicked.connect(self._reset_timer)

        # Stopwatch
        lv.addWidget(QLabel("<b>⏲ Stopwatch</b>"))
        self.sw_label = QLabel("00:00")
        self.sw_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        self.sw_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lv.addWidget(self.sw_label)
        sw_row = QHBoxLayout()
        self.sw_start = QPushButton("Start")
        self.sw_stop = QPushButton("Stop")
        self.sw_reset = QPushButton("Reset")
        sw_row.addWidget(self.sw_start)
        sw_row.addWidget(self.sw_stop)
        sw_row.addWidget(self.sw_reset)
        lv.addLayout(sw_row)
        self.sw_timer = QTimer()
        self.sw_time = QTime(0,0,0)
        self.sw_timer.timeout.connect(self._tick_sw)
        self.sw_start.clicked.connect(lambda: self.sw_timer.start(1000))
        self.sw_stop.clicked.connect(self.sw_timer.stop)
        self.sw_reset.clicked.connect(self._reset_sw)

        # Clock
        lv.addWidget(QLabel("<b>🕒 Digital Clock</b>"))
        self.clock_label = QLabel()
        self.clock_label.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        self.clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lv.addWidget(self.clock_label)
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self._update_clock)
        self.clock_timer.start(1000)
        self._update_clock()

        layout.addWidget(left)

        # Right column - Random picker & notes
        right = QFrame()
        right.setObjectName("Card")
        rv = QVBoxLayout(right)
        rv.addWidget(QLabel("<b>🎲 Random Student Picker</b>"))
        input_row = QHBoxLayout()
        self.student_input = QLineEdit()
        self.student_input.setPlaceholderText("Enter student names separated by comma, or one per line")
        input_row.addWidget(self.student_input)
        rv.addLayout(input_row)
        self.student_list = QListWidget()
        self.student_list.addItems(["Auma Grace", "Okello John", "Nakato Sarah", "Mugisha David", "Atim Linda", "Ssempala Brian", "Nabirye Fatima", "Kato Joseph"])
        rv.addWidget(self.student_list)
        pick_row = QHBoxLayout()
        self.pick_btn = QPushButton("🎲 Pick Random Student")
        self.pick_btn.setObjectName("PrimaryButton")
        self.pick_result = QLabel("Ready to pick")
        self.pick_result.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        self.pick_result.setStyleSheet("color: #2563eb;")
        self.pick_result.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pick_row.addWidget(self.pick_btn)
        rv.addLayout(pick_row)
        rv.addWidget(self.pick_result)
        self.pick_btn.clicked.connect(self._pick_random)

        # Classroom notes
        rv.addWidget(QLabel("<b>📝 Quick Classroom Notes</b>"))
        from PySide6.QtWidgets import QTextEdit
        self.notes = QTextEdit()
        self.notes.setPlaceholderText("Type quick notes, observations, attendance...")
        rv.addWidget(self.notes)

        layout.addWidget(right)

    def _start_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.timer_start_btn.setText("Resume")
        else:
            if self.timer_remaining == 0:
                self.timer_remaining = self.timer_spin.value()*60
            self.timer.start(1000)
            self.timer_start_btn.setText("Pause")

    def _reset_timer(self):
        self.timer.stop()
        self.timer_remaining = 0
        self.timer_label.setText(f"{self.timer_spin.value():02d}:00")
        self.timer_start_btn.setText("Start Timer")

    def _tick_timer(self):
        self.timer_remaining -= 1
        m = self.timer_remaining//60
        s = self.timer_remaining%60
        self.timer_label.setText(f"{m:02d}:{s:02d}")
        if self.timer_remaining <= 0:
            self.timer.stop()
            self.timer_label.setText("Time's up!")
            self.timer_start_btn.setText("Start Timer")

    def _tick_sw(self):
        self.sw_time = self.sw_time.addSecs(1)
        self.sw_label.setText(self.sw_time.toString("mm:ss"))

    def _reset_sw(self):
        self.sw_timer.stop()
        self.sw_time = QTime(0,0,0)
        self.sw_label.setText("00:00")

    def _update_clock(self):
        now = datetime.now()
        self.clock_label.setText(now.strftime("%I:%M:%S %p\n%A, %d %B %Y"))

    def _pick_random(self):
        # gather names
        text = self.student_input.text().strip()
        if text:
            # parse comma separated
            names = [n.strip() for n in text.replace("\n",",").split(",") if n.strip()]
        else:
            names = [self.student_list.item(i).text() for i in range(self.student_list.count())]
        if not names:
            self.pick_result.setText("No students!")
            return
        choice = random.choice(names)
        self.pick_result.setText(f"🎉 {choice}")

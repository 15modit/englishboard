"""
Speaking & Listening Module
"""
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QLabel, QPushButton, QTextEdit, QFrame, QFileDialog, QSlider, QComboBox
from PySide6.QtCore import Qt, QUrl, QTimer
from PySide6.QtGui import QFont
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput

DEBATE_TOPICS = [
    "Should mobile phones be allowed in secondary schools?",
    "Is boarding school better than day school?",
    "Should uniforms be compulsory?",
    "Is social media harmful to teenagers?",
    "Should corporal punishment be abolished?",
    "Is climate change the biggest threat to Uganda?",
    "Should English be the only language of instruction?",
    "Is online learning effective?",
]

ROLE_PLAYS = [
    "At the market - bargaining dialogue",
    "Job interview - formal English",
    "Doctor and patient - health vocabulary",
    "Debate: Headteacher vs student council",
    "Tour guide explaining cultural site",
]

class SpeakingListeningModule(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout(self)

        left = QFrame()
        left.setObjectName("Card")
        lv = QVBoxLayout(left)
        lv.addWidget(QLabel("<b>🎙️ Speaking Activities</b>"))

        # Debate topics
        lv.addWidget(QLabel("<b>🔥 Debate Topics</b>"))
        self.debate_list = QListWidget()
        self.debate_list.addItems(DEBATE_TOPICS)
        lv.addWidget(self.debate_list)

        lv.addWidget(QLabel("<b>🎭 Role-play Scenarios</b>"))
        self.role_list = QListWidget()
        self.role_list.addItems(ROLE_PLAYS)
        lv.addWidget(self.role_list)

        # Speech timer
        lv.addWidget(QLabel("<b>⏱ Speech Timer</b>"))
        self.speech_timer_label = QLabel("02:00")
        self.speech_timer_label.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        self.speech_timer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.speech_timer_label.setStyleSheet("color:#dc2626;")
        lv.addWidget(self.speech_timer_label)
        row = QHBoxLayout()
        self.start_speech_btn = QPushButton("Start 2-min Speech")
        self.start_speech_btn.setObjectName("PrimaryButton")
        self.stop_speech_btn = QPushButton("Stop")
        row.addWidget(self.start_speech_btn)
        row.addWidget(self.stop_speech_btn)
        lv.addLayout(row)

        self.speech_time_left = 120
        self.speech_timer = QTimer()
        self.speech_timer.timeout.connect(self._tick_speech)
        self.start_speech_btn.clicked.connect(self._start_speech)
        self.stop_speech_btn.clicked.connect(self.speech_timer.stop)

        layout.addWidget(left)

        right = QFrame()
        right.setObjectName("Card")
        rv = QVBoxLayout(right)
        rv.addWidget(QLabel("<b>🎧 Listening Lab (Audio Library)</b>"))

        # Audio player
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)

        self.audio_list = QListWidget()
        self.audio_list.setPlaceholderText = lambda: None
        # placeholder audio files - user adds own MP3
        self.audio_list.addItem("Sample: English Listening - No file yet (Add MP3)")
        rv.addWidget(self.audio_list)

        btn_row = QHBoxLayout()
        self.add_audio_btn = QPushButton("➕ Add MP3")
        self.play_btn = QPushButton("▶ Play")
        self.pause_btn = QPushButton("⏸ Pause")
        self.stop_btn = QPushButton("⏹ Stop")
        btn_row.addWidget(self.add_audio_btn)
        btn_row.addWidget(self.play_btn)
        btn_row.addWidget(self.pause_btn)
        btn_row.addWidget(self.stop_btn)
        rv.addLayout(btn_row)

        self.add_audio_btn.clicked.connect(self._add_audio)
        self.play_btn.clicked.connect(self.player.play)
        self.pause_btn.clicked.connect(self.player.pause)
        self.stop_btn.clicked.connect(self.player.stop)

        rv.addWidget(QLabel("<b>📝 Listening Comprehension Questions</b>"))
        self.listen_q = QTextEdit()
        self.listen_q.setPlaceholderText("Write questions for current audio: e.g., What is main idea? List 3 details...")
        rv.addWidget(self.listen_q)

        rv.addWidget(QLabel("<b>💬 Discussion Activities</b>"))
        self.discussion = QTextEdit()
        self.discussion.setPlaceholderText("Group discussion prompts, pair work...")
        self.discussion.setText("Pair Work: Students listen twice, take notes, then compare with partner.\nDiscussion: Do you agree with speaker? Why?\nExtension: Summarize audio in 5 sentences.")
        rv.addWidget(self.discussion)

        layout.addWidget(right)

    def _add_audio(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select MP3", "", "Audio Files (*.mp3 *.wav *.ogg *.m4a)")
        if path:
            self.audio_list.addItem(path)
            self.player.setSource(QUrl.fromLocalFile(path))

    def _start_speech(self):
        self.speech_time_left = 120
        self.speech_timer.start(1000)

    def _tick_speech(self):
        self.speech_time_left -= 1
        m = self.speech_time_left // 60
        s = self.speech_time_left % 60
        self.speech_timer_label.setText(f"{m:02d}:{s:02d}")
        if self.speech_time_left <= 0:
            self.speech_timer.stop()
            self.speech_timer_label.setText("Time up!")

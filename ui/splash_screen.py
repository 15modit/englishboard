"""
MODIT Splash Screen
"""
from PySide6.QtWidgets import QSplashScreen, QLabel, QVBoxLayout, QWidget
from PySide6.QtGui import QPixmap, QPainter, QColor, QFont, QLinearGradient
from PySide6.QtCore import Qt, QTimer

class MODITSplashScreen(QSplashScreen):
    def __init__(self):
        pix = QPixmap(600, 400)
        pix.fill(QColor("#0f172a"))
        super().__init__(pix)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)

    def drawContents(self, painter):
        # gradient background
        grad = QLinearGradient(0,0,0,400)
        grad.setColorAt(0, QColor("#0f172a"))
        grad.setColorAt(1, QColor("#1e293b"))
        painter.fillRect(self.rect(), grad)

        painter.setPen(QColor("white"))
        font = QFont("Segoe UI", 36, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(40, 120, "MODIT")

        font2 = QFont("Segoe UI", 28, QFont.Weight.Bold)
        painter.setFont(font2)
        painter.setPen(QColor("#60a5fa"))
        painter.drawText(40, 165, "EnglishBoard")

        painter.setPen(QColor("#94a3b8"))
        font3 = QFont("Segoe UI", 12)
        painter.setFont(font3)
        painter.drawText(40, 195, "The Digital English Classroom for High Schools")

        painter.setPen(QColor("#64748b"))
        font4 = QFont("Segoe UI", 9)
        painter.setFont(font4)
        painter.drawText(40, 350, "Version 1.0.0 • MODIT Technologies • Offline First")
        painter.drawText(40, 370, "Loading modules, whiteboard engine, and resources...")

        # logo placeholder box
        painter.setPen(QColor("#2563eb"))
        painter.setBrush(QColor("#2563eb"))
        painter.drawRoundedRect(480, 40, 80, 80, 16, 16)
        painter.setPen(QColor("white"))
        painter.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        painter.drawText(495, 95, "M")

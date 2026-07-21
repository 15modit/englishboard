"""
MODIT EnglishBoard - Theme Manager - Light/Dark QSS Themes
"""
from enum import Enum

class Theme(Enum):
    LIGHT = "light"
    DARK = "dark"

LIGHT_QSS = """
/* MODIT EnglishBoard Light Theme */
QMainWindow { background: #f5f7fb; }
QWidget { font-family: 'Segoe UI', Arial; font-size: 10pt; color: #1e293b; }
#Sidebar { background: #0f172a; border: none; }
#Sidebar QPushButton {
    text-align: left; padding: 12px 16px; border: none; background: transparent;
    color: #94a3b8; font-size: 10.5pt; border-radius: 8px; margin: 2px 8px;
}
#Sidebar QPushButton:hover { background: #1e293b; color: #f1f5f9; }
#Sidebar QPushButton:checked { background: #2563eb; color: white; font-weight: 600; }
#BrandLabel { color: white; font-size: 16pt; font-weight: 800; }
#TaglineLabel { color: #94a3b8; font-size: 8pt; }
#Ribbon { background: white; border-bottom: 1px solid #e2e8f0; }
#Ribbon QPushButton { border: 1px solid #e2e8f0; border-radius: 6px; padding: 6px 12px; background: white; }
#Ribbon QPushButton:hover { background: #f1f5f9; border-color: #2563eb; }
#Ribbon QPushButton:checked { background: #2563eb; color: white; }
QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QComboBox {
    background: white; border: 1px solid #cbd5e1; border-radius: 6px; padding: 6px; selection-background-color: #2563eb;
}
QLineEdit:focus, QTextEdit:focus { border: 1.5px solid #2563eb; }
QTableWidget { background: white; gridline-color: #e2e8f0; border: 1px solid #e2e8f0; border-radius: 8px; }
QHeaderView::section { background: #f8fafc; border: none; padding: 8px; border-bottom: 1px solid #e2e8f0; font-weight: 600; }
QPushButton#PrimaryButton { background: #2563eb; color: white; border: none; border-radius: 6px; padding: 8px 18px; font-weight: 600; }
QPushButton#PrimaryButton:hover { background: #1d4ed8; }
QPushButton#SecondaryButton { background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 6px; padding: 8px 18px; }
QScrollArea { background: transparent; border: none; }
QTabWidget::pane { background: white; border: 1px solid #e2e8f0; border-radius: 8px; top: -1px; }
QTabBar::tab { background: #f1f5f9; padding: 8px 16px; border: 1px solid #e2e8f0; border-bottom: none; margin-right: 2px; border-top-left-radius: 6px; border-top-right-radius: 6px; }
QTabBar::tab:selected { background: white; border-bottom: 1px solid white; color: #2563eb; font-weight: 600; }
#Card { background: white; border: 1px solid #e2e8f0; border-radius: 12px; }
#DashboardCard { background: white; border: 1px solid #e2e8f0; border-radius: 12px; }
#DashboardCard:hover { border-color: #2563eb; }
"""

DARK_QSS = """
QMainWindow { background: #0b1220; }
QWidget { font-family: 'Segoe UI', Arial; font-size: 10pt; color: #e2e8f0; }
#Sidebar { background: #020617; border: none; }
#Sidebar QPushButton { text-align: left; padding: 12px 16px; border: none; background: transparent; color: #94a3b8; font-size: 10.5pt; border-radius: 8px; margin: 2px 8px; }
#Sidebar QPushButton:hover { background: #1e293b; color: #f1f5f9; }
#Sidebar QPushButton:checked { background: #2563eb; color: white; font-weight: 600; }
#BrandLabel { color: white; font-size: 16pt; font-weight: 800; }
#TaglineLabel { color: #64748b; font-size: 8pt; }
#Ribbon { background: #0f172a; border-bottom: 1px solid #1e293b; }
#Ribbon QPushButton { border: 1px solid #1e293b; border-radius: 6px; padding: 6px 12px; background: #1e293b; color: #e2e8f0; }
#Ribbon QPushButton:hover { background: #334155; }
#Ribbon QPushButton:checked { background: #2563eb; color: white; }
QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QComboBox { background: #1e293b; border: 1px solid #334155; border-radius: 6px; padding: 6px; color: #e2e8f0; }
QTableWidget { background: #0f172a; gridline-color: #1e293b; border: 1px solid #1e293b; border-radius: 8px; }
QHeaderView::section { background: #1e293b; border: none; padding: 8px; border-bottom: 1px solid #334155; font-weight: 600; color: #94a3b8; }
QPushButton#PrimaryButton { background: #2563eb; color: white; border: none; border-radius: 6px; padding: 8px 18px; font-weight: 600; }
QPushButton#SecondaryButton { background: #1e293b; border: 1px solid #334155; border-radius: 6px; padding: 8px 18px; color: #e2e8f0; }
QScrollArea { background: transparent; border: none; }
QTabWidget::pane { background: #0f172a; border: 1px solid #1e293b; border-radius: 8px; }
QTabBar::tab { background: #1e293b; padding: 8px 16px; border: 1px solid #1e293b; color: #94a3b8; border-top-left-radius: 6px; border-top-right-radius: 6px; }
QTabBar::tab:selected { background: #0f172a; color: #60a5fa; font-weight: 600; }
#Card { background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; }
#DashboardCard { background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; }
"""

class ThemeManager:
    def __init__(self):
        self.current = Theme.LIGHT

    def get_qss(self, theme: Theme = None):
        t = theme or self.current
        return LIGHT_QSS if t == Theme.LIGHT else DARK_QSS

    def apply(self, app, theme: Theme):
        self.current = theme
        app.setStyleSheet(self.get_qss(theme))

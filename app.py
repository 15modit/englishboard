"""
MODIT EnglishBoard - Main Entry Point
The Digital English Classroom for High Schools
Developer: MODIT Technologies
"""
import sys
import os
from pathlib import Path

# Ensure project root is in path
ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon

from ui.splash_screen import MODITSplashScreen
from ui.main_window import MainWindow

# Optional icon creation if not exists
def ensure_icon():
    icon_dir = ROOT / "assets" / "icons"
    icon_dir.mkdir(parents=True, exist_ok=True)
    # create a simple icon file placeholder - real ico should be added
    # We'll generate a PNG icon using Pillow if available
    try:
        from PIL import Image, ImageDraw
        icon_path = icon_dir / "app.png"
        if not icon_path.exists():
            img = Image.new("RGBA", (256,256), "#0f172a")
            draw = ImageDraw.Draw(img)
            # blue square
            draw.rounded_rectangle([32,32,224,224], radius=32, fill="#2563eb")
            # letter M
            draw.text((80,80), "M", fill="white", font=None)  # simplified
            img.save(icon_path)
    except Exception as e:
        print(f"Icon generation skipped: {e}")

def main():
    ensure_icon()

    app = QApplication(sys.argv)
    app.setApplicationName("MODIT EnglishBoard")
    app.setOrganizationName("MODIT Technologies")
    app.setOrganizationDomain("modit.ug")

    # Splash screen
    splash = MODITSplashScreen()
    splash.show()

    # Database init check
    try:
        from core.database.db_manager import DatabaseManager
        db = DatabaseManager()
        print("Database initialized at", db.get_engine())
    except Exception as e:
        print(f"Database init error: {e}")

    main_window = MainWindow(app)
    # Store app reference for theme manager
    main_window.app = app

    # Show main window after splash delay
    def show_main():
        splash.finish(main_window)
        main_window.show()

    QTimer.singleShot(1800, show_main)

    sys.exit(app.exec())

if __name__ == "__main__":
    main()

# MODIT EnglishBoard
### The Digital English Classroom for High Schools
**Developer:** MODIT Technologies  
**Version:** 1.0.0  
**Platform:** Offline Windows Desktop (Python 3.13+ / PySide6)

A complete offline interactive English Language teaching platform for high school English teachers.

#### Features
- **Interactive Whiteboard**: Pen, marker, highlighter, shapes, text, speech bubbles, laser, layers, infinite canvas, .meb format, PDF/PNG/PPTX export
- **Lesson Planner**: Full CPD-style planner with objectives, activities, assessment, reflection
- **Grammar Centre**: 25+ topics with explanations, examples, exercises, common mistakes
- **Vocabulary Centre**: Offline dictionary with IPA, synonyms, antonyms, collocations
- **Reading Centre**: Passage manager with annotation & comprehension Q&A
- **Literature Centre**: Poetry, novels, plays analysis tools
- **Writing Centre**: Templates for essays, letters, reports, speeches
- **Speaking & Listening**: Debate topics, timer, role-play, audio library
- **Assessment Centre**: 6 question types, question bank, random test generation, marking schemes
- **Resource Library**: PDF/Docx/Image/Audio/Video management
- **Classroom Tools**: Timer, stopwatch, random picker, clock, notes

#### Architecture
- **Clean Modular MVC**: core / modules / ui separation
- **Database**: SQLite + SQLAlchemy ORM
- **Graphics**: QGraphicsScene / QGraphicsView engine
- **Themes**: Light/Dark, touch support, shortcuts

#### Project Structure
```
MODIT_EnglishBoard/
  app.py
  core/
    whiteboard/  -> Scene, View, Tools, Items, Undo stack
    database/    -> SQLAlchemy models, seed data
    export/      -> .meb, PDF, DOCX, PPTX
    themes/      -> QSS themes
    settings/    -> QSettings manager
  modules/
  ui/            -> MainWindow, Sidebar, Ribbon, Splash
  assets/
  templates/
```

#### Installation (Windows Offline)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

#### Build Executable
```bash
pip install pyinstaller
pyinstaller --name "MODIT EnglishBoard" --windowed --icon assets/icons/app.ico app.py
```

#### File Formats
- `.meb` : MODIT EnglishBoard Lesson (ZIP containing JSON + assets)
- Export: PDF (ReportLab), PNG/JPEG (Pillow), PPTX (python-pptx via docx? PowerPoint)

© 2026 MODIT Technologies. All rights reserved.
Offline-first. No internet required.

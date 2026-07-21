"""
MODIT EnglishBoard - Database Models
SQLAlchemy ORM for offline SQLite
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float, ForeignKey, JSON
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Lesson(Base):
    __tablename__ = 'lessons'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    class_name = Column(String(100))  # e.g., S1, S2
    topic = Column(String(255))
    sub_topic = Column(String(255))
    learning_objectives = Column(Text)
    competencies = Column(Text)
    materials = Column(Text)
    introduction = Column(Text)
    development = Column(Text)
    teacher_activities = Column(Text)
    student_activities = Column(Text)
    assessment = Column(Text)
    homework = Column(Text)
    reflection = Column(Text)
    duration = Column(Integer, default=40)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    is_favourite = Column(Boolean, default=False)
    tags = Column(String(500))

class GrammarTopic(Base):
    __tablename__ = 'grammar_topics'
    id = Column(Integer, primary_key=True)
    category = Column(String(100), nullable=False)  # e.g., Parts of Speech, Tenses
    title = Column(String(200), nullable=False)
    level = Column(String(50), default="High School")
    explanation = Column(Text, nullable=False)
    examples = Column(Text)  # JSON string or delimited
    activities = Column(Text)
    exercises = Column(Text)  # JSON
    teacher_notes = Column(Text)
    common_mistakes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

class VocabularyWord(Base):
    __tablename__ = 'vocabulary_words'
    id = Column(Integer, primary_key=True)
    word = Column(String(150), nullable=False, unique=True, index=True)
    definition = Column(Text, nullable=False)
    pronunciation = Column(String(200))
    ipa = Column(String(200))
    part_of_speech = Column(String(50))
    example_sentences = Column(Text)
    synonyms = Column(Text)
    antonyms = Column(Text)
    word_family = Column(Text)
    collocations = Column(Text)
    level = Column(String(50), default="B1")
    is_favourite = Column(Boolean, default=False)
    list_name = Column(String(100), default="General")

class ReadingPassage(Base):
    __tablename__ = 'reading_passages'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    source = Column(String(255))
    level = Column(String(50), default="High School")
    word_count = Column(Integer)
    vocabulary_notes = Column(Text)  # JSON
    questions = Column(Text)  # JSON comprehension Q&A
    discussion_notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    is_favourite = Column(Boolean, default=False)

class LiteratureWork(Base):
    __tablename__ = 'literature_works'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    author = Column(String(200))
    genre = Column(String(50))  # Poetry, Novel, Play, Short Story
    period = Column(String(100))
    summary = Column(Text)
    plot = Column(Text)
    characters = Column(Text)  # JSON analysis
    themes = Column(Text)
    literary_devices = Column(Text)
    symbolism = Column(Text)
    setting_analysis = Column(Text)
    teacher_notes = Column(Text)
    full_text = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    is_favourite = Column(Boolean, default=False)

class WritingTemplate(Base):
    __tablename__ = 'writing_templates'
    id = Column(Integer, primary_key=True)
    type = Column(String(100), nullable=False)  # Narrative, Descriptive, Argumentative, etc.
    title = Column(String(255))
    structure = Column(Text)
    example = Column(Text)
    guide = Column(Text)
    marking_guide = Column(Text)
    word_limit = Column(Integer, default=350)
    created_at = Column(DateTime, default=datetime.now)

class Question(Base):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True)
    type = Column(String(50), nullable=False)  # MCQ, Fill blanks, Matching, TrueFalse, Short, Essay
    topic = Column(String(200))
    difficulty = Column(String(20), default="Medium")
    question_text = Column(Text, nullable=False)
    options = Column(Text)  # JSON for MCQ
    answer = Column(Text)
    explanation = Column(Text)
    marks = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.now)

class Assessment(Base):
    __tablename__ = 'assessments'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    class_name = Column(String(100))
    subject = Column(String(100), default="English")
    duration = Column(Integer, default=60)
    total_marks = Column(Integer, default=100)
    instructions = Column(Text)
    questions_data = Column(Text)  # JSON list of question IDs + custom
    marking_scheme = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

class Resource(Base):
    __tablename__ = 'resources'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)  # PDF, Word, Image, Audio, Video, Worksheet
    file_path = Column(String(500))
    file_size = Column(Integer)
    description = Column(Text)
    tags = Column(String(500))
    is_favourite = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)

class WhiteboardFile(Base):
    __tablename__ = 'whiteboard_files'
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    file_path = Column(String(500))
    thumbnail_path = Column(String(500))
    page_count = Column(Integer, default=1)
    lesson_id = Column(Integer, ForeignKey('lessons.id'), nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    is_favourite = Column(Boolean, default=False)

class UserSetting(Base):
    __tablename__ = 'user_settings'
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, nullable=False)
    value = Column(Text)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

class ClassroomActivity(Base):
    __tablename__ = 'classroom_activities'
    id = Column(Integer, primary_key=True)
    type = Column(String(100))  # Debate, Discussion, RolePlay
    title = Column(String(255))
    description = Column(Text)
    duration = Column(Integer, default=10)
    materials = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

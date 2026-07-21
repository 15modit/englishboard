"""
MODIT EnglishBoard - Database Manager
Handles SQLite + SQLAlchemy session, initialization and seeding
"""
import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

# Grammar seed data - comprehensive
GRAMMAR_SEED = [
    {"category":"Parts of Speech","title":"Parts of Speech - Overview","explanation":"English has 8 major parts of speech: Noun, Pronoun, Verb, Adjective, Adverb, Preposition, Conjunction, Interjection. Each serves a different function in sentence.","examples":"Noun: book, Kampala\nPronoun: he, they\nVerb: run, teach\nAdjective: beautiful, tall\nAdverb: quickly, very\nPreposition: in, on, under\nConjunction: and, but, because\nInterjection: Wow!, Oh!","activities":"1. Identify parts of speech in newspaper sentences\n2. Class sorting game with word cards\n3. Create sentences using each part","exercises":'[{"q":"The children ___ playing in the compound.","a":"are"},{"q":"Which is an interjection?","a":"Wow!"}]',"teacher_notes":"Start with concrete examples from students' immediate environment. Use local names and places.","common_mistakes":"Confusing adjective and adverb: He speaks English good (wrong) -> well (correct)"},
    {"category":"Nouns","title":"Nouns - Types and Functions","explanation":"A noun is a naming word. Types: Common, Proper, Abstract, Collective, Countable, Uncountable. Nouns function as subject, object, complement.","examples":"Common: school, teacher\nProper: Uganda, Nile\nAbstract: honesty, courage\nCollective: team, flock, bunch\nCountable: one book, two books\nUncountable: water, information","activities":"Collective nouns matching game, Proper vs Common sorting","exercises":'[]',"teacher_notes":"Use school environment for examples.","common_mistakes":"Childrens (wrong) -> Children (correct)"},
    {"category":"Pronouns","title":"Pronouns","explanation":"Pronouns replace nouns to avoid repetition. Types: Personal, Possessive, Demonstrative, Reflexive, Relative, Interrogative.","examples":"I, you, he, she, it, we, they\nmine, yours, his, hers\nthis, that, these, those\nmyself, yourself\nwho, which, that\nwho, whom, whose","activities":"Pronoun replacement exercise","exercises":'[]',"teacher_notes":"Emphasize subject vs object pronouns.","common_mistakes":"Between you and I (wrong) -> me"},
    {"category":"Verbs","title":"Verbs and Verb Forms","explanation":"Verbs show action or state. Types: Main, Auxiliary, Modal, Transitive, Intransitive, Regular, Irregular.","examples":"Action: go, teach, write\nState: be, seem, become\nAuxiliary: be, have, do\nModal: can, must, should","activities":"Verb charades","exercises":'[]',"teacher_notes":"Teach irregular verbs in groups.","common_mistakes":"He go to school daily -> goes"},
    {"category":"Tenses","title":"The Twelve Tenses","explanation":"Tenses show time of action. Three main: Present, Past, Future each with Simple, Continuous, Perfect, Perfect Continuous.","examples":"Present Simple: She teaches English.\nPresent Continuous: She is teaching now.\nPast Simple: She taught yesterday.\nFuture Simple: She will teach tomorrow.\nPresent Perfect: She has taught for 10 years.","activities":"Timeline drawing for tenses","exercises":'[]',"teacher_notes":"Use timeline visual on whiteboard.","common_mistakes":"I have went (wrong) -> have gone"},
    {"category":"Adjectives","title":"Adjectives - Comparison and Order","explanation":"Adjectives describe nouns. Order: Opinion, Size, Age, Shape, Colour, Origin, Material, Purpose + Noun. Three degrees: positive, comparative, superlative.","examples":"a beautiful old wooden table\ntall -> taller -> tallest\nbeautiful -> more beautiful -> most beautiful","activities":"Describe classmates using adjective order","exercises":'[]',"teacher_notes":"Drill comparison with common adjectives.","common_mistakes":"More better -> better"},
    {"category":"Adverbs","title":"Adverbs","explanation":"Adverbs modify verbs, adjectives, other adverbs. Types: Manner, Place, Time, Frequency, Degree.","examples":"Manner: quickly, slowly\nPlace: here, everywhere\nTime: yesterday, soon\nFrequency: always, never, often\nDegree: very, quite, extremely","activities":" adverb hunt in passage","exercises":'[]',"teacher_notes":"Adverb position rules important.","common_mistakes":"He speaks English good -> well"},
    {"category":"Active and Passive Voice","title":"Active and Passive Voice","explanation":"Active: Subject does action. Passive: Object becomes subject. Used when doer unknown or focus on action.","examples":"Active: The teacher marked the books.\nPassive: The books were marked by the teacher.\nSimple Present: is/are + past participle","activities":"Transform active to passive in groups","exercises":'[]',"teacher_notes":"Show when passive is preferred in reports.","common_mistakes":"The work is been done -> has been"},
    {"category":"Punctuation","title":"Punctuation Marks","explanation":"Punctuation makes meaning clear. Period, comma, question mark, exclamation, colon, semicolon, apostrophe, quotation marks.","examples":"Comma for list: I bought books, pens, and rulers.\nApostrophe possession: teacher's book, students' desks","activities":"Punctuate unpunctuated paragraph","exercises":'[]',"teacher_notes":"Dictation with focus on punctuation.","common_mistakes":"Its vs It's"},
    {"category":"Figures of Speech","title":"Figures of Speech","explanation":"Simile (like/as), Metaphor (direct), Personification, Hyperbole, Idiom, Proverb, Alliteration, Oxymoron.","examples":"Simile: as brave as a lion\nMetaphor: Time is money\nPersonification: The wind whispered\nHyperbole: I've told you a million times","activities":"Identify figures in Ugandan oral literature","exercises":'[]',"teacher_notes":"Link to local proverbs.","common_mistakes":"Confusing simile and metaphor"},
]

VOCAB_SEED = [
    {"word":"eloquent","definition":"Fluent or persuasive in speaking or writing","pronunciation":"el-uh-kwuhnt","ipa":"/ˈɛləkwənt/","part_of_speech":"adjective","example_sentences":"She gave an eloquent speech about education.; Nelson Mandela was an eloquent speaker.","synonyms":"articulate, expressive, fluent","antonyms":"inarticulate, tongue-tied","word_family":"eloquence (n), eloquently (adv)","collocations":"eloquent speaker, eloquent defense","level":"B2"},
    {"word":"diligent","definition":"Having or showing care and conscientiousness in one's work","pronunciation":"dil-i-jent","ipa":"/ˈdɪlɪdʒənt/","part_of_speech":"adjective","example_sentences":"The diligent student completed all assignments early.","synonyms":"hardworking, industrious","antonyms":"lazy, negligent","word_family":"diligence (n)","collocations":"diligent worker, diligent study","level":"B1"},
    {"word":"ambiguous","definition":"Open to more than one interpretation","pronunciation":"am-big-yoo-uhs","ipa":"/æmˈbɪɡjuəs/","part_of_speech":"adjective","example_sentences":"His answer was ambiguous and confused everyone.","synonyms":"vague, unclear","antonyms":"clear, explicit","word_family":"ambiguity (n)","collocations":"ambiguous statement","level":"B2"},
    {"word":"benevolent","definition":"Well meaning and kindly","pronunciation":"buh-nev-uh-lent","ipa":"/bəˈnevələnt/","part_of_speech":"adjective","example_sentences":"The benevolent teacher helped struggling students.","synonyms":"kind, generous","antonyms":"malevolent, cruel","word_family":"benevolence (n)","collocations":"benevolent organization","level":"B2"},
    {"word":"comprehend","definition":"Grasp mentally; understand","pronunciation":"kom-pri-hend","ipa":"/ˌkɒmprɪˈhend/","part_of_speech":"verb","example_sentences":"Some students find it hard to comprehend Shakespeare.","synonyms":"understand, grasp","antonyms":"misunderstand","word_family":"comprehension (n), comprehensive (adj)","collocations":"fully comprehend","level":"B1"},
    {"word":"meticulous","definition":"Showing great attention to detail; very careful and precise","pronunciation":"muh-tik-yuh-luhs","ipa":"/məˈtɪkjələs/","part_of_speech":"adjective","example_sentences":"She was meticulous in checking her essay for errors.","synonyms":"careful, thorough","antonyms":"careless","word_family":"meticulously (adv)","collocations":"meticulous planning","level":"C1"},
]

LITERATURE_SEED = [
    {"title":"The River Between","author":"Ngũgĩ wa Thiong'o","genre":"Novel","period":"African Colonial","summary":"Story of Waiyaki, caught between Gikuyu tradition and colonial Christianity in Kenya. Explores cultural conflict, education, love across ridges.","plot":"Waiyaki tries to bridge Makuyu and Kameno ridges, torn between tradition and missionary education. His love for Nyambura complicates reconciliation.","characters":"Waiyaki - protagonist, idealistic; Nyambura - missionary daughter; Chege - Waiyaki's father, traditionalist; Joshua - Nyambura's father, Christian convert","themes":"Tradition vs Change, Education as liberation, Colonialism, Cultural Identity, Love and Sacrifice","literary_devices":"Symbolism (river), Irony, Foreshadowing, Conflict (internal/external)","symbolism":"River Honia symbolizes division and potential unity; Ridges symbolize opposing worldviews","setting_analysis":"Kenya during British colonialism, Kameno vs Makuyu ridges, white settler influence","teacher_notes":"Compare with Uganda's colonial education experience. Discuss relevance to contemporary cultural debates."},
    {"title":"An African Thunderstorm","author":"David Rubadiri","genre":"Poetry","period":"Post-colonial","summary":"Vivid description of an approaching storm from West as metaphor for colonialism, moving from natural beauty to ominous domination.","plot":"Poem traces cloud from west, wind, rain, destruction - allegorical reading","characters":"Narrator as observer; Clouds/Wind as colonial force","themes":"Colonialism, Nature's power, Fear of unknown, Change","literary_devices":"Simile, Metaphor, Personification, Alliteration, Onomatopoeia","symbolism":"West = Europe/Colonialism; Storm = Colonial invasion","setting_analysis":"African village setting, open sky","teacher_notes":"Great for teaching imagery and allegory. Link to oral performance."},
]

WRITING_SEED = [
    {"type":"Argumentative essays","title":"Structure of Argumentative Essay","structure":"1. Introduction - Hook + Thesis\n2. Body Paragraph 1 - Argument 1 + Evidence\n3. Body Paragraph 2 - Argument 2 + Evidence\n4. Counter-argument and Rebuttal\n5. Conclusion - Restate thesis + Call to action","example":"Topic: Should mobile phones be allowed in schools?\nIntroduction: Technology is ubiquitous...\nBody: Benefits for learning... While distracting...\nConclusion: Regulated use beneficial...","guide":"PEEL: Point, Evidence, Explain, Link. Use cohesive devices: Firstly, Moreover, However, Therefore","marking_guide":"Content 30%, Organization 25%, Language 25%, Mechanics 20%","word_limit":500},
    {"type":"Formal letters","title":"Formal Letter Format","structure":"Sender address, Date, Recipient address, Salutation (Dear Sir/Madam), Subject line, Body (purpose, details, request), Closing (Yours faithfully/sincerely), Signature","example":"Application for leave, Complaint to headteacher, Letter to editor","guide":"Use formal tone, no contractions, polite language, clear paragraphs","marking_guide":"Format 20%, Content 40%, Language 30%, Tone 10%","word_limit":300},
    {"type":"Narrative writing","title":"Narrative Writing Guide","structure":"Orientation, Complication, Rising Action, Climax, Falling Action, Resolution, Coda/moral","example":"My first day at secondary school narrative arc","guide":"Show don't tell. Use dialogue, sensory details, past tenses, time connectives","marking_guide":"Creativity 30%, Structure 25%, Language 30%, Originality 15%","word_limit":450},
]

READING_SEED = [
    {"title":"The Importance of Girl Child Education","content":"Education is a fundamental human right and the cornerstone of national development. In many parts of East Africa, including Uganda, girl child education has historically faced challenges such as early marriage, household responsibilities, and cultural biases. However, recent studies show that educating girls yields immense returns for families and communities.\n\nWhen a girl is educated, she is more likely to delay marriage, have healthier children, and contribute economically to her household. According to UNESCO, each additional year of secondary education can increase a girl's future earnings by up to 20 percent. Furthermore, educated mothers are more likely to educate their own children, creating a cycle of empowerment.\n\nThe Government of Uganda, through Universal Secondary Education (USE), has made strides, yet barriers remain. Distance to schools, lack of sanitary facilities, and safety concerns still prevent many girls from completing education. Community sensitization, provision of scholarships, and mentorship programs have proven effective.\n\nIn conclusion, investing in girl child education is not charity; it is smart economics and social justice. Schools must become safe, inclusive spaces where girls can thrive. As Malala Yousafzai said, 'One child, one teacher, one book, one pen can change the world.'","source":"UNESCO & MOES Uganda","level":"High School","word_count":214,"vocabulary_notes":'{"empowerment":"giving power, authority","cornerstone":"most important part","ubiquitous":"present everywhere"}',"questions":'[{"q":"What are three barriers to girl child education mentioned?","a":"Early marriage, household responsibilities, cultural biases, distance, lack of sanitary facilities"},{"q":"How much can each additional year increase earnings?","a":"Up to 20%"},{"q":"What solutions are suggested?","a":"Community sensitization, scholarships, mentorship, safe inclusive schools"}]',"discussion_notes":"Debate: Should there be special affirmative action for girls? Connect to local school experience."},
]

def get_db_path():
    from pathlib import Path
    base_dir = Path(__file__).parent.parent.parent
    data_dir = base_dir / "data"
    data_dir.mkdir(exist_ok=True)
    return data_dir / "englishboard.db"

def init_db():
    engine = create_engine(f"sqlite:///{get_db_path()}", echo=False)
    Base.metadata.create_all(engine)
    return engine

def get_session_factory():
    engine = init_db()
    Session = sessionmaker(bind=engine)
    return Session

def seed_database(session):
    from .models import GrammarTopic, VocabularyWord, LiteratureWork, WritingTemplate, ReadingPassage, Question
    if session.query(GrammarTopic).count() == 0:
        for g in GRAMMAR_SEED:
            session.add(GrammarTopic(**g))
    if session.query(VocabularyWord).count() == 0:
        for v in VOCAB_SEED:
            session.add(VocabularyWord(**v))
        extra_words = [
            ("abundant","Existing or available in large quantities","abundant = plentiful","B1"),
            ("consequence","Result or effect of an action","As a consequence","B1"),
            ("elaborate","Involving many carefully arranged parts; detailed","elaborate plan","B2"),
            ("persevere","Continue in course of action despite difficulty","persevere through hardships","B2"),
            ("innovative","Featuring new methods; advanced","innovative teaching","B2"),
        ]
        for w,d,e,l in extra_words:
            session.add(VocabularyWord(word=w, definition=d, example_sentences=e, level=l, part_of_speech="adjective" if w!="consequence" and w!="persevere" else "noun" if w=="consequence" else "verb", pronunciation=w, ipa=f"/{w}/", synonyms=w, is_favourite=False))
    if session.query(LiteratureWork).count() == 0:
        for lit in LITERATURE_SEED:
            session.add(LiteratureWork(**lit))
    if session.query(WritingTemplate).count() == 0:
        for wt in WRITING_SEED:
            session.add(WritingTemplate(**wt))
    if session.query(ReadingPassage).count() == 0:
        for rp in READING_SEED:
            session.add(ReadingPassage(**rp))
    if session.query(Question).count() == 0:
        qs = [
            {"type":"Multiple choice","topic":"Tenses","difficulty":"Easy","question_text":"She ___ English for five years.","options":'["has taught","have taught","is teaching","teach"]',"answer":"has taught","explanation":"Present perfect with for + duration","marks":1},
            {"type":"True/False","topic":"Parts of Speech","difficulty":"Easy","question_text":"An adjective describes a verb.","options":'["True","False"]',"answer":"False","explanation":"Adjective describes noun, adverb describes verb","marks":1},
            {"type":"Fill blanks","topic":"Prepositions","difficulty":"Medium","question_text":"The books are ___ the table. (in/on/at)","options":'[]',"answer":"on","explanation":"on surface","marks":1},
            {"type":"Essay questions","topic":"Writing","difficulty":"Hard","question_text":"Write a 300-word argumentative essay on 'Is social media harmful to teenagers?'","options":'[]',"answer":"Sample structure: Introduction...","explanation":"Check PEEL structure","marks":20},
        ]
        for q in qs:
            session.add(Question(**q))
    session.commit()

class DatabaseManager:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.engine = init_db()
            cls._instance.Session = sessionmaker(bind=cls._instance.engine)
            sess = cls._instance.Session()
            try:
                seed_database(sess)
            finally:
                sess.close()
        return cls._instance
    def get_session(self):
        return self.Session()
    def get_engine(self):
        return self.engine

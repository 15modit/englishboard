"""
Basic tests for MODIT EnglishBoard
"""
def test_imports():
    import sys
    from pathlib import Path
    ROOT = Path(__file__).parent.parent
    sys.path.insert(0, str(ROOT))
    from core.database.models import Base
    from core.whiteboard.tools import ToolType
    from core.export.meb_format import MEBFormat
    assert ToolType.PEN is not None
    assert Base is not None

def test_db_init():
    import sys
    from pathlib import Path
    ROOT = Path(__file__).parent.parent
    sys.path.insert(0, str(ROOT))
    from core.database.db_manager import DatabaseManager
    db = DatabaseManager()
    session = db.get_session()
    from core.database.models import GrammarTopic
    count = session.query(GrammarTopic).count()
    assert count >= 5
    session.close()

if __name__ == "__main__":
    test_imports()
    test_db_init()
    print("All tests passed")

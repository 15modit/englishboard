"""
MEB Format - MODIT EnglishBoard Lesson custom format
ZIP containing JSON manifest + thumbnails
"""
import json, zipfile, os
from pathlib import Path
from datetime import datetime

class MEBFormat:
    @staticmethod
    def save(meb_path, pages_data, metadata):
        """
        pages_data: list of list of dicts (each page items)
        metadata: dict e.g., title, teacher, class, topic
        """
        meb_path = Path(meb_path)
        # create temp json
        manifest = {
            "format_version": "1.0",
            "app": "MODIT EnglishBoard",
            "created_at": datetime.now().isoformat(),
            "metadata": metadata,
            "pages": pages_data
        }
        with zipfile.ZipFile(meb_path, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr("manifest.json", json.dumps(manifest, indent=2))
            # placeholder thumbnail
            z.writestr("thumbnail.txt", "MODIT EnglishBoard")
        return True

    @staticmethod
    def load(meb_path):
        meb_path = Path(meb_path)
        with zipfile.ZipFile(meb_path, 'r') as z:
            manifest_bytes = z.read("manifest.json")
            manifest = json.loads(manifest_bytes.decode('utf-8'))
            return manifest.get("pages", []), manifest.get("metadata", {})

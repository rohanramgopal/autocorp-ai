import json
from pathlib import Path
from backend.config import REPORT_DIR


class FileTool:
    def save_json(self, filename: str, data: dict):
        path = REPORT_DIR / filename
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return str(path)

    def save_text(self, filename: str, content: str):
        path = REPORT_DIR / filename
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

        return str(path)

import json
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path(__file__).with_name("history.json")


class ContentHistory:
    def __init__(self, path=HISTORY_FILE):
        self.path = path
        self.items = []

    def add(self, content_type, topic, output):
        self.items.append({
            "type": content_type,
            "topic": topic,
            "output": output,
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        })

    def load(self):
        if not self.path.exists():
            return
        try:
            self.items = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            # keep the damaged file instead of overwriting it
            self.path.replace(self.path.with_suffix(".broken.json"))
            print("history.json was unreadable, so it was renamed to history.broken.json")

    def save(self):
        text = json.dumps(self.items, indent=2, ensure_ascii=False)
        self.path.write_text(text, encoding="utf-8")

    def show(self, last=5):
        if not self.items:
            print("No history yet.")
        for item in self.items[-last:]:
            print(f"\n[{item['timestamp']}] {item['type']}: {item['topic']}\n{item['output']}")
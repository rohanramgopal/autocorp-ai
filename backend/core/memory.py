from backend.core.database import SessionLocal, MemoryItem


class MemoryManager:
    def save(self, key: str, value: str):
        db = SessionLocal()
        item = MemoryItem(key=key, value=value)
        db.add(item)
        db.commit()
        db.refresh(item)
        db.close()
        return item

    def get_all(self):
        db = SessionLocal()
        items = db.query(MemoryItem).order_by(MemoryItem.created_at.desc()).all()
        db.close()
        return items

    def search(self, keyword: str):
        db = SessionLocal()
        items = db.query(MemoryItem).filter(
            MemoryItem.value.contains(keyword)
        ).all()
        db.close()
        return items

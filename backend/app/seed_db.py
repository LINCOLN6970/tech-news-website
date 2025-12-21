from .db import SessionLocal
from .models import News
from .mock_data import MOCK_NEWS

def seed():
    db = SessionLocal()
    try:
        # 清空旧数据
        db.query(News).delete()

        for item in MOCK_NEWS:
            n = News(
                id=item["id"],
                title=item["title"],
                summary=item["summary"],
                category=item["category"],
                image_url=item["image_url"],
                read_minutes=item["read_minutes"],
                source=item["source"],
                published_at=item["published_at"].replace(tzinfo=None),
            )
            db.add(n)

        db.commit()
        print(f"✅ Seeded {len(MOCK_NEWS)} news into DB.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()


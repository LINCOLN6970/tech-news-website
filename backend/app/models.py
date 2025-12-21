from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime

# ✅ Base 必须先定义
class Base(DeclarativeBase):
    pass

class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    summary = Column(Text, nullable=False)
    content = Column(Text, nullable=True)  # ✅ 新增全文字段
    category = Column(String, nullable=False)
    image_url = Column(String, nullable=False)
    read_minutes = Column(Integer, default=5)
    source = Column(String, default="Tech News")
    published_at = Column(DateTime, default=datetime.utcnow)
    url = Column(String, nullable=True)

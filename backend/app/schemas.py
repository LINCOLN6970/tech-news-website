from pydantic import BaseModel, HttpUrl
from datetime import datetime

class NewsOut(BaseModel):
    id: int
    title: str
    summary: str
    category: str
    image_url: HttpUrl
    read_minutes: int
    source: str
    published_at: datetime
    url: HttpUrl | None = None   # ✅ 新增这一行

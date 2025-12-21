from fastapi import FastAPI, Query, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from sqlalchemy.orm import Session
from .schemas import NewsOut
from .db import SessionLocal
from .models import News
from .crawler import crawl_article

app = FastAPI(title="Tech News API", version="0.1.0")

# 先放开 CORS 方便你前端本地调试；上线时再收紧域名
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据库依赖
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/fetch-news")
def fetch_news_from_api():
    """从 RapidAPI 抓取新闻并存储到数据库"""
    try:
        from .fetch_news import fetch_and_store_news
        fetch_and_store_news()
        return {"status": "success", "message": "新闻抓取完成"}
    except Exception as e:
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"抓取失败: {str(e)}")

@app.get("/api/news/{news_id}", response_model=NewsOut)
def get_news(news_id: int, db: Session = Depends(get_db)):
    news = db.query(News).filter(News.id == news_id).first()
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    
    # ✅ 如果没有 content，就调用爬虫
    if not news.content and news.url:
        print(f"🕷️  正在爬取文章内容: {news.url}")
        content = crawl_article(news.url)
        if content:
            news.content = content
            db.commit()
            db.refresh(news)
            print(f"✅ 内容已保存，长度: {len(content)} 字符")
        else:
            print(f"⚠️  未能获取内容")
    
    return {
        "id": news.id,
        "title": news.title,
        "summary": news.summary,
        "content": news.content,
        "category": news.category,
        "image_url": news.image_url,
        "read_minutes": news.read_minutes,
        "source": news.source,
        "published_at": news.published_at,
        "url": news.url,
    }

@app.get("/api/news", response_model=List[NewsOut])
def list_news(
    category: Optional[str] = Query(default=None, description="按分类过滤，如 AI/科技/商业"),
    q: Optional[str] = Query(default=None, description="关键词搜索（title/summary）"),
    db: Session = Depends(get_db),
):
    query = db.query(News)

    if category:
        query = query.filter(News.category.ilike(category))

    if q:
        like = f"%{q}%"
        query = query.filter((News.title.ilike(like)) | (News.summary.ilike(like)))

    items = query.order_by(News.published_at.desc()).all()

    return [
        {
            "id": n.id,
            "title": n.title,
            "summary": n.summary,
            "category": n.category,
            "image_url": n.image_url,
            "read_minutes": n.read_minutes,
            "source": n.source,
            "published_at": n.published_at,
            "url": n.url,
        }
        for n in items
    ]


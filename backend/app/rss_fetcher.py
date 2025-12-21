import feedparser
import ssl
from datetime import datetime
from bs4 import BeautifulSoup
from .db import SessionLocal
from .models import News

# 修复 macOS SSL 证书问题
if hasattr(ssl, '_create_unverified_context'):
    ssl._create_default_https_context = ssl._create_unverified_context

RSS_SOURCES = [
    ("The Verge", "https://www.theverge.com/rss/index.xml"),
    ("TechCrunch", "https://techcrunch.com/feed/"),
    ("Wired", "https://www.wired.com/feed/rss"),
]

def clean_html(raw_html: str) -> str:
    """清理 HTML 标签，提取纯文本"""
    soup = BeautifulSoup(raw_html, "html.parser")
    return soup.get_text().strip()

def fetch_and_store_news():
    """从 RSS 源抓取新闻并存入数据库"""
    db = SessionLocal()
    try:
        total_added = 0
        for source_name, url in RSS_SOURCES:
            print(f"📡 正在抓取 {source_name}...")
            try:
                feed = feedparser.parse(url)
                
                if feed.bozo:
                    print(f"⚠️  {source_name} RSS 解析失败: {feed.bozo_exception}")
                    continue

                for entry in feed.entries[:10]:  # 每个源取前 10 条
                    title = entry.get("title", "")
                    link = entry.get("link", "")
                    summary = entry.get("summary", "")

                    if not title or not link:
                        continue

                    published = entry.get("published_parsed")
                    published_at = datetime(*published[:6]) if published else datetime.utcnow()

                    summary_text = clean_html(summary)[:200] if summary else ""

                    # ✅ 去重：同一个标题不重复入库
                    exists = db.query(News).filter(News.title == title).first()
                    if exists:
                        continue

                    # 尝试获取图片
                    image_url = "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&h=500&fit=crop"
                    if hasattr(entry, 'media_content') and entry.media_content:
                        image_url = entry.media_content[0].get('url', image_url)
                    elif hasattr(entry, 'media_thumbnail') and entry.media_thumbnail:
                        image_url = entry.media_thumbnail[0].get('url', image_url)

                    news = News(
                        title=title,
                        summary=summary_text,
                        category="Tech",
                        image_url=image_url,
                        read_minutes=5,
                        source=source_name,
                        published_at=published_at,
                        url=link
                    )

                    db.add(news)
                    total_added += 1
                    print(f"  ✅ 添加: {title[:50]}...")

            except Exception as e:
                print(f"❌ {source_name} 抓取失败: {e}")
                continue

        db.commit()
        print(f"✅ RSS 新闻已更新，共添加 {total_added} 条新新闻")
    except Exception as e:
        db.rollback()
        print(f"❌ 数据库操作失败: {e}")
    finally:
        db.close()


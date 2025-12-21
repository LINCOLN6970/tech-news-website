"""
从 RapidAPI 抓取新闻并存储到数据库
"""
from .db import SessionLocal
from .models import News
from .rapidapi_client import RapidAPIClient, MAJOR_NEWS_SOURCES
from datetime import datetime
import time

def fetch_and_store_news():
    """从 RapidAPI 抓取新闻并存储到数据库"""
    db = SessionLocal()
    client = RapidAPIClient()
    
    try:
        print("开始从主要新闻网站抓取新闻...")
        print("=" * 50)
        
        all_news_items = []
        
        # 方法1: 优先使用 Tech News Live API（最稳定）
        print("\n📰 方法1: 使用 Tech News Live API 获取科技新闻...")
        try:
            tech_news = client.get_tech_news_live(limit=50)
            print(f"  ✓ 从 Tech News Live API 获取了 {len(tech_news)} 条新闻")
            
            for item in tech_news:
                normalized = client.normalize_news_item(item)
                if normalized:
                    # 尝试从数据中提取来源
                    source = normalized.get("source") or item.get("source") or "Tech News"
                    normalized["source"] = source
                    all_news_items.append(normalized)
            
            print(f"  ✓ 成功格式化 {len([n for n in all_news_items if n])} 条新闻")
            time.sleep(1)
        except Exception as e:
            print(f"  ✗ Tech News Live API 失败: {e}")
        
        # 方法2: 尝试从特定来源获取（如果 API 可用）
        if len(all_news_items) < 20:
            print("\n📰 方法2: 尝试从特定来源获取新闻...")
            test_sources = ["Gizmodo", "TechCrunch", "The Verge"]
            
            for source in test_sources:
                print(f"  正在尝试从 {source} 获取...")
                try:
                    news_list = client.get_news_by_source_name(source)
                    if news_list:
                        print(f"    ✓ 从 {source} 获取了 {len(news_list)} 条新闻")
                        for item in news_list:
                            normalized = client.normalize_news_item(item)
                            if normalized:
                                normalized["source"] = source
                                all_news_items.append(normalized)
                        time.sleep(1)
                    else:
                        print(f"    ⚠️  {source} 暂无数据")
                except Exception as e:
                    print(f"    ✗ {source} 失败: {str(e)[:50]}")
                    continue
        
        # 如果没有获取到足够的数据，尝试获取通用科技新闻
        if len(all_news_items) < 20:
            print("\n补充获取通用科技新闻...")
            try:
                tech_news = client.get_tech_news_live(limit=50)
                print(f"从 Tech News Live API 获取了 {len(tech_news)} 条新闻")
                for item in tech_news:
                    normalized = client.normalize_news_item(item)
                    if normalized:
                        all_news_items.append(normalized)
            except Exception as e:
                print(f"获取通用科技新闻失败: {e}")
        
        # 如果还是不够，使用搜索 API 搜索科技关键词
        if len(all_news_items) < 10:
            print("\n使用搜索 API 补充数据...")
            keywords = ["technology", "AI", "tech news", "innovation"]
            for keyword in keywords:
                try:
                    news_list = client.search_news(query=keyword, limit=10)
                    for item in news_list:
                        normalized = client.normalize_news_item(item)
                        if normalized:
                            all_news_items.append(normalized)
                    time.sleep(1)  # 避免请求过快
                except Exception as e:
                    print(f"搜索 {keyword} 失败: {e}")
                    continue
        
        print(f"\n总共获取到 {len(all_news_items)} 条新闻")
        
        # 存储到数据库
        saved_count = 0
        skipped_count = 0
        
        for news_data in all_news_items:
            try:
                # 检查是否已存在（根据标题）
                existing = db.query(News).filter(News.title == news_data["title"]).first()
                if existing:
                    skipped_count += 1
                    continue
                
                # 创建新记录
                news = News(
                    title=news_data["title"],
                    summary=news_data["summary"],
                    category=news_data["category"],
                    image_url=news_data["image_url"],
                    read_minutes=news_data["read_minutes"],
                    source=news_data["source"],
                    published_at=news_data["published_at"].replace(tzinfo=None) if news_data["published_at"].tzinfo else news_data["published_at"],
                )
                
                db.add(news)
                saved_count += 1
                
            except Exception as e:
                print(f"保存新闻失败: {e}")
                continue
        
        db.commit()
        print(f"\n✅ 成功保存 {saved_count} 条新新闻")
        print(f"⏭️  跳过 {skipped_count} 条重复新闻")
        
    except Exception as e:
        print(f"❌ 抓取失败: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fetch_and_store_news()


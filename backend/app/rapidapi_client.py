import requests
from typing import List, Dict, Optional
from datetime import datetime

# RapidAPI 配置
RAPIDAPI_KEY = "f1121966f5mshf0fabe9690b207cp1bd8e5jsn7a7ac9913b4a"

# 主要新闻网站列表（10大科技新闻网站）
MAJOR_NEWS_SOURCES = [
    "TechCrunch",
    "The Verge",
    "Wired",
    "Ars Technica",
    "Engadget",
    "Gizmodo",
    "Mashable",
    "CNET",
    "BBC Technology",
    "The Guardian Technology"
]

class RapidAPIClient:
    def __init__(self, api_key: str = RAPIDAPI_KEY):
        self.api_key = api_key
        self.base_url = "https://real-time-news-data.p.rapidapi.com"
        self.headers = {
            "x-rapidapi-key": self.api_key,
            "x-rapidapi-host": "real-time-news-data.p.rapidapi.com"
        }
    
    def search_news(
        self,
        query: str,
        limit: int = 10,
        country: str = "US",
        lang: str = "en",
        time_published: str = "anytime"
    ) -> List[Dict]:
        """搜索新闻"""
        url = f"{self.base_url}/search"
        params = {
            "query": query,
            "limit": limit,
            "time_published": time_published,
            "country": country,
            "lang": lang
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=10)
            
            # 检查状态码
            if response.status_code == 429:
                print(f"⚠️  搜索 '{query}' 时遇到请求频率限制")
                return []
            elif response.status_code == 403:
                print(f"⚠️  搜索 '{query}' 时权限不足")
                return []
            elif response.status_code != 200:
                print(f"⚠️  搜索 '{query}' 返回错误: {response.status_code}")
                return []
            
            data = response.json()
            
            # 解析返回的数据
            if "data" in data:
                return data["data"]
            elif isinstance(data, list):
                return data
            return []
        except requests.exceptions.Timeout:
            print(f"⚠️  搜索 '{query}' 超时")
            return []
        except Exception as e:
            print(f"⚠️  搜索新闻失败: {e}")
            return []
    
    def get_tech_news_live(self, limit: int = 50) -> List[Dict]:
        """使用 Tech News Live API 获取科技新闻"""
        url = "https://tech-news-live1.p.rapidapi.com/news"
        headers = {
            "x-rapidapi-key": self.api_key,
            "x-rapidapi-host": "tech-news-live1.p.rapidapi.com"
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            
            # 检查状态码
            if response.status_code == 429:
                print("⚠️  API 请求频率限制，请稍后再试")
                return []
            elif response.status_code == 403:
                print("⚠️  API 权限不足，请检查 API Key 或订阅状态")
                return []
            elif response.status_code != 200:
                print(f"⚠️  API 返回错误: {response.status_code}")
                return []
            
            data = response.json()
            
            # 根据实际返回格式调整
            if isinstance(data, list):
                return data[:limit]
            elif "data" in data:
                return data["data"][:limit]
            elif "articles" in data:
                return data["articles"][:limit]
            elif "news" in data:
                return data["news"][:limit]
            return []
        except requests.exceptions.Timeout:
            print("⚠️  请求超时")
            return []
        except Exception as e:
            print(f"⚠️  获取科技新闻失败: {e}")
            return []
    
    def get_news_by_source_name(self, source: str) -> List[Dict]:
        """使用 Tech News API 从特定来源获取新闻"""
        url = f"https://tech-news2.p.rapidapi.com/news/{source}"
        headers = {
            "x-rapidapi-key": self.api_key,
            "x-rapidapi-host": "tech-news2.p.rapidapi.com"
        }
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            if isinstance(data, list):
                return data
            elif "data" in data:
                return data["data"]
            elif "articles" in data:
                return data["articles"]
            return []
        except Exception as e:
            print(f"从 {source} 获取新闻失败: {e}")
            return []
    
    def get_tech_news(self, limit: int = 50) -> List[Dict]:
        """获取科技新闻（优先使用 Tech News Live API）"""
        news = self.get_tech_news_live(limit=limit)
        if not news or len(news) < 10:
            # 如果获取不够，使用搜索 API
            news.extend(self.search_news(query="technology", limit=limit))
        return news[:limit]
    
    def fetch_from_major_sources(self, limit_per_source: int = 5) -> List[Dict]:
        """从主要新闻网站获取新闻"""
        all_news = []
        
        for source in MAJOR_NEWS_SOURCES:
            print(f"正在获取 {source} 的新闻...")
            news = self.get_news_by_source(source, limit=limit_per_source)
            all_news.extend(news)
            # 避免请求过快
            import time
            time.sleep(0.5)
        
        return all_news
    
    def normalize_news_item(self, item: Dict) -> Optional[Dict]:
        """将 RapidAPI 返回的数据格式化为我们的格式"""
        try:
            # RapidAPI 返回的数据结构可能不同，需要根据实际返回调整
            # 这里是一个通用的转换函数
            
            # 尝试不同的字段名
            title = item.get("title") or item.get("headline") or item.get("article_title") or item.get("name", "")
            if not title:
                return None  # 必须有标题
            
            summary = item.get("summary") or item.get("description") or item.get("snippet") or item.get("excerpt", "")
            if not summary:
                summary = title  # 如果没有摘要，使用标题
            
            source = item.get("source") or item.get("source_name") or item.get("publisher") or item.get("author", "Unknown")
            url = item.get("link") or item.get("url") or item.get("article_url") or item.get("webUrl", "")
            
            # 解析日期
            published_at = item.get("published_date") or item.get("pubDate") or item.get("date") or item.get("publishedAt") or item.get("published")
            try:
                if isinstance(published_at, str):
                    from dateutil import parser
                    published_at = parser.parse(published_at)
                elif isinstance(published_at, (int, float)):
                    # 可能是时间戳
                    published_at = datetime.fromtimestamp(published_at)
                elif not isinstance(published_at, datetime):
                    published_at = datetime.utcnow()
            except:
                published_at = datetime.utcnow()
            
            # 获取图片
            image_url = item.get("image_url") or item.get("thumbnail") or item.get("image") or item.get("urlToImage") or item.get("imageUrl", "")
            if not image_url or image_url == "null":
                image_url = "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800&h=500&fit=crop"
            
            # 估算阅读时间（根据摘要长度）
            read_minutes = max(3, len(summary) // 200)
            
            # 确定分类
            category = "科技"  # 默认分类
            title_lower = title.lower()
            summary_lower = summary.lower()
            
            if any(word in title_lower or word in summary_lower for word in ["ai", "artificial intelligence", "machine learning", "neural", "deep learning"]):
                category = "AI"
            elif any(word in title_lower or word in summary_lower for word in ["business", "startup", "company", "market", "investment"]):
                category = "商业"
            
            return {
                "title": title,
                "summary": summary[:500] if len(summary) > 500 else summary,  # 限制摘要长度
                "category": category,
                "image_url": image_url,
                "read_minutes": read_minutes,
                "source": source,
                "published_at": published_at,
                "original_url": url
            }
        except Exception as e:
            print(f"格式化新闻项失败: {e}, 数据: {item}")
            return None


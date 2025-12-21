import requests
from bs4 import BeautifulSoup

def crawl_article(url: str) -> str:
    """爬取文章全文内容"""
    try:
        r = requests.get(url, timeout=10, headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        })
        r.raise_for_status()

        soup = BeautifulSoup(r.text, "html.parser")

        # ✅ 通用抽取：先找 article 标签，再找 p
        article = soup.find("article")
        if not article:
            # 尝试其他常见容器
            article = soup.find("main") or soup.find("div", class_=lambda x: x and ("article" in x.lower() or "content" in x.lower()))
        
        if not article:
            return ""

        ps = article.find_all("p")
        content = "\n".join([p.get_text(strip=True) for p in ps if p.get_text(strip=True)])
        return content[:5000]  # 防止太长
    except Exception as e:
        print(f"⚠️ 爬取失败 {url}: {e}")
        return ""


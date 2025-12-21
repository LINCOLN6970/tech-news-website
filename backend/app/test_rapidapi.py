"""
测试 RapidAPI 连接
"""
from .rapidapi_client import RapidAPIClient

def test_apis():
    """测试各个 API 端点"""
    client = RapidAPIClient()
    
    print("=" * 60)
    print("测试 RapidAPI 连接")
    print("=" * 60)
    
    # 测试1: Tech News Live API
    print("\n1. 测试 Tech News Live API...")
    try:
        news = client.get_tech_news_live(limit=5)
        print(f"   ✓ 成功获取 {len(news)} 条新闻")
        if news:
            print(f"   示例: {news[0].get('title', 'N/A')[:50]}")
    except Exception as e:
        print(f"   ✗ 失败: {e}")
    
    # 测试2: 搜索 API
    print("\n2. 测试搜索 API...")
    try:
        news = client.search_news(query="technology", limit=3)
        print(f"   ✓ 成功获取 {len(news)} 条新闻")
        if news:
            print(f"   示例: {news[0].get('title', 'N/A')[:50]}")
    except Exception as e:
        print(f"   ✗ 失败: {e}")
    
    # 测试3: 特定来源
    print("\n3. 测试特定来源 API (Gizmodo)...")
    try:
        news = client.get_news_by_source_name("Gizmodo")
        print(f"   ✓ 成功获取 {len(news)} 条新闻")
        if news:
            print(f"   示例: {news[0].get('title', 'N/A')[:50]}")
    except Exception as e:
        print(f"   ✗ 失败: {e}")
    
    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)

if __name__ == "__main__":
    test_apis()


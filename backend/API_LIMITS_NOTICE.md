# API 限制说明

## 当前状态

RapidAPI 的某些端点可能遇到以下限制：

1. **403 Forbidden** - 需要订阅或权限不足
2. **429 Too Many Requests** - 请求频率限制

## 解决方案

### 方案1：使用 Tech News Live API（推荐）

这个 API 通常更稳定，限制较少：

```python
# 在 fetch_news.py 中已经优先使用
tech_news = client.get_tech_news_live(limit=50)
```

### 方案2：升级 RapidAPI 订阅

如果遇到频繁的 403/429 错误，可能需要：
1. 登录 RapidAPI 账户
2. 升级订阅计划
3. 检查 API 使用配额

### 方案3：添加延迟和重试

代码已经包含了：
- 请求之间的延迟（time.sleep）
- 错误处理
- 备用数据源

### 方案4：使用其他新闻 API

可以考虑：
- NewsAPI
- Guardian API
- NYTimes API

## 当前实现

系统会：
1. 优先使用 Tech News Live API（最稳定）
2. 尝试从特定来源获取（如果可用）
3. 使用搜索 API 作为补充
4. 自动跳过失败的请求，继续处理其他来源

## 测试建议

1. 先测试 Tech News Live API：
   ```bash
   curl -X GET "https://tech-news-live1.p.rapidapi.com/news" \
     -H "x-rapidapi-key: YOUR_KEY" \
     -H "x-rapidapi-host: tech-news-live1.p.rapidapi.com"
   ```

2. 如果成功，再运行完整抓取：
   ```bash
   python -m app.fetch_news
   ```


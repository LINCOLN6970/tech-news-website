# RapidAPI 配置指南

## 当前问题

API 可能遇到权限或频率限制。请按以下步骤检查和配置。

## 步骤1：检查 API Key

1. 登录 RapidAPI: https://rapidapi.com
2. 检查你的 API Key 是否正确
3. 确认订阅状态

## 步骤2：更新 API Key

如果 API Key 不正确，请更新：

编辑 `backend/app/rapidapi_client.py`：

```python
RAPIDAPI_KEY = "你的新API Key"
```

## 步骤3：测试连接

运行测试脚本：

```bash
cd backend
source .venv/bin/activate
python -m app.test_rapidapi
```

## 步骤4：运行抓取

如果测试成功，运行完整抓取：

```bash
python -m app.fetch_news
```

或通过 API：

```bash
curl -X POST http://127.0.0.1:8001/api/fetch-news
```

## 备用方案

如果 RapidAPI 不可用，可以：

1. **手动添加数据**：使用 `seed_db.py` 添加更多模拟数据
2. **使用其他 API**：集成 NewsAPI 或其他新闻 API
3. **RSS 抓取**：使用 feedparser 从 RSS 源抓取

## 当前可用的 API 端点

根据你的截图，以下 API 可用：

1. **Real-Time News Data** - 搜索新闻
   - 端点: `https://real-time-news-data.p.rapidapi.com/search`
   
2. **Tech News** - 特定来源
   - 端点: `https://tech-news2.p.rapidapi.com/news/{source}`
   
3. **Tech News Live** - 所有科技新闻
   - 端点: `https://tech-news-live1.p.rapidapi.com/news`

## 注意事项

- 免费计划通常有请求频率限制
- 某些端点可能需要付费订阅
- 建议添加请求延迟避免触发限制


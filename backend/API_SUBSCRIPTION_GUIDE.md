# RapidAPI 订阅指南

## 🔍 当前问题

API 返回错误：`"You are not subscribed to this API."`

这说明你的 API Key 没有订阅相应的 API。

## ✅ 解决方案

### 步骤 1：订阅 API

1. **访问 RapidAPI**
   - 打开：https://rapidapi.com
   - 登录你的账户

2. **搜索并订阅 API**

   根据你的截图，需要订阅以下 API：

   **选项 A：Tech News Live API**
   - 搜索：`tech-news-live1`
   - 或访问：https://rapidapi.com/your-api-provider/api/tech-news-live1
   - 点击 "Subscribe to Test" 或选择订阅计划

   **选项 B：Real-Time News Data API**
   - 搜索：`real-time-news-data`
   - 点击 "Subscribe to Test"

   **选项 C：Tech News API**
   - 搜索：`tech-news2`
   - 点击 "Subscribe to Test"

3. **确认订阅**
   - 选择免费计划（如果有）
   - 或选择付费计划
   - 确认订阅

### 步骤 2：验证订阅

订阅后，运行测试：

```bash
cd backend
source .venv/bin/activate
python -m app.test_rapidapi
```

### 步骤 3：运行抓取

如果测试成功，运行：

```bash
python -m app.fetch_news
```

## 💡 提示

- 免费计划通常有请求限制（如每月 100 次）
- 付费计划有更高的请求限制
- 某些 API 可能只提供付费计划

## 🔄 如果不想订阅

如果不想订阅 RapidAPI，可以：

1. **使用现有的种子数据**
   - 数据库已有 9 条新闻
   - 可以手动添加更多数据

2. **使用其他新闻 API**
   - NewsAPI（免费）
   - Guardian API（免费）
   - RSS 源抓取

3. **手动添加数据**
   - 使用 `seed_db.py` 添加更多模拟数据

## 📝 当前状态

- ✅ 代码已准备好
- ✅ 数据库已配置
- ⚠️ 需要订阅 RapidAPI 才能抓取数据
- ✅ 现有数据可以正常使用


# 新闻抓取指南

## 功能说明

这个系统可以从 RapidAPI 的主要新闻网站抓取新闻数据并存储到数据库中。

## 支持的新闻来源（10大科技新闻网站）

1. TechCrunch
2. The Verge
3. Wired
4. Ars Technica
5. Engadget
6. Gizmodo
7. Mashable
8. CNET
9. BBC Technology
10. The Guardian Technology

## 使用方法

### 方法1：通过 API 端点触发

```bash
curl -X POST http://127.0.0.1:8001/api/fetch-news
```

### 方法2：直接运行脚本

```bash
cd backend
source .venv/bin/activate
python -m app.fetch_news
```

## API 端点

### POST /api/fetch-news

从 RapidAPI 抓取新闻并存储到数据库。

**响应示例：**
```json
{
  "status": "success",
  "message": "新闻抓取完成"
}
```

## 工作流程

1. 从每个主要新闻来源获取新闻
2. 格式化数据以匹配我们的数据库结构
3. 检查是否已存在（避免重复）
4. 保存到数据库

## 注意事项

- API 有请求频率限制，脚本会自动添加延迟
- 重复的新闻（相同标题）会被跳过
- 如果某个来源获取失败，会继续处理其他来源

## 配置

API Key 在 `backend/app/rapidapi_client.py` 中配置：
```python
RAPIDAPI_KEY = "your-api-key-here"
```

## 数据格式

抓取的数据会自动转换为以下格式：
- title: 标题
- summary: 摘要
- category: 分类（AI/科技/商业）
- image_url: 图片URL
- read_minutes: 阅读时间
- source: 来源
- published_at: 发布时间


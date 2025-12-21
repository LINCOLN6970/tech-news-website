# 🚀 后端 API 设置指南

## ✅ 已完成

后端目录结构已创建完成！

```
tech-news-website/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI 应用
│   │   ├── schemas.py       # 数据模型
│   │   └── mock_data.py     # 模拟数据
│   ├── requirements.txt     # 依赖包
│   └── README.md           # 后端说明
├── index.html
├── styles.css
└── script.js
```

## 🎯 下一步：启动后端服务器

### 步骤 1：进入后端目录
```bash
cd backend
```

### 步骤 2：创建虚拟环境
```bash
python3 -m venv .venv
```

### 步骤 3：激活虚拟环境

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 步骤 4：安装依赖
```bash
pip install -r requirements.txt
```

### 步骤 5：启动服务器
```bash
uvicorn app.main:app --reload --port 8000
```

## 📡 测试 API

启动后，访问以下链接：

1. **健康检查**: http://127.0.0.1:8000/health
2. **API 文档**: http://127.0.0.1:8000/docs
3. **获取新闻**: http://127.0.0.1:8000/api/news

## 🔗 API 端点说明

### 获取所有新闻
```
GET http://127.0.0.1:8000/api/news
```

### 按分类过滤
```
GET http://127.0.0.1:8000/api/news?category=AI
GET http://127.0.0.1:8000/api/news?category=科技
GET http://127.0.0.1:8000/api/news?category=商业
```

### 关键词搜索
```
GET http://127.0.0.1:8000/api/news?q=购物
GET http://127.0.0.1:8000/api/news?q=AI
```

### 组合查询
```
GET http://127.0.0.1:8000/api/news?category=商业&q=购物
```

## 🎨 前端连接 API

前端需要修改 `script.js` 来从 API 获取数据，而不是使用硬编码的 HTML。

## 💡 提示

- 使用 `--reload` 参数支持代码热重载
- API 文档会自动生成在 `/docs` 端点
- CORS 已配置，允许前端跨域访问
- 生产环境建议限制 CORS 的允许域名

## 🆘 常见问题

### 问题：端口 8000 已被占用
**解决**：使用其他端口
```bash
uvicorn app.main:app --reload --port 8001
```

### 问题：找不到模块
**解决**：确保已激活虚拟环境并安装依赖
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### 问题：导入错误
**解决**：确保在 `backend` 目录下运行，或使用绝对导入路径


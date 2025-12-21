# Tech News Backend API

FastAPI 后端服务，为 Tech News 网站提供新闻数据 API。

## 🚀 快速开始

### 1. 创建虚拟环境

```bash
cd backend
python3 -m venv .venv
```

### 2. 激活虚拟环境

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动服务器

```bash
uvicorn app.main:app --reload --port 8000
```

## 📡 API 端点

### 健康检查
```
GET http://127.0.0.1:8000/health
```

### 获取新闻列表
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

## 📚 API 文档

启动服务器后，访问：

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 🏗️ 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI 应用入口
│   ├── schemas.py       # Pydantic 数据模型
│   └── mock_data.py     # 模拟数据
├── requirements.txt     # Python 依赖
└── README.md           # 说明文档
```

## 🔧 开发说明

- 使用 FastAPI 框架
- Pydantic 进行数据验证
- CORS 已配置，允许前端跨域访问
- 支持分类过滤和关键词搜索
- 自动生成 API 文档

## 📝 注意事项

- 默认端口：8000
- 使用 `--reload` 参数支持热重载
- 生产环境建议关闭 CORS 的 `allow_origins=["*"]`，改为具体域名


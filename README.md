# Tech News - 科技新闻网站

一个现代化的科技新闻聚合网站，具有响应式设计和动态内容加载功能。

## 🌟 功能特点

- ✅ 响应式设计（支持移动端、平板和桌面）
- ✅ 动态新闻加载（从后端 API 获取）
- ✅ 新闻分类过滤（AI、科技、商业等）
- ✅ 新闻详情模态框
- ✅ 阅读原文功能（跳转到原始新闻网站）
- ✅ 搜索功能
- ✅ 现代化 UI 设计

## 📁 项目结构

```
.
├── index.html          # 主页面
├── styles.css          # 样式文件
├── script.js           # 前端逻辑
├── backend/            # 后端 API
│   ├── app/
│   │   ├── main.py     # FastAPI 应用
│   │   ├── models.py   # 数据库模型
│   │   ├── schemas.py  # API 数据模型
│   │   └── ...
│   └── requirements.txt
└── README.md
```

## 🚀 快速开始

### 前端（本地开发）

1. **使用 Python 服务器**
   ```bash
   python3 -m http.server 8000
   ```
   然后访问：http://localhost:8000

2. **或直接打开**
   - 双击 `index.html` 文件
   - 注意：直接打开时，API 功能可能无法使用（CORS 限制）

### 后端（本地开发）

1. **进入后端目录**
   ```bash
   cd backend
   ```

2. **创建虚拟环境**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   # 或 .venv\Scripts\activate  # Windows
   ```

3. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

4. **初始化数据库**
   ```bash
   python -m app.init_db
   python -m app.seed_db
   ```

5. **启动服务器**
   ```bash
   uvicorn app.main:app --reload --port 8001
   ```

6. **访问 API 文档**
   - Swagger UI: http://127.0.0.1:8001/docs
   - 健康检查: http://127.0.0.1:8001/health

## 🌐 部署

### GitHub Pages（前端）

1. **访问仓库设置**
   ```
   https://github.com/LINCOLN6970/tech-news-website/settings/pages
   ```

2. **配置 Pages**
   - Source: `Deploy from a branch`
   - Branch: `main`
   - Folder: `/ (root)`
   - 点击 `Save`

3. **等待部署完成**（1-2 分钟）

4. **访问网站**
   ```
   https://LINCOLN6970.github.io/tech-news-website/
   ```

### 后端部署

GitHub Pages 只支持静态文件，后端需要单独部署：

**推荐平台：**
- [Railway](https://railway.app) - 免费额度，简单易用
- [Render](https://render.com) - 免费计划
- [Heroku](https://heroku.com) - 需要信用卡

**部署步骤（以 Railway 为例）：**

1. 注册 Railway 账号
2. 创建新项目
3. 连接 GitHub 仓库
4. 选择 `backend` 目录
5. 设置启动命令：`uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. 部署完成

**更新前端 API 地址：**

部署后端后，需要更新 `script.js` 中的 `API_BASE`：

```javascript
const API_BASE = "https://your-backend-url.railway.app";
```

## 📝 注意事项

### 本地开发

- 前端运行在：`http://localhost:8000`
- 后端运行在：`http://127.0.0.1:8001`
- 确保两个服务都在运行

### GitHub Pages 部署

- ⚠️ **重要**：GitHub Pages 只支持静态文件
- 如果后端未部署，前端将无法加载新闻数据
- 可以显示静态页面，但 API 调用会失败

### 数据库

- 默认使用 SQLite（`backend/tech_news.db`）
- 数据库文件已添加到 `.gitignore`，不会提交到 Git
- 部署时需要重新初始化数据库

## 🔧 技术栈

- **前端**：HTML5, CSS3, JavaScript (ES6+)
- **后端**：FastAPI, Python 3.10+
- **数据库**：SQLite
- **ORM**：SQLAlchemy
- **API 文档**：Swagger UI

## 📄 许可证

MIT License

## 👤 作者

LINCOLN6970

## 🔗 链接

- **仓库**：https://github.com/LINCOLN6970/tech-news-website
- **网站**：https://LINCOLN6970.github.io/tech-news-website/（需要启用 GitHub Pages）

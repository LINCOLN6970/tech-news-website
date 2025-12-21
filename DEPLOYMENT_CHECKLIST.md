# 🚀 部署检查清单

## ✅ 已完成

- [x] 代码已推送到 GitHub
- [x] README 已更新
- [x] .gitignore 已配置（排除数据库文件）

## 📋 下一步操作

### 1. 启用 GitHub Pages（前端）

**访问设置页面：**
```
https://github.com/LINCOLN6970/tech-news-website/settings/pages
```

**配置步骤：**
1. Source: 选择 `Deploy from a branch`
2. Branch: 选择 `main`
3. Folder: 选择 `/ (root)`
4. 点击 `Save`

**等待部署：**
- ⏱️ 通常需要 1-2 分钟
- 🔄 可以在 Actions 页面查看进度：https://github.com/LINCOLN6970/tech-news-website/actions

**部署成功后访问：**
```
https://LINCOLN6970.github.io/tech-news-website/
```

---

### 2. 部署后端 API（可选，但推荐）

GitHub Pages 只支持静态文件，后端需要单独部署。

#### 选项 A：Railway（推荐，简单）

1. **注册账号**
   - 访问：https://railway.app
   - 使用 GitHub 账号登录

2. **创建项目**
   - 点击 "New Project"
   - 选择 "Deploy from GitHub repo"
   - 选择 `tech-news-website` 仓库

3. **配置部署**
   - Root Directory: 设置为 `backend`
   - 启动命令：`uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - 环境变量：无需特殊配置（SQLite 会自动创建）

4. **获取后端 URL**
   - 部署完成后，Railway 会提供一个 URL
   - 例如：`https://tech-news-api.railway.app`

5. **更新前端 API 地址**
   - 编辑 `script.js`
   - 将 `API_BASE` 改为你的 Railway URL
   - 提交并推送更改

#### 选项 B：Render

1. 访问：https://render.com
2. 创建新的 Web Service
3. 连接 GitHub 仓库
4. 设置：
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

#### 选项 C：本地运行（仅开发测试）

如果只是本地测试，可以：
1. 在本地运行后端：`uvicorn app.main:app --reload --port 8001`
2. 前端使用本地 API：`http://127.0.0.1:8001`

---

## 🔍 验证部署

### 前端验证

1. **访问网站**
   ```
   https://LINCOLN6970.github.io/tech-news-website/
   ```

2. **检查功能**
   - [ ] 页面正常加载
   - [ ] 样式正确显示
   - [ ] 导航栏正常

3. **检查 API 连接**
   - [ ] 打开浏览器开发者工具（F12）
   - [ ] 查看 Console 标签
   - [ ] 如果后端未部署，会看到 CORS 错误（这是正常的）

### 后端验证

1. **健康检查**
   ```
   https://your-backend-url.railway.app/health
   ```
   应该返回：`{"status":"ok"}`

2. **API 文档**
   ```
   https://your-backend-url.railway.app/docs
   ```
   应该看到 Swagger UI 界面

3. **测试新闻接口**
   ```
   https://your-backend-url.railway.app/api/news
   ```
   应该返回新闻列表 JSON

---

## 📝 常见问题

### Q: GitHub Pages 显示 404？

**A:** 检查：
1. 是否已启用 Pages（Settings → Pages）
2. 是否选择了正确的分支（main）
3. 是否等待了足够的时间（1-2 分钟）
4. 检查 Actions 页面是否有错误

### Q: 前端无法加载新闻？

**A:** 可能原因：
1. 后端未部署（GitHub Pages 只支持静态文件）
2. API 地址配置错误
3. CORS 问题（需要后端配置允许的域名）

### Q: 如何更新网站？

**A:** 
1. 修改代码
2. 提交并推送到 GitHub：`git push origin main`
3. GitHub Pages 会自动重新部署（1-2 分钟）

---

## 🎉 完成！

部署完成后，你可以：
- ✅ 分享网站链接给任何人
- ✅ 在移动设备上访问
- ✅ 持续更新内容

**网站链接：**
```
https://LINCOLN6970.github.io/tech-news-website/
```

**仓库链接：**
```
https://github.com/LINCOLN6970/tech-news-website
```


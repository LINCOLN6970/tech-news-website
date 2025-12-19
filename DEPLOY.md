# 网站部署指南

## 方法1：Netlify Drop（最简单，推荐）⭐

1. 访问：https://app.netlify.com/drop
2. 将整个项目文件夹（包含 index.html, styles.css, script.js）拖到页面上
3. 等待几秒钟，会自动获得一个链接，例如：`https://random-name-123.netlify.app`
4. 将这个链接分享给任何人即可

**优点**：
- 无需注册
- 完全免费
- 几秒钟即可完成
- 链接永久有效（除非你删除）

---

## 方法2：GitHub Pages（适合长期分享）

### 步骤：

1. **创建 GitHub 仓库**
   - 访问 https://github.com
   - 点击右上角 "+" → "New repository"
   - 输入仓库名称（如：tech-news-website）
   - 选择 Public
   - 点击 "Create repository"

2. **上传文件**
   - 在仓库页面点击 "uploading an existing file"
   - 拖拽所有文件（index.html, styles.css, script.js）
   - 点击 "Commit changes"

3. **启用 GitHub Pages**
   - 进入仓库 Settings
   - 左侧菜单找到 "Pages"
   - Source 选择 "main" 分支
   - 点击 Save
   - 等待几分钟，获得链接：`https://你的用户名.github.io/tech-news-website`

---

## 方法3：Vercel（专业部署）

1. 访问：https://vercel.com
2. 使用 GitHub 账号登录
3. 点击 "Add New Project"
4. 导入 GitHub 仓库，或直接拖拽文件夹
5. 自动部署，获得链接

---

## 方法4：直接发送文件

1. 发送 `tech-news-website.zip` 给对方
2. 对方解压后，双击 `index.html` 即可在浏览器中查看

**注意**：这种方式只能本地查看，无法通过链接分享。

---

## 方法5：使用 ngrok（临时公共链接）

如果你想让本地运行的服务器可以被访问：

1. **安装 ngrok**
   ```bash
   # macOS
   brew install ngrok
   
   # 或下载：https://ngrok.com/download
   ```

2. **启动本地服务器**
   ```bash
   python3 -m http.server 8000
   ```

3. **创建公共链接**
   ```bash
   ngrok http 8000
   ```

4. 会获得一个临时链接，例如：`https://abc123.ngrok.io`
   - 这个链接在 ngrok 关闭前有效
   - 免费版链接每次启动都会变化

---

## 推荐方案

- **快速分享**：使用 Netlify Drop（方法1）
- **长期项目**：使用 GitHub Pages（方法2）
- **专业部署**：使用 Vercel（方法3）


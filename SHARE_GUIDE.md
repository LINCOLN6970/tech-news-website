# 分享仓库给队友的指南

## 🎯 快速分享方式

### 方式1：直接分享仓库链接 ⭐ 推荐

**发送这个链接给队友：**
```
https://github.com/LINCOLN6970/tech-news-website
```

队友可以：
- ✅ 在浏览器中查看所有代码
- ✅ 点击 "Code" → "Download ZIP" 下载整个项目
- ✅ Fork 仓库到自己的账号
- ✅ 克隆到本地进行开发

---

### 方式2：分享网站链接（如果启用了 GitHub Pages）

**如果已启用 GitHub Pages，网站地址是：**
```
https://LINCOLN6970.github.io/tech-news-website/
```

这是可以直接在浏览器中访问的网站链接，任何人都可以查看。

**如何启用 GitHub Pages：**
1. 访问：https://github.com/LINCOLN6970/tech-news-website/settings/pages
2. Source 选择 "Deploy from a branch"
3. Branch 选择 "main"，Folder 选择 "/ (root)"
4. 点击 Save
5. 等待 1-2 分钟即可访问

---

### 方式3：添加协作者（让队友可以编辑代码）

如果想让队友也能编辑和推送代码：

1. **访问仓库设置**
   - 打开：https://github.com/LINCOLN6970/tech-news-website/settings/access
   - 或：仓库页面 → Settings → Collaborators

2. **添加协作者**
   - 点击 "Add people"
   - 输入队友的 GitHub 用户名或邮箱
   - 选择权限级别（通常选择 "Write"）
   - 点击 "Add [用户名] to this repository"

3. **队友会收到邀请邮件**
   - 队友需要接受邀请
   - 之后就可以推送代码了

---

### 方式4：让队友克隆仓库到本地

**队友可以运行以下命令：**

```bash
# 克隆仓库
git clone https://github.com/LINCOLN6970/tech-news-website.git

# 进入项目目录
cd tech-news-website

# 在浏览器中打开
open index.html
```

或者使用本地服务器：
```bash
cd tech-news-website
python3 -m http.server 8000
# 然后访问 http://localhost:8000
```

---

## 📋 分享模板（可以直接复制发送）

### 模板1：简单分享
```
嗨，我创建了一个新闻网站项目，你可以在这里查看：

仓库：https://github.com/LINCOLN6970/tech-news-website

可以直接在浏览器中查看代码，或者下载 ZIP 文件。
```

### 模板2：包含网站链接
```
我创建了一个新闻网站，已经部署到 GitHub Pages：

网站链接：https://LINCOLN6970.github.io/tech-news-website/
代码仓库：https://github.com/LINCOLN6970/tech-news-website

可以直接访问网站查看效果，或者查看源代码。
```

### 模板3：协作开发
```
我创建了一个新闻网站项目，想和你一起开发：

仓库：https://github.com/LINCOLN6970/tech-news-website

我已经添加你为协作者，你可以：
1. 克隆仓库：git clone https://github.com/LINCOLN6970/tech-news-website.git
2. 进行修改
3. 推送代码：git push

或者直接在 GitHub 网页上编辑文件。
```

---

## 🔗 有用的链接

- **仓库主页**：https://github.com/LINCOLN6970/tech-news-website
- **网站链接**（如果已启用 Pages）：https://LINCOLN6970.github.io/tech-news-website/
- **添加协作者**：https://github.com/LINCOLN6970/tech-news-website/settings/access
- **Pages 设置**：https://github.com/LINCOLN6970/tech-news-website/settings/pages

---

## 💡 提示

1. **公开仓库**：任何人都可以查看，但只有协作者可以编辑
2. **私有仓库**：需要添加协作者才能查看（需要 GitHub Pro）
3. **GitHub Pages**：免费版只支持公开仓库
4. **下载 ZIP**：队友不需要 Git 也可以下载代码


# GitHub Pages 部署指南

## ✅ 本地准备已完成

你的项目已经：
- ✅ 初始化了 Git 仓库
- ✅ 创建了初始提交
- ✅ 准备好了所有文件

## 📋 接下来的步骤

### 步骤 1：在 GitHub 上创建仓库

1. **访问 GitHub**
   - 打开 https://github.com
   - 登录你的账号（如果没有，先注册）

2. **创建新仓库**
   - 点击右上角的 "+" 号
   - 选择 "New repository"

3. **填写仓库信息**
   - **Repository name**: `tech-news-website`（或你喜欢的名字）
   - **Description**: "Tech News 科技新闻网站"
   - **Visibility**: 选择 **Public**（GitHub Pages 免费版需要公开仓库）
   - ⚠️ **不要**勾选 "Initialize this repository with a README"
   - 点击 "Create repository"

### 步骤 2：连接本地仓库到 GitHub

在终端运行以下命令（将 `你的用户名` 替换为你的 GitHub 用户名）：

```bash
cd /Users/lincoln/Documents/workspace

# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/tech-news-website.git

# 推送代码到 GitHub
git branch -M main
git push -u origin main
```

**或者使用 SSH（如果你配置了 SSH key）：**
```bash
git remote add origin git@github.com:你的用户名/tech-news-website.git
git branch -M main
git push -u origin main
```

### 步骤 3：启用 GitHub Pages

1. **进入仓库设置**
   - 在 GitHub 仓库页面，点击 "Settings"（设置）

2. **找到 Pages 选项**
   - 在左侧菜单中找到 "Pages"（页面）

3. **配置 Pages**
   - **Source**: 选择 "Deploy from a branch"
   - **Branch**: 选择 "main"
   - **Folder**: 选择 "/ (root)"
   - 点击 "Save"（保存）

4. **等待部署**
   - 等待 1-2 分钟
   - 刷新页面，你会看到绿色的提示框，显示你的网站地址

### 步骤 4：访问你的网站

你的网站地址将是：
```
https://你的用户名.github.io/tech-news-website/
```

例如：
```
https://lincoln.github.io/tech-news-website/
```

## 🔄 更新网站

以后如果需要更新网站，只需：

```bash
cd /Users/lincoln/Documents/workspace

# 修改文件后
git add .
git commit -m "更新描述"
git push
```

GitHub Pages 会自动重新部署（通常需要 1-2 分钟）。

## 📝 注意事项

1. **首次部署可能需要几分钟**，请耐心等待
2. **确保仓库是 Public**，否则 GitHub Pages 免费版无法使用
3. **网站地址**：`https://你的用户名.github.io/仓库名/`
4. **自定义域名**：可以在 Pages 设置中添加自己的域名

## 🎉 完成！

部署完成后，你就可以将链接分享给任何人了！

---

## 快速命令参考

```bash
# 查看远程仓库
git remote -v

# 推送更新
git add .
git commit -m "更新内容"
git push

# 查看提交历史
git log
```


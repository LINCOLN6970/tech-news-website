# 问题排查指南

## 当前状态

✅ **已确认正常：**
- HTML 结构正确（articlesGrid 元素存在）
- CSS 文件加载正常
- JavaScript 文件加载正常
- 后端 API 正常工作（测试页面能获取数据）
- 元素选择器正常（控制台测试显示元素存在）

## 可能的问题

### 问题1：JavaScript 执行顺序问题

**症状：** 页面空白，但元素存在

**解决方案：**
1. 打开浏览器控制台（F12）
2. 查看是否有错误信息
3. 检查是否有 "页面加载完成，开始初始化..." 的日志

### 问题2：API 请求失败

**症状：** 看到 "Loading..." 但一直不显示内容

**检查方法：**
在控制台运行：
```javascript
fetch("http://127.0.0.1:8001/api/news")
  .then(r => r.json())
  .then(data => console.log("数据:", data))
  .catch(err => console.error("错误:", err));
```

### 问题3：CORS 问题

**症状：** 控制台显示 CORS 错误

**解决方案：**
后端 CORS 已配置为允许所有来源，如果还有问题，检查后端是否正常运行。

### 问题4：渲染函数问题

**症状：** API 返回数据，但页面不显示

**检查方法：**
在控制台运行：
```javascript
const grid = document.getElementById("articlesGrid");
const testData = [{
  id: 1,
  title: "测试标题",
  summary: "测试摘要",
  category: "测试",
  image_url: "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=800&h=500&fit=crop",
  read_minutes: 5,
  published_at: "2025-12-19T12:00:00Z"
}];

grid.innerHTML = `
  <article class="article-card">
    <div class="article-category">${testData[0].category}</div>
    <h2>${testData[0].title}</h2>
    <p>${testData[0].summary}</p>
  </article>
`;
```

## 快速修复步骤

1. **清除浏览器缓存**
   - 按 `Ctrl+Shift+R` (Windows) 或 `Cmd+Shift+R` (Mac)

2. **检查控制台**
   - 打开开发者工具（F12）
   - 查看 Console 标签
   - 查看是否有红色错误信息

3. **检查网络请求**
   - 打开 Network 标签
   - 刷新页面
   - 查看 `script.js` 和 API 请求是否成功（状态码 200）

4. **手动测试**
   - 在控制台运行上面的测试代码
   - 确认每个步骤是否正常

## 如果还是不行

请提供以下信息：
1. 浏览器控制台的完整错误信息
2. Network 标签中 API 请求的状态
3. 控制台中的所有日志输出


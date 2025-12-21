# 配置 RapidAPI

## 📋 步骤

### 步骤 1：获取 API Key

1. **登录 RapidAPI**
   - 访问：https://rapidapi.com
   - 登录你的账户

2. **查找 API**
   - 搜索 "Real-Time News Data" 或 "Tech News"
   - 找到你需要的 API

3. **订阅 API**
   - 点击 "Subscribe to Test" 或选择订阅计划
   - 确认订阅状态

4. **复制 API Key**
   - 在 API 页面找到你的 API Key
   - 复制完整的 Key

### 步骤 2：更新 API Key

**方法1：直接编辑文件**

编辑 `backend/app/rapidapi_client.py`：

```python
RAPIDAPI_KEY = "你的新API Key"
```

**方法2：使用环境变量（推荐）**

1. 创建 `.env` 文件：
```bash
cd backend
echo "RAPIDAPI_KEY=你的新API Key" > .env
```

2. 修改代码使用环境变量（需要安装 python-dotenv）

### 步骤 3：测试连接

运行测试脚本：

```bash
cd backend
source .venv/bin/activate
python -m app.test_rapidapi
```

如果看到成功消息，说明配置正确。

### 步骤 4：运行抓取

```bash
python -m app.fetch_news
```

或通过 API：

```bash
curl -X POST http://127.0.0.1:8001/api/fetch-news
```

## 🔍 当前 API Key

当前配置的 API Key（前20个字符）：
```
f1121966f5mshf0fabe9...
```

## ⚠️ 常见问题

### 问题1：403 Forbidden
- **原因**：API Key 无效或未订阅
- **解决**：检查 API Key 和订阅状态

### 问题2：429 Too Many Requests
- **原因**：请求频率过高
- **解决**：等待一段时间或升级订阅

### 问题3：API 不可用
- **原因**：API 端点可能已更改
- **解决**：检查 RapidAPI 文档更新端点

## 💡 提示

- 免费计划通常有请求限制
- 建议使用环境变量存储 API Key（更安全）
- 定期检查 API 使用配额


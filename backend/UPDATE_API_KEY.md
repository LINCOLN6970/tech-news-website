# 更新 RapidAPI Key 指南

## 🚀 快速更新

### 方法1：直接编辑（最简单）

1. 打开文件：`backend/app/rapidapi_client.py`
2. 找到第 6 行：
   ```python
   RAPIDAPI_KEY = "f1121966f5mshf0fabe9690b207cp1bd8e5jsn7a7ac9913b4a"
   ```
3. 替换为你的新 API Key：
   ```python
   RAPIDAPI_KEY = "你的新API Key"
   ```
4. 保存文件

### 方法2：使用环境变量（更安全）

1. **安装 python-dotenv**（如果还没安装）：
   ```bash
   pip install python-dotenv
   ```

2. **创建 .env 文件**：
   ```bash
   cd backend
   echo "RAPIDAPI_KEY=你的新API Key" > .env
   ```

3. **修改 rapidapi_client.py**：
   ```python
   import os
   from dotenv import load_dotenv
   
   load_dotenv()
   RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "默认Key")
   ```

## ✅ 验证更新

运行测试脚本：

```bash
cd backend
source .venv/bin/activate
python -m app.test_rapidapi
```

如果看到成功消息，说明配置正确！

## 📝 获取 API Key 的位置

1. 登录 RapidAPI: https://rapidapi.com
2. 进入你的 Dashboard
3. 找到 "Security" 或 "API Keys" 部分
4. 复制你的 API Key

## 🔒 安全提示

- ⚠️ 不要将 API Key 提交到 Git 仓库
- ✅ 使用 `.env` 文件并添加到 `.gitignore`
- ✅ 定期轮换 API Key


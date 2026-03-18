# 🚀 Telegram Web App 部署指南

## 项目已准备就绪！

**项目位置：** `projects/all-weather-webapp/`

**文件结构：**
```
all-weather-webapp/
├── frontend/
│   └── index.html          # 前端界面（Telegram Web App）
├── api/
│   └── app.py              # 后端 API（投资组合优化）
├── vercel.json             # Vercel 配置
├── requirements.txt        # Python 依赖
└── README.md               # 说明文档
```

---

## 📝 部署步骤

### 步骤 1：创建 GitHub 仓库

1. 打开 GitHub: https://github.com/new
2. 仓库名：`all-weather-webapp`
3. 可见性：**Public**（公开）
4. 点击 "Create repository"

---

### 步骤 2：推送代码到 GitHub

```bash
cd C:\Users\28916\.openclaw\workspace\projects\all-weather-webapp

git remote add origin https://github.com/wzwangyc/all-weather-webapp.git
git branch -M main
git push -u origin main
```

---

### 步骤 3：部署到 Vercel

**方法 A：使用 Vercel 官网（推荐）**

1. 访问：https://vercel.com/new
2. 点击 "Continue with GitHub"
3. 导入 `all-weather-webapp` 仓库
4. 点击 "Deploy"
5. 等待部署完成（约 2 分钟）
6. 获取 URL: `https://all-weather-webapp.vercel.app`

**方法 B：使用 Vercel CLI**

```bash
# 安装 Vercel CLI
npm i -g vercel

# 部署
cd all-weather-webapp
vercel --prod
```

---

### 步骤 4：配置 Telegram Bot

1. 打开 Telegram，搜索 `@BotFather`
2. 发送 `/newapp`
3. 选择你的投资学 Bot
4. 输入 Web App URL: `https://all-weather-webapp.vercel.app`
5. 设置按钮名称：`📊 投资组合优化`
6. 设置按钮描述：`马科维茨最优配置`

---

### 步骤 5：测试

1. 打开你的 Telegram Bot
2. 点击菜单按钮 `📊 投资组合优化`
3. 选择股票（至少 2 只）
4. 点击"开始优化"
5. 查看最优配置结果

---

## ⚠️ 注意事项

### 1. API 限制

Vercel Serverless Function 限制：
- 最大执行时间：10 秒
- 最大内存：1024 MB
- 请求体大小：6 MB

**解决方案：**
- 使用缓存（减少 API 调用）
- 限制股票数量（最多 8 只）
- 使用模拟数据（演示模式）

### 2. akshare 网络问题

akshare 有时网络不稳定，建议：
- 添加重试机制
- 使用缓存数据
- 提供模拟数据选项

### 3. Telegram Web App 限制

- 必须使用 HTTPS
- 需要适配移动端
- 主题色跟随 Telegram

---

## 🎯 功能演示

### 界面截图

1. **首页** - 股票选择
2. **加载** - 计算中动画
3. **结果** - 配置饼图 + 性能指标

### 交互流程

```
用户打开 Bot
    ↓
点击"投资组合优化"
    ↓
选择股票池（2-8 只）
    ↓
点击"开始优化"
    ↓
后端计算（马科维茨模型）
    ↓
返回结果（权重 + 指标）
    ↓
显示饼图 + 性能数据
```

---

## 📊 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| **前端** | HTML + JS + Chart.js | 交互式界面 |
| **后端** | Python + Flask | 投资组合优化 |
| **部署** | Vercel | Serverless |
| **数据** | akshare | A 股历史数据 |
| **集成** | Telegram Web App | 内嵌体验 |

---

## 🔗 相关资源

- [Telegram Web App 文档](https://core.telegram.org/bots/webapps)
- [Vercel Python 文档](https://vercel.com/docs/runtimes#official-runtimes/python)
- [马科维茨投资组合理论](https://www.investopedia.com/terms/m/modernportfoliotheory.asp)

---

**部署完成后，用户可以在 Telegram 内直接使用投资组合优化工具！** 🎉

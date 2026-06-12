---
title: n8n - 工作流自动化平台
created: 2026-06-02
tags: [github, automation, workflow, low-code, ai, self-hosted]
source: https://github.com/n8n-io/n8n
stars: 190000+
---

# n8n

## 简介
安全的工作流自动化平台，兼具代码灵活性和无代码速度，原生 AI 能力，400+ 集成。

## 核心功能
- **可视化工作流**: 拖拽式构建自动化流程
- **400+ 集成**: Gmail、Slack、Notion、数据库、API 等
- **AI 原生**: 基于 LangChain 构建 AI Agent 工作流
- **自托管**: 完全控制数据和部署
- **代码支持**: 可在节点中写 JavaScript/Python，安装 npm 包
- **MCP 支持**: 内置 MCP Client/Server

## 技术栈
- 语言：TypeScript
- 运行时：Node.js
- 前端：Vue.js
- 数据库：SQLite / PostgreSQL
- 部署：Docker、npm、Kubernetes
- 许可证：Fair-code (Sustainable Use License)

## 使用方法

```bash
# npx 快速启动（需要 Node.js）
npx n8n

# Docker 部署
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 \
  -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

访问 http://localhost:5678 进入编辑器。

## 最佳实践
1. **模板起步** — 社区有 900+ 现成模板，先找模板再定制
2. **Webhook 触发** — 用 Webhook 而非轮询来触发工作流，更高效
3. **错误处理** — 使用 Error Trigger 节点捕获和处理工作流错误
4. **环境变量** — 敏感信息用环境变量管理，不要硬编码
5. **AI 工作流** — 结合 LangChain 节点构建 RAG 和 Agent 管道
6. **自定义节点** — 对于 400+ 集成未覆盖的服务，可开发自定义节点

## 适用场景
- 业务流程自动化（审批、通知、数据同步）
- AI Agent 工作流（RAG、聊天机器人、文档处理）
- 数据管道（ETL、数据清洗、格式转换）
- DevOps 自动化（CI/CD、监控告警）
- 营销自动化（邮件、社交媒体、CRM 同步）

## 与其他工具对比
- vs Zapier: n8n 可自托管，无执行次数限制，支持代码
- vs Make: n8n 开源，AI 能力更强
- vs Airflow: n8n 更面向业务用户，Airflow 更面向数据工程师

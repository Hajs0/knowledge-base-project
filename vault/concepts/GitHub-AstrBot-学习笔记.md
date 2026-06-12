---
title: AstrBot
created: 2026-05-30
tags: [github, chatbot, multi-platform, llm, agent, mcp]
source: https://github.com/AstrBotDevs/AstrBot
stars: 33399+
---

# AstrBot

## 简介
多平台 AI Agent 聊天机器人框架，集成 QQ、Telegram、Discord 等 IM 平台和多种 LLM，支持插件扩展和 MCP 协议。

## 核心功能
- **多 IM 平台支持** — QQ、Telegram、Discord、微信、飞书等
- **多 LLM 接入** — OpenAI、Gemini、Llama、Claude 等
- **插件系统** — 丰富的插件生态，支持自定义插件开发
- **MCP 协议支持** — 内置 Model Context Protocol
- **可视化管理面板** — Web UI 管理配置和对话
- **Agent 能力** — 支持工具调用、多轮对话、上下文管理
- **Docker 部署** — 一键 Docker 部署

## 技术栈
- 语言：Python 3.10+
- 许可：AGPL-3.0
- 部署：Docker / pip
- 前端：Web 管理面板

## 使用方法
```bash
# Docker 部署
docker run -d --name astrbot \
  -p 6185:6185 \
  -v /path/to/data:/AstrBot/data \
  soulter/astrbot:latest

# pip 安装
pip install astrbot
astrbot
```

管理面板访问：`http://localhost:6185`

## 最佳实践
1. **用 Docker 部署** — 隔离环境，避免依赖冲突
2. **插件化架构** — 通过插件扩展功能，保持核心精简
3. **多平台统一管理** — 一个 bot 实例同时服务多个 IM 平台
4. **MCP 协议集成** — 利用 MCP 扩展 Agent 的工具能力
5. **Web 面板管理** — 非技术人员也能通过 UI 配置和管理

## 适用场景
- 需要同时服务多个 IM 平台的 AI 聊天机器人
- 企业内部 AI 助手（接入飞书/钉钉等）
- 社群运营的智能客服
- 个人 AI 助手（Telegram/QQ bot）
- 快速搭建 LLM 应用的原型

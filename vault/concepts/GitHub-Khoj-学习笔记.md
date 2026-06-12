---
title: Khoj - AI 第二大脑
created: 2026-06-11
tags: [github, ai, knowledge-management, rag, self-hosted, stars]
source: https://github.com/khoj-ai/khoj
stars: 35000+
related: ["GitHub-Mem0-学习笔记", "GitHub-Open-WebUI-学习笔记", "GitHub-Dify-学习笔记"]
---

# Khoj - AI 第二大脑

## 简介
Khoj 是一个开源的个人 AI 应用，号称"AI 第二大脑"，能从互联网和你的文档中获取答案，支持自托管和云服务。

## 核心功能
- **多模型对话**：支持本地和在线 LLM（llama3, qwen, gemma, mistral, gpt, claude, gemini, deepseek）
- **文档问答**：支持图片、PDF、Markdown、Org-mode、Word、Notion 文件的检索和问答
- **多端访问**：浏览器、Obsidian 插件、Emacs、桌面端、手机端、WhatsApp
- **自定义 Agent**：支持创建具有自定义知识、人设、模型和工具的 Agent
- **自动化研究**：自动新闻推送和智能通知
- **语义搜索**：高级语义搜索快速定位相关文档
- **多媒体**：图片生成、语音对话、消息朗读

## 技术栈
- 语言：Python
- 部署：Docker、pip
- AI：支持多种 LLM 提供商
- 搜索：语义搜索 + 传统搜索
- 前端：Web、Obsidian 插件、Emacs 包

## 使用方法
```bash
# Docker 快速部署
docker pull ghcr.io/khoj-ai/khoj:latest
docker compose up -d

# pip 安装
pip install khoj
khoj
```

- 云服务：https://app.khoj.dev
- 自托管文档：https://docs.khoj.dev/get-started/setup

## 最佳实践
1. **从个人到企业**：支持从单设备个人 AI 扩展到云规模企业 AI
2. **隐私优先**：可完全本地运行，数据不离开设备
3. **多模态集成**：不仅支持文本，还支持图片、PDF 等多种格式
4. **Agent 定制**：通过自定义 Agent 适配不同场景需求
5. **Pipali 协作**：推出开源 AI 协作者 Pipali，可在本地计算机运行

## 适用场景
- 个人知识管理：将所有文档导入后进行智能问答
- 研究助手：从大量文档中快速提取信息
- 团队知识共享：企业内部知识库 + AI 问答
- Obsidian/Emacs 用户：无缝集成到现有工作流
- 注重隐私的用户：完全本地部署，数据不出设备

## 与同类项目的区别
- vs Mem0：Khoj 更侧重文档问答和多端访问，Mem0 侧重记忆管理
- vs Open WebUI：Khoj 更侧重知识检索，Open WebUI 更侧重模型对话界面
- vs Dify：Khoj 更偏向个人使用，Dify 更偏向企业级 Agent 平台

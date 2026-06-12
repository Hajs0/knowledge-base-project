---
title: Dify
created: 2026-06-12
tags: [github, agent, workflow, rag, low-code, ai-platform]
source: https://github.com/langgenius/dify
stars: 144868
---

# Dify

## 简介
生产级 Agentic 工作流开发平台，支持低代码/无代码构建 AI 应用。

## 核心功能
- **可视化工作流编排**：拖拽式构建 AI Agent 工作流
- **RAG 引擎**：内置文档检索增强生成能力
- **MCP 支持**：Model Context Protocol 集成
- **多模型接入**：支持 OpenAI、Gemini、GPT-4 等主流模型
- **Agent 框架**：支持多 Agent 协作和自主决策
- **Prompt IDE**：可视化提示词工程工具

## 技术栈
- 语言：TypeScript + Python
- 前端：Next.js
- 后端：Flask (Python)
- 数据库：PostgreSQL + Redis
- 向量数据库：支持多种（Qdrant、Weaviate 等）

## 使用方法
```bash
# Docker 一键部署
git clone https://github.com/langgenius/dify.git
cd dify/docker
docker compose up -d
```
访问 http://localhost/install 完成初始化配置。

## 最佳实践
- **工作流模式**：将复杂任务拆分为可复用的工作流节点
- **知识库管理**：利用内置 RAG 引擎管理私有文档
- **API 优先**：所有功能均可通过 API 调用，便于集成
- **插件生态**：利用 MCP 协议扩展工具能力

## 适用场景
- 企业级 AI 应用快速开发
- 客服/问答机器人搭建
- 文档智能分析与检索
- 多 Agent 协作系统构建
- 非技术人员参与 AI 应用构建

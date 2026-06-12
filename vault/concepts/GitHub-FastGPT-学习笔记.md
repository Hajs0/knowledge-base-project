---
title: FastGPT - AI Agent 构建平台
created: 2026-06-11
tags: [github, ai, agent, rag, workflow, knowledge-base, stars]
source: https://github.com/labring/FastGPT
stars: 28000+
related: ["GitHub-Dify-学习笔记", "GitHub-LangChain-学习笔记", "GitHub-RAGFlow-学习笔记"]
---

# FastGPT - AI Agent 构建平台

## 简介
FastGPT 是一个基于 LLM 的知识库平台，提供开箱即用的数据处理、模型调用能力，通过 Flow 可视化工作流编排实现复杂应用场景。

## 核心功能
- **Flow 可视化编排**：拖拽式工作流编辑器，支持对话工作流和插件工作流
- **知识库管理**：自动数据处理、向量化、检索增强生成（RAG）
- **Agent 模式**：规划型 Agent，支持复杂任务分解和执行
- **双向 MCP**：支持 Model Context Protocol 双向通信
- **应用调试**：知识库单点搜索测试、引用反馈、完整调用链路日志
- **RPA 节点**：内置基础 RPA 能力

## 技术栈
- 语言：TypeScript
- 前端：Next.js
- 后端：Node.js
- 数据库：MongoDB + PostgreSQL
- 向量数据库：内置向量检索
- 部署：Docker Compose、Sealos Cloud

## 使用方法
```bash
# Docker 快速部署
bash <(curl -fsSL https://doc.fastgpt.cn/deploy/install.sh)
docker compose up -d
# 访问 http://localhost:3000，默认账号 root/1234
```

- 云服务：https://fastgpt.io
- 文档：https://doc.fastgpt.io

## 最佳实践
1. **Flow 编排优先**：用可视化 Flow 而非代码来构建复杂 Agent 逻辑
2. **知识库分层**：将知识按主题分库，提高检索精度
3. **引用反馈**：利用对话中的引用修改功能持续优化知识库
4. **链路日志**：通过完整调用链路日志排查问题
5. **Sealos 部署**：生产环境推荐使用 Sealos 一键部署

## 适用场景
- 企业知识库问答系统
- 客服机器人构建
- 内部文档智能检索
- 多步骤复杂任务 Agent
- 需要可视化编排的非技术用户

## 与同类项目的区别
- vs Dify：FastGPT 更侧重知识库场景，Dify 更通用
- vs RAGFlow：FastGPT 有完整的 Flow 编排能力，RAGFlow 更侧重文档解析
- vs LangChain：FastGPT 提供开箱即用的可视化平台，LangChain 是代码框架

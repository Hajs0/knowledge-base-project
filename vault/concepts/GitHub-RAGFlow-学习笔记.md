---
title: RAGFlow
created: 2026-06-05
tags: [github, rag, ai, agent, knowledge-base]
source: https://github.com/infiniflow/ragflow
stars: 81900+
---

# RAGFlow

## 简介
RAGFlow 是领先的开源 RAG（检索增强生成）引擎，融合了前沿 RAG 与 Agent 能力，为 LLM 提供卓越的上下文层。

## 核心功能
- **深度文档解析**：支持 PDF、Word、Excel、PPT、图片等多种格式的智能解析
- **模板化分块**：提供多种文档分块策略（通用、简历、论文、法律等）
- **混合检索**：结合向量检索和全文检索，支持 BM25 + 向量相似度
- **Agent 工作流**：可视化编排 RAG Agent，支持多轮对话和工具调用
- **引用溯源**：回答可追溯到原文具体位置，支持引用高亮
- **多模型支持**：集成 OpenAI、Claude、DeepSeek、Ollama 等多种 LLM

## 技术栈
- 语言：Python（后端）、TypeScript/React（前端）
- 向量数据库：Elasticsearch / Infinity
- 文档解析：DeepDoc（自研 OCR + 布局分析）
- 部署：Docker Compose
- API：RESTful API + Python SDK

## 使用方法
```bash
# Docker 快速部署
git clone https://github.com/infiniflow/ragflow.git
cd ragflow
docker compose -f docker-compose.yml up -d

# 访问 Web UI
# http://localhost:9380

# Python SDK
pip install ragflow-sdk
from ragflow_sdk import RAGFlow
rag = RAGFlow(api_key="your-key", base_url="http://localhost:9380")
```

## 最佳实践
1. **文档预处理很重要**：选择合适的分块模板，不同类型文档用不同策略
2. **混合检索优于单一检索**：BM25 + 向量检索结合效果最佳
3. **知识库按主题划分**：不要把所有文档放一个知识库，按领域/项目分开
4. **利用 Agent 工作流**：复杂查询用 Agent 编排，而非单次 RAG 调用
5. **引用验证**：始终检查引用来源，确保回答有据可查

## 适用场景
- 企业知识库问答系统
- 文档智能分析与摘要
- 法律/医疗/金融专业文档检索
- 多轮对话式知识查询
- 需要高精度引用的 RAG 场景

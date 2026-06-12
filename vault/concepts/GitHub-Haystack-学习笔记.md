---
title: Haystack
created: 2026-05-29
tags: [github, rag, nlp, pipeline, orchestration]
source: https://github.com/deepset-ai/haystack
stars: 25000+
---

# Haystack

## 简介
deepset 开源的 AI 编排框架，专注于构建上下文感知的、生产就绪的 LLM 应用。采用模块化管道设计，支持 RAG、文档搜索、问答等场景。

## 核心功能
- **模块化管道** — 组件可自由组合，构建自定义处理流程
- **多数据源集成** — 支持 30+ 文档存储和向量数据库
- **检索增强生成 (RAG)** — 内置完整的 RAG 管道模板
- **文档处理** — 分块、嵌入、索引一条龙
- **多模型支持** — OpenAI、Anthropic、HuggingFace 等
- **评估框架** — 内置 RAG 评估管道，支持 RAGAS 等指标

## 技术栈
- 语言：Python（也支持 MDX 文档）
- 许可：Apache 2.0
- 设计理念：管道（Pipeline）+ 组件（Component）

## 使用方法
```bash
pip install haystack-ai
```

```python
from haystack import Pipeline, Document
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
from haystack.components.generators import OpenAIGenerator
from haystack.document_stores.in_memory import InMemoryDocumentStore

# 创建文档存储并写入数据
doc_store = InMemoryDocumentStore()
doc_store.write_documents([
    Document(content="Haystack 是一个 AI 编排框架"),
    Document(content="支持 RAG 和文档搜索"),
])

# 构建 RAG 管道
pipe = Pipeline()
pipe.add_component("retriever", InMemoryBM25Retriever(doc_store))
pipe.add_component("generator", OpenAIGenerator(model="gpt-4"))
pipe.connect("retriever", "generator")

# 运行
result = pipe.run({"retriever": {"query": "Haystack 是什么?"}})
```

## 最佳实践
1. **组件化思维** — 每个处理步骤封装为独立组件，便于测试和替换
2. **管道复用** — 将常用流程（如 RAG）封装为可复用管道
3. **评估驱动** — 使用内置评估框架持续衡量 RAG 质量
4. **渐进复杂度** — 从 InMemoryDocumentStore 开始，生产环境切换到 Elasticsearch/Qdrant
5. **连接器模式** — 通过 Haystack 连接器轻松切换 LLM 提供商

## 适用场景
- 企业级 RAG 系统构建
- 文档问答和知识检索
- 多数据源信息整合
- 需要评估和监控的生产级 NLP 应用
- 与现有数据基础设施（Elasticsearch、数据库）集成

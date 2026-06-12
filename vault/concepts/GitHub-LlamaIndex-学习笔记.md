---
title: LlamaIndex
created: 2026-06-12
tags: [github, rag, document-agent, ocr, python]
source: https://github.com/run-llama/llama_index
stars: 50081
---

# LlamaIndex

## 简介
领先的文档 Agent 和 OCR 平台，专注于数据连接和 RAG 应用构建。

## 核心功能
- **数据连接器**：支持 160+ 数据源（PDF、网页、数据库、API 等）
- **文档 Agent**：智能文档解析、OCR 和结构化提取
- **RAG 引擎**：从索引构建到查询的完整 RAG 管道
- **多 Agent 系统**：支持 Agent 编排和工具调用
- **向量索引**：高效的语义检索和知识图谱

## 技术栈
- 语言：Python
- 索引类型：向量索引、树索引、关键词索引、知识图谱索引
- 嵌入：支持 OpenAI、Cohere、本地模型
- 向量存储：支持 20+ 向量数据库

## 使用方法
```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

# 加载文档
documents = SimpleDirectoryReader("./data").load_data()

# 构建索引
index = VectorStoreIndex.from_documents(documents)

# 查询
query_engine = index.as_query_engine()
response = query_engine.query("这个文档的主要内容是什么？")
```

## 最佳实践
- **分块策略**：根据文档类型选择合适的 chunk 大小和重叠
- **混合检索**：结合向量检索和关键词检索提高召回率
- **索引缓存**：复用已构建的索引避免重复计算
- **自定义 Prompt**：根据场景定制查询和摘要提示词

## 适用场景
- 企业知识库问答系统
- 文档智能分析和摘要
- 多源数据统一检索
- 学术论文/报告自动解读

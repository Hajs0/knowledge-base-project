---
title: Pathway - 实时数据处理与 RAG 框架
created: 2026-06-02
tags: [github, rag, etl, stream-processing, realtime, python]
source: https://github.com/pathwaycom/pathway
stars: 63000+
---

# Pathway

## 简介
Python ETL 框架，用于流处理、实时分析、LLM 管道和 RAG，底层由 Rust 引擎驱动。

## 核心功能
- **流式处理**: 同一套代码处理批处理和流数据
- **实时 RAG**: 构建实时更新的 RAG 管道，文档变更自动反映到索引
- **LLM 管道**: 集成 LLM 构建智能数据处理管道
- **增量计算**: 基于 Differential Dataflow 的增量计算引擎
- **多连接器**: 支持 Kafka、文件系统、数据库、S3 等数据源

## 技术栈
- 语言：Python（接口）+ Rust（引擎核心）
- 引擎：Differential Dataflow
- 部署：Docker、Kubernetes
- 许可证：BSL (Business Source License)

## 使用方法

```bash
# 安装
pip install -U pathway
```

```python
import pathway as pw

# 读取流数据
data = pw.io.csv.read("./data/", schema=Schema)

# 处理管道
result = data.filter(data.score > 0.5).select(data.text, data.score)

# 实时 RAG 示例
from pathway.xpacks.llm.vector_store import VectorStoreServer
vserver = VectorStoreServer.from_document_store(docs, embedder=embedder)
vserver.run_server(host="0.0.0.0", port=8000)
```

## 最佳实践
1. **同一代码用于开发和生产** — Pathway 代码在本地开发和生产环境中行为一致
2. **增量计算** — 避免全量重算，只处理变更部分，适合大规模数据
3. **实时 RAG** — 文档增删改自动更新向量索引，无需手动重建
4. **利用 Rust 引擎性能** — 尽管用 Python 编写，实际运行由 Rust 引擎驱动，支持多线程和分布式
5. **Docker 部署** — 生产环境推荐 Docker/K8s 部署

## 适用场景
- 实时 RAG 系统（文档变更自动更新）
- 流式 ETL 管道
- IoT 数据实时分析
- 实时推荐系统
- 需要同时处理批量和流数据的场景

## 与其他工具对比
- vs Apache Spark: Pathway 更轻量，Python 原生，适合中小规模实时场景
- vs Apache Flink: 更易上手，但生态系统较小
- vs LangChain: Pathway 专注于数据管道，LangChain 专注于 Agent 编排

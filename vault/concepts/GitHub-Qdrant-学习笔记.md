---
title: Qdrant
created: 2026-05-29
tags: [github, vector-database, rust, search, embeddings]
source: https://github.com/qdrant/qdrant
stars: 31000+
---

# Qdrant

## 简介
高性能、大规模的向量数据库和向量搜索引擎，专为下一代 AI 应用设计。用 Rust 编写，即使在高负载下也能保持快速可靠。

## 核心功能
- **向量相似性搜索** — 支持精确和近似最近邻搜索
- **丰富的过滤** — 在向量搜索的同时支持元数据过滤（faceted search）
- **Payload 存储** — 向量可携带任意 JSON 元数据
- **混合搜索** — 结合向量搜索和关键词搜索
- **多距离度量** — 支持余弦相似度、欧氏距离、点积等
- **量化压缩** — 标量量化、乘积量化，减少内存占用
- **分布式部署** — 支持水平扩展和集群模式

## 技术栈
- 语言：Rust
- 许可：Apache-2.0
- API：REST/gRPC
- 索引：HNSW（分层可导航小世界图）

## 使用方法
```bash
# Docker 快速启动
docker run -p 6333:6333 qdrant/qdrant

# Python 客户端
pip install qdrant-client
```

```python
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

client = QdrantClient("localhost", port=6333)

# 创建集合
client.create_collection(
    collection_name="my_docs",
    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
)

# 插入向量
client.upsert(
    collection_name="my_docs",
    points=[{"id": 1, "vector": [...], "payload": {"text": "hello"}}]
)

# 搜索
results = client.search(
    collection_name="my_docs",
    query_vector=[...],
    limit=5
)
```

## 最佳实践
1. **选择合适的距离度量** — 归一化向量用余弦相似度，未归一化用欧氏距离
2. **利用 Payload 过滤** — 先过滤再搜索，减少搜索空间
3. **启用量化** — 对大规模数据集使用标量量化节省内存
4. **批量操作** — 使用 upsert 批量插入，避免逐条写入
5. **Agent Skills** — Qdrant 提供现成的 AI 编码助手技能包

## 适用场景
- RAG 系统的向量存储层
- 推荐系统（基于嵌入的相似推荐）
- 语义搜索和知识检索
- 图像/音视频相似性搜索
- 多模态 AI 应用的向量后端

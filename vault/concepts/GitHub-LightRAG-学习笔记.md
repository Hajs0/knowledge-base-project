---
title: LightRAG
created: 2026-06-06
tags: [github, rag, knowledge-graph, ai, python]
source: https://github.com/HKUDS/LightRAG
stars: 36000+
---

# LightRAG - 简单快速的检索增强生成

## 简介
LightRAG 是香港大学团队开发的轻量级 RAG 框架，基于 EMNLP 2025 论文，核心创新是用知识图谱增强 RAG 的检索质量，同时保持实现的简洁性。

## 核心功能
- **知识图谱增强检索**: 自动从文档中提取实体和关系，构建知识图谱
- **双层检索**: Low-level（具体事实）+ High-level（抽象概念）检索
- **多存储后端**: Neo4j、PostgreSQL、MongoDB、OpenSearch、JSON/KV
- **多 LLM 支持**: 角色特定 LLM 配置（EXTRACT/QUERY/KEYWORDS/VLM）
- **多模态处理**: 集成 MinerU/Docling 解析 PDF、图片、表格
- **文档删除与 KG 重建**: 自动维护知识图谱一致性
- **引用溯源**: 返回答案时附带源文档引用
- **RAGAS 评估 + Langfuse 追踪**: 内置评估和可观测性
- **WebUI**: 内置 Web 界面用于插入、查询和可视化知识

## 技术栈
- 语言：Python 3.10+
- 包管理：uv (推荐) / pip
- 向量存储：支持多种后端
- 图数据库：Neo4j / PostgreSQL / MongoDB
- 评估：RAGAS
- 追踪：Langfuse
- 部署：Docker Compose / pip

## 使用方法

### 安装
```bash
# 使用 uv 安装（推荐）
uv tool install "lightrag-hku[api]"

# 或 pip
pip install "lightrag-hku[api]"
```

### 快速使用
```bash
# 克隆并启动
git clone https://github.com/HKUDS/LightRAG.git
cd LightRAG
cp env.example .env  # 配置 LLM 和 Embedding
docker compose up
```

### Python API
```python
from lightrag import LightRAG

rag = LightRAG(working_dir="./data")
rag.insert("你的文档内容...")
answer = rag.query("你的问题")
```

### 文本分块策略
支持 4 种分块策略：
- `Fix`: 固定大小分块
- `Recursive`: 递归分块
- `Vector`: 语义向量分块
- `Paragraph`: 按段落分块

## 最佳实践
1. **知识图谱是核心差异化**: 不只是向量检索，而是构建实体关系图谱
2. **角色分离 LLM**: 不同任务用不同模型（提取用强模型，查询用快模型）
3. **混合查询模式**: 默认使用 Reranker 增强混合查询
4. **离线部署支持**: 提供完整的离线/气隙环境部署方案
5. **渐进式复杂度**: 从简单文档问答到多模态 RAG-Anything

## 适用场景
- 需要复杂实体关系推理的 RAG 系统
- 学术论文/技术文档的知识图谱构建
- 多模态文档处理（PDF、图片、表格）
- 需要精确引用溯源的问答系统
- 大规模数据集的高效检索

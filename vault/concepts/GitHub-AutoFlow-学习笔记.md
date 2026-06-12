---
title: AutoFlow
created: 2026-06-10
tags: [github, knowledge-base, graph-rag, tidb, typescript]
source: https://github.com/pingcap/autoflow
stars: 2790
---

# AutoFlow

## 简介
AutoFlow 是 PingCAP 开源的基于 Graph RAG 的对话式知识库工具，使用 TiDB Serverless 向量存储，支持知识图谱和语义搜索。

## 核心功能
- **Graph RAG**: 结合知识图谱和向量检索的混合 RAG 方案
- **对话式交互**: 自然语言查询知识库
- **TiDB 向量存储**: 使用 TiDB Serverless 的向量搜索能力
- **知识图谱可视化**: 直观展示实体关系
- **文档管理**: 支持多种文档格式导入

## 技术栈
- 语言：TypeScript
- 数据库：TiDB Serverless（向量 + 关系型）
- 前端：Next.js
- 图引擎：知识图谱构建和查询

## 使用方法
```bash
# Docker 部署
git clone https://github.com/pingcap/autoflow.git
cd autoflow
docker compose up -d

# 访问 Web 界面
# http://localhost:3000
```

## 最佳实践
- **Graph + Vector**: 对于需要关系推理的知识，Graph RAG 优于纯向量检索
- **分层索引**: 实体层 + 文档层双索引提高准确率
- **增量更新**: 支持知识库增量更新，无需全量重建
- **多轮上下利**: 利用对话历史优化检索

## 适用场景
- 企业内部知识库
- 技术文档智能问答
- 需要关系推理的复杂查询
- 团队协作知识共享

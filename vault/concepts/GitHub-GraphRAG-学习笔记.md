---
title: GraphRAG (Microsoft)
created: 2026-06-06
tags: [github, rag, knowledge-graph, microsoft, python]
source: https://github.com/microsoft/graphrag
stars: 33000+
---

# GraphRAG - 微软图谱增强 RAG

## 简介
GraphRAG 是微软研究院推出的数据管道和转换套件，利用 LLM 从非结构化文本中提取有意义的结构化数据，通过知识图谱记忆结构增强 LLM 输出。核心论文：[arxiv.org/pdf/2404.16130](https://arxiv.org/pdf/2404.16130)

## 核心功能
- **自动知识图谱构建**: 从非结构化文本自动提取实体和关系
- **图社区检测**: 使用 Leiden 算法对图谱进行社区聚类
- **层次化摘要**: 生成不同粒度的社区摘要
- **两种查询模式**:
  - Global: 全局性问题（需要整个语料库的知识）
  - Local: 局部性问题（需要特定实体的信息）
- **Prompt 调优**: 支持针对特定数据集优化提取 prompt
- **增量索引**: 支持增量更新而非全量重建

## 技术栈
- 语言：Python
- 包名：`graphrag` (PyPI)
- 图算法：Leiden 社区检测
- LLM：支持多种（通过配置）
- 向量存储：可配置

## 使用方法

### 安装
```bash
pip install graphrag
```

### 快速开始
```bash
# 初始化项目
graphrag init --root ./my-project

# 索引数据（将文档放入 input/ 目录）
graphrag index --root ./my-project

# 查询
graphrag query --root ./my-project --method global "你的问题"
graphrag query --root ./my-project --method local "你的问题"
```

### Prompt 调优（强烈推荐）
```bash
# 为你的数据集自动生成优化的 prompt
graphrag prompt-tune --root ./my-project
```

## 最佳实践
1. **⚠️ 成本警告**: 索引过程可能很昂贵（大量 LLM 调用），务必从小数据集开始
2. **Prompt 调优是关键**: 开箱即用效果不一定最佳，必须进行 prompt tuning
3. **区分 Global vs Local 查询**: 选择正确的查询模式对结果质量影响很大
4. **版本迁移注意**: 次版本间需要运行 `graphrag init --force` 更新配置格式
5. **增量索引**: 大数据集使用增量索引避免全量重建

## 与 LightRAG 的对比
| 维度 | GraphRAG | LightRAG |
|------|----------|----------|
| 来源 | 微软研究院 | 香港大学 |
| 复杂度 | 较高，配置多 | 较低，更轻量 |
| 成本 | 索引成本高 | 相对更低 |
| 特色 | 社区检测+层次摘要 | 双层检索+多后端 |
| 适用 | 企业级大规模 | 快速原型+中小规模 |

## 适用场景
- 大规模私有数据的知识发现
- 需要全局理解的复杂问题回答
- 叙事性/报告性文档分析
- 企业级知识图谱构建
- 需要社区层次化摘要的场景

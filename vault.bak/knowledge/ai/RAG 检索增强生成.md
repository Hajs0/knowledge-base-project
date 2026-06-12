---
title: RAG 检索增强生成
created: 2026-05-27
updated: 2026-05-27
tags: [ai, rag, knowledge-base]
---

# RAG 检索增强生成

## 什么是 RAG？

RAG（Retrieval-Augmented Generation，检索增强生成）是一种结合了信息检索和文本生成的技术框架。

## 核心原理

```
用户提问 → 检索相关文档 → 将文档作为上下文 → LLM 生成回答
```

## 主要优势

1. **减少幻觉**：基于真实文档生成回答
2. **知识更新**：无需重新训练模型，更新文档即可
3. **可追溯**：可以查看回答来源

## 常用工具

| 工具 | 类型 | 特点 |
|------|------|------|
| LangChain | 框架 | 生态完善，组件丰富 |
| LlamaIndex | 框架 | 专注数据索引 |
| Chroma | 向量库 | 轻量级，易上手 |
| FAISS | 向量库 | Facebook 出品，性能优秀 |

## 实施步骤

1. **文档加载**：读取 PDF/TXT/Markdown 等格式
2. **文本分割**：将长文档切分为小块
3. **向量化**：使用 Embedding 模型生成向量
4. **存储索引**：存入向量数据库
5. **检索匹配**：根据查询检索相关文档
6. **生成回答**：LLM 基于检索结果生成回答

## 相关链接

- [[AI 基础概念]]
- [[向量数据库简介]]
- [[知识库搭建方案]]

---

*参考来源：[RAG 与知识检索 | 菜鸟教程](https://www.runoob.com/ai-agent/retrieval-augmented-generation.html)*

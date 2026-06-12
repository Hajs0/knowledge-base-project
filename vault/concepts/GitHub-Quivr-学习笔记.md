---
title: Quivr
created: 2026-06-06
tags: [github, rag, ai, knowledge-base, python]
source: https://github.com/QuivrHQ/quivr
stars: 39000+
---

# Quivr - Your Second Brain, Empowered by Generative AI

## 简介
Quivr 是一个"有主见的"(Opinionated) RAG 框架，目标是让开发者专注于产品本身，而非 RAG 的实现细节。核心理念：安装即用，5 行代码创建一个 Brain。

## 核心功能
- **Opinionated RAG**: 预配置的 RAG 流水线，开箱即用，无需手动调参
- **多 LLM 支持**: OpenAI、Anthropic、Mistral、Gemma、Ollama 等
- **多格式文件**: PDF、TXT、Markdown 等，支持自定义 parser
- **Megaparse 集成**: 配合 Megaparse 实现复杂文档解析
- **可定制 Workflow**: 通过 YAML 配置 RAG 流程节点
- **Reranker 支持**: 集成 Cohere 等重排序模型

## 技术栈
- 语言：Python 3.10+
- 核心包：`quivr-core`
- LLM：OpenAI / Anthropic / Mistral / Ollama
- 文档解析：Megaparse
- 重排序：Cerebras / Cohere

## 使用方法

### 30 秒快速上手
```python
from quivr_core import Brain

# 从文件创建 Brain
brain = Brain.from_files(
    name="my_brain",
    file_paths=["document.pdf", "notes.txt"],
)

# 提问
answer = brain.ask("总结文档的核心观点")
print(answer)
```

### YAML Workflow 配置
```yaml
workflow_config:
  name: "standard RAG"
  nodes:
    - name: "START"
      edges: ["filter_history"]
    - name: "filter_history"
      edges: ["rewrite"]
    - name: "rewrite"
      edges: ["retrieve"]
    - name: "retrieve"
      edges: ["generate_rag"]
    - name: "generate_rag"
      edges: ["END"]
  max_history: 10
  reranker_config:
    supplier: "cohere"
    model: "rerank-multilingual-v3.0"
    top_n: 5
```

## 最佳实践
1. **5 行代码哲学**: 最小化开发者认知负担，核心 API 极简
2. **YAML 驱动工作流**: 将 RAG pipeline 声明化，易于调优和复用
3. **模块化设计**: Brain → Workflow → Nodes，层层抽象
4. **Opinionated + 可定制**: 默认配置即最优实践，但允许深度定制

## 适用场景
- 快速构建文档问答系统
- 企业知识库 RAG 应用原型
- 需要多 LLM 切换的场景
- 不想从零搭建 RAG pipeline 的团队

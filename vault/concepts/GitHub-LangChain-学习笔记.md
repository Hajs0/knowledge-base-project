---
title: LangChain
created: 2026-06-10
tags: [github, agent, rag, llm, python, framework]
source: https://github.com/langchain-ai/langchain
stars: 138892
---

# LangChain

## 简介
LangChain 是最流行的 LLM 应用开发框架，提供构建 AI Agent 和 RAG 应用的完整工具链。它将 LLM 与外部数据源、工具和工作流连接起来。

## 核心功能
- **LangChain Core**: 基础抽象层，包含 LangChain Expression Language (LCEL) 用于声明式链式调用
- **LangChain**: 认知架构组件（检索策略、Agent 等）
- **LangGraph**: 构建有状态、多步骤的 Agent 应用，支持循环和分支
- **LangSmith**: 可观测性和评估平台，调试和监控 LLM 应用

## 技术栈
- 语言：Python（也有 JS/TS 版本）
- 框架：支持 OpenAI、Anthropic、Ollama 等主流 LLM 提供商
- 依赖管理：通过 `langchain-core`、`langchain`、`langgraph` 三层包结构

## 使用方法
```bash
pip install langchain langchain-community langchain-openai
```

```python
# 基础 LCEL 链
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

model = ChatOpenAI()
prompt = ChatPromptTemplate.from_template("用一句话解释: {topic}")
chain = prompt | model
result = chain.invoke({"topic": "量子计算"})
```

## 最佳实践
- **使用 LCEL**: 优先使用 `|` 管道操作符构建链，而非继承类
- **LangGraph 优先**: 复杂 Agent 逻辑用 LangGraph，它支持循环和状态管理
- **LangSmith 追踪**: 生产环境务必集成 LangSmith 做可观测性
- **模块化**: 只安装需要的包（langchain-core 最小依赖）

## 适用场景
- RAG（检索增强生成）应用
- 多步推理 Agent
- 文档问答系统
- 与外部 API/数据库交互的 AI 应用

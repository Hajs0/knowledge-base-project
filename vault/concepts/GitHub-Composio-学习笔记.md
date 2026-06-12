---
title: Composio
created: 2026-06-08
tags: [github, ai, agent, tools, integration]
source: https://github.com/ComposioHQ/composio
stars: 28674
---

# Composio

## 简介
Composio 为 AI Agent 提供 1000+ 工具集成，包括工具搜索、上下文管理、认证和沙箱工作台。

## 核心功能
- **1000+ 工具集成**: GitHub, Slack, Gmail, Jira, Salesforce 等
- **工具搜索**: 智能搜索和推荐最合适的工具
- **认证管理**: 统一管理 OAuth、API Key 等认证方式
- **沙箱执行**: 安全的代码执行环境
- **上下文管理**: Agent 上下文的持久化和管理
- **多框架兼容**: 支持 LangChain, CrewAI, AutoGen, OpenAI 等

## 技术栈
- 语言：TypeScript / Python SDK
- 集成：1000+ 第三方 API
- 支持框架：LangChain, CrewAI, AutoGen, OpenAI Agents

## 使用方法
```bash
pip install composio-core
```

```python
from composio import ComposioToolSet

toolset = ComposioToolSet()
tools = toolset.get_tools(actions=["GITHUB_CREATE_ISSUE"])

# 与 LangChain 集成
from composio_langchain import ComposioToolSet
toolset = ComposioToolSet()
tools = toolset.get_tools(actions=["SLACK_SEND_MESSAGE"])
```

## 最佳实践
- 使用工具搜索而非手动配置，自动发现可用工具
- 利用沙箱模式安全测试 Agent 的工具调用
- 配置合适的权限范围，遵循最小权限原则
- 使用 Composio 管理多服务的认证，避免硬编码

## 适用场景
- 构建需要多服务集成的 AI Agent
- 自动化跨平台工作流
- 企业级 Agent 工具管理
- 快速原型开发（无需自己实现 API 集成）

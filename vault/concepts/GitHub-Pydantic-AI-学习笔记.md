---
title: Pydantic AI
created: 2026-05-30
tags: [github, ai-agent, pydantic, llm, type-safe]
source: https://github.com/pydantic/pydantic-ai
stars: 17379+
---

# Pydantic AI

## 简介
Pydantic 团队打造的 AI Agent 框架，用 Python 类型安全的方式构建生产级 LLM 应用，理念类似 FastAPI 之于 Web 开发。

## 核心功能
- **类型安全的 Agent 定义** — 利用 Pydantic 模型做结构化输出校验
- **多模型支持** — OpenAI、Anthropic、Gemini、Groq、Mistral、Cohere 等 100+ 提供商
- **依赖注入** — 类似 FastAPI 的依赖注入系统，方便测试和解耦
- **工具调用** — 类型安全的工具定义，自动校验参数
- **Capabilities 系统** — 可组合的能力模块（Thinking、WebSearch、MCP），复用工具、钩子和指令
- **Human-in-the-loop 工具审批** — 标记特定工具调用需要人工批准后才能执行
- **持久化执行** — 构建能在 API 故障和应用重启后保持进度的 durable Agent
- **Agent2Agent (A2A)** — 内置 Agent 间互操作协议支持
- **Graph 支持** — 用类型提示定义图结构，处理复杂应用中的控制流
- **YAML/JSON Agent 定义** — 通过 Agent Spec 用声明式配置定义 Agent，无需写代码
- **流式结构化输出** — 实时流式传输结构化数据，即时校验
- **日志与监控** — 集成 Pydantic Logfire（OpenTelemetry）做可观测性
- **MCP 支持** — 内置 Model Context Protocol 客户端/服务端
- **UI 事件流** — 支持流式事件通信构建交互式应用

## 技术栈
- 语言：Python 3.9+
- 许可：MIT
- 核心依赖：Pydantic、anyio
- 支持框架：FastAPI、Starlette

## 使用方法
```bash
pip install pydantic-ai
```

```python
from pydantic_ai import Agent

agent = Agent(
    'openai:gpt-4o',
    instructions='Be concise, reply with one sentence.',
)

result = agent.run_sync('Where does "hello world" come from?')
print(result.output)
```

带 Capabilities 的示例：
```python
from pydantic_ai import Agent
from pydantic_ai.capabilities import Thinking, WebSearch

agent = Agent(
    'anthropic:claude-sonnet-4-6',
    instructions='Be concise, reply with one sentence.',
    capabilities=[Thinking(), WebSearch()],
)
```

结构化输出示例：
```python
from pydantic import BaseModel
from pydantic_ai import Agent

class City(BaseModel):
    city: str
    country: str

agent = Agent('openai:gpt-4o', result_type=City)
result = agent.run_sync('Where were the olympics held in 2012?')
print(result.output)  # City(city='London', country='UK')
```

## 最佳实践
1. **用 result_type 做结构化输出** — Pydantic 模型自动校验 LLM 输出，避免解析错误
2. **用依赖注入解耦** — 把数据库连接、配置等通过 deps 传入，便于测试
3. **system_prompt 用函数动态生成** — 可以根据依赖注入的内容动态构建提示词
4. **集成 Logfire 做监控** — 一行代码开启全链路追踪
5. **与 FastAPI 集成** — 天然适合构建 API 服务

## 适用场景
- 需要类型安全的 LLM 应用
- 结构化数据提取（从非结构化文本提取结构化信息）
- 需要严格输出校验的生产环境
- FastAPI/Pydantic 技术栈的团队
- 多模型切换的灵活架构

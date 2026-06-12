---
title: OpenAI Agents SDK
created: 2026-05-30
tags: [github, ai-agent, multi-agent, llm, openai]
source: https://github.com/openai/openai-agents-python
stars: 26745+
---

# OpenAI Agents SDK

## 简介
OpenAI 官方推出的轻量级多 Agent 工作流框架，支持 100+ LLM 提供商，内置 tracing、guardrails 和 handoff 机制。

## 核心功能
- **Agent 定义**：用 instructions、tools、guardrails 配置 LLM Agent
- **Handoffs**：Agent 之间任务委派，支持多 Agent 协作
- **Agents as Tools**：将 Agent 包装为工具供其他 Agent 调用
- **Guardrails**：输入/输出校验的安全检查机制
- **Human in the Loop**：内置人工介入机制
- **Sessions**：自动管理跨 Agent 运行的对话历史
- **Tracing**：内置运行追踪，支持调试和优化
- **Realtime Agents**：支持实时语音 Agent
- **Sandbox Agents**：容器化长时间运行的 Agent

## 技术栈
- 语言：Python（也有 JS/TS 版本）
- 许可：MIT
- 支持：OpenAI Responses/Chat Completions API + 100+ 其他 LLM
- 依赖：Pydantic

## 使用方法
```bash
pip install openai-agents
```

```python
from agents import Agent, Runner

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
)

result = Runner.run_sync(agent, "Write a haiku about recursion.")
print(result.final_output)
```

多 Agent 协作示例：
```python
from agents import Agent, handoff

triage_agent = Agent(
    name="Triage Agent",
    instructions="Determine which agent to hand off to.",
    handoffs=[sales_agent, support_agent],
)
```

## 最佳实践
1. **使用 Handoffs 而非嵌套调用** — Handoff 机制让 Agent 间的任务转移更清晰、可追踪
2. **Guardrails 做输入校验** — 在 Agent 执行前拦截不安全或无效输入
3. **利用 Tracing 调试** — 内置的 tracing UI 可以可视化整个多 Agent 流程
4. **Provider-agnostic 设计** — 不绑定 OpenAI，可切换到其他 LLM 提供商
5. **Sandbox Agents 处理长时间任务** — 对需要长时间运行的任务使用容器化 Agent

## 适用场景
- 多 Agent 协作的复杂工作流
- 需要人工介入的审批流程
- 客服分流（triage → specialized agent）
- 实时语音 Agent 应用
- 需要 tracing 和可观测性的生产环境

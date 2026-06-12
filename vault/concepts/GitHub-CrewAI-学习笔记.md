---
title: CrewAI
created: 2026-06-08
tags: [github, ai, agent, orchestration, multi-agent]
source: https://github.com/crewAIInc/crewAI
stars: 52985
---

# CrewAI

## 简介
CrewAI 是一个多 Agent 编排框架，通过角色扮演的方式让多个 AI Agent 协作完成复杂任务。

## 核心功能
- **Agent 定义**: 为每个 Agent 设定角色（Role）、目标（Goal）、背景（Backstory）
- **Task 编排**: 定义任务并指定执行 Agent，支持顺序/并行执行
- **Tool 集成**: 内置搜索、文件操作等工具，支持自定义工具
- **Crew 管理**: 将 Agent 和 Task 组合成 Crew，统一管理执行流程
- **Flow**: 高级工作流编排，支持条件分支和循环

## 技术栈
- 语言：Python
- 依赖：pydantic, langchain (可选)
- 支持：OpenAI, Anthropic, Ollama 等

## 使用方法
```bash
pip install crewai crewai-tools
```

```python
from crewai import Agent, Task, Crew

researcher = Agent(
    role="研究员",
    goal="深入研究指定主题",
    backstory="你是一位资深技术研究员"
)

writer = Agent(
    role="技术作家",
    goal="将研究结果写成清晰的文章",
    backstory="你是一位专业的技术文档写手"
)

research_task = Task(
    description="研究 RAG 技术的最新进展",
    agent=researcher
)

write_task = Task(
    description="基于研究结果写一篇技术博客",
    agent=writer
)

crew = Crew(agents=[researcher, writer], tasks=[research_task, write_task])
result = crew.kickoff()
```

## 最佳实践
- 为每个 Agent 定义清晰的角色和目标，避免职责重叠
- 使用 delegation 让 Agent 之间互相委托任务
- 配置 memory 以支持长期记忆和上下文保持
- 使用 planning 模式让 Crew 自动规划执行步骤

## 适用场景
- 内容生产流水线（研究→写作→审核）
- 代码审查和开发流程自动化
- 数据分析和报告生成
- 复杂业务流程自动化

---
title: AutoGen
created: 2026-06-10
tags: [github, agent, multi-agent, microsoft, python]
source: https://github.com/microsoft/autogen
stars: 58812
---

# AutoGen

## 简介
AutoGen 是微软开源的多 Agent 编程框架，让多个 AI Agent 协作完成复杂任务，支持对话式和事件驱动两种交互模式。

## 核心功能
- **多 Agent 对话**: 多个 Agent 之间自动对话协作
- **人机协作**: 无缝集成人类参与（Human-in-the-loop）
- **代码执行**: 安全的沙箱代码执行环境
- **可定制**: Agent 行为、对话流程完全可配置
- **AutoGen Studio**: 可视化低代码界面

## 技术栈
- 语言：Python
- 消息协议：支持函数调用、结构化输出
- 沙箱：Docker 容器隔离代码执行

## 使用方法
```python
from autogen import AssistantAgent, UserProxyAgent

# 创建助手 Agent
assistant = AssistantAgent(
    name="assistant",
    llm_config={"model": "gpt-4", "api_key": "..."}
)

# 创建用户代理（可执行代码）
user_proxy = UserProxyAgent(
    name="user_proxy",
    code_execution_config={"work_dir": "coding"}
)

# 开始对话
user_proxy.initiate_chat(
    assistant,
    message="写一个 Python 函数计算斐波那契数列"
)
```

## 最佳实践
- **角色清晰**: 每个 Agent 定义明确的系统提示和职责
- **GroupChat**: 复杂任务使用 GroupChat 管理多 Agent 协作
- **终止条件**: 设置合理的对话终止条件，避免无限循环
- **安全边界**: 代码执行必须在沙箱中，设置超时和资源限制

## 适用场景
- 代码生成和调试
- 多角色协作写作
- 数据分析流水线
- 复杂决策任务（多视角分析）

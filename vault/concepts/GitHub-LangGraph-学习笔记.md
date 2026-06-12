---
title: LangGraph
created: 2026-06-07
tags: [github, ai, agent, stateful, orchestration, python]
source: https://github.com/langchain-ai/langgraph
stars: 34000+
---

# LangGraph

## 简介
LangGraph 是 LangChain 生态中的低层编排框架，专门用于构建有状态、可恢复的 Agent 系统。它通过图结构（节点+边）来建模复杂的 Agent 工作流。

## 核心功能
- **图结构编排**：用节点（Node）和边（Edge）定义 Agent 工作流
- **持久化执行**：Agent 可从失败中恢复，支持长时间运行，自动从断点续执行
- **状态管理**：内置持久化状态，支持检查点和恢复
- **循环和分支**：天然支持条件分支和循环（区别于线性 Chain）
- **人机交互**：在任意节点插入人类审批，支持检查和修改 Agent 状态
- **综合记忆**：短期工作记忆（当前推理）+ 长期持久记忆（跨会话）
- **流式输出**：支持节点级别的流式数据传输
- **Deep Agents 集成**：基于 LangGraph 构建的高级 Agent 包，内置规划、子 Agent、文件系统操作
- **LangSmith 调试**：可视化执行路径、状态转换、运行时指标
- **LangSmith Deployment**：部署和管理长时间运行的有状态 Agent

## 技术栈
- 语言：Python
- 架构：有向图（DAG + 循环）
- 状态：TypedDict + Reducer
- 持久化：SQLite、PostgreSQL（检查点存储）
- 许可证：MIT

## 使用方法

### 定义 Agent 图
```python
# 安装
pip install langgraph

from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
import operator

# 定义状态
class AgentState(TypedDict):
    messages: Annotated[list, operator.add]
    next_step: str

# 定义节点函数
def researcher(state: AgentState):
    result = search_tool.invoke(state["messages"][-1])
    return {"messages": [("researcher", result)]}

def writer(state: AgentState):
    draft = llm.invoke(f"基于以下研究撰写报告：{state['messages'][-1]}")
    return {"messages": [("writer", draft)]}

# 构建图
graph = StateGraph(AgentState)
graph.add_node("researcher", researcher)
graph.add_node("writer", writer)

graph.add_edge(START, "researcher")
graph.add_edge("researcher", "writer")
graph.add_edge("writer", END)

# 编译和运行
app = graph.compile()
result = app.invoke({"messages": [("user", "分析 AI Agent 市场趋势")]})
```

### 带条件分支的 Agent
```python
from langgraph.graph import StateGraph, START, END

def should_continue(state: AgentState):
    last_msg = state["messages"][-1]
    if "需要更多信息" in str(last_msg):
        return "researcher"
    return "writer"

graph = StateGraph(AgentState)
graph.add_node("researcher", researcher)
graph.add_node("writer", writer)

graph.add_edge(START, "researcher")
graph.add_conditional_edges("researcher", should_continue)
graph.add_edge("writer", END)
```

## 最佳实践
1. **状态设计是核心**：用 TypedDict 定义清晰的状态结构
2. **节点职责单一**：每个节点只做一件事（研究/写作/审查/工具调用）
3. **使用检查点**：长时间运行的 Agent 必须启用持久化检查点
4. **条件边实现智能路由**：用条件边替代硬编码的流程控制
5. **人机交互点**：在关键决策节点设置 human_in_the_loop 中断
6. **流式输出**：使用 stream_mode 实时展示 Agent 思考过程

## 适用场景
- 多步骤研究和报告生成 Agent
- 复杂决策工作流（需要循环和分支）
- 人机协作系统（人类审批环节）
- 自动化客服（意图识别→路由→处理→确认）
- 代码生成和审查流水线

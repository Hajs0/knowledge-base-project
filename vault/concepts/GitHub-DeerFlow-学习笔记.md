---
title: DeerFlow
created: 2026-06-08
tags: [github, ai, agent, super-agent, research]
source: https://github.com/bytedance/deer-flow
stars: 70653
---

# DeerFlow

## 简介
DeerFlow 是字节跳动开源的长周期 SuperAgent 框架，能够进行深度研究、代码生成和内容创作。集成了沙箱、记忆、工具、技能和子 Agent 系统。

## 核心功能
- **深度研究**: 自动搜索、阅读、分析和综合多源信息
- **代码生成**: 在安全沙箱中编写和执行代码
- **内容创作**: 生成报告、文档和多媒体内容
- **多 Agent 协作**: 子 Agent 系统，任务分解和并行执行
- **记忆系统**: 支持长期记忆和上下文保持
- **技能系统**: 可扩展的技能模块

## 技术栈
- 后端：Python 3.12+
- 前端：Node.js 22+, Next.js
- Agent 框架：LangGraph
- 搜索：Tavily, Exa
- 代码执行：E2B Sandbox

## 使用方法
```bash
git clone https://github.com/bytedance/deer-flow.git
cd deer-flow
make install  # 安装依赖
make dev      # 启动开发服务器
```

## 最佳实践
- 利用 Skill 系统扩展 Agent 能力
- 配置合适的搜索工具（Tavily/Exa）以获取最新信息
- 使用 Sandbox 执行代码确保安全性
- 通过子 Agent 分解复杂任务提升效率

## 适用场景
- 深度技术研究和竞品分析
- 自动化代码开发和调试
- 长文档和报告生成
- 多步骤复杂任务自动化

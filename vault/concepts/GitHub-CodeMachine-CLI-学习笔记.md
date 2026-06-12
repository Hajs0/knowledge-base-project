---
title: CodeMachine-CLI
created: 2026-06-01
tags: [github, ai, agent, cli, workflow, automation]
source: https://github.com/moazbuilds/CodeMachine-CLI
stars: 2500+
---

# CodeMachine-CLI

## 简介
编排 AI 编码 Agent 的开源工具，将 AI Agent 工作流转化为可重复、可长时间运行的自动化流程。

## 核心功能
- **多 Agent 编排**: 协调多个 AI 编码 Agent 协同工作
- **并行执行**: 多个任务可并行运行
- **持久化工作流**: 长时间运行的工作流不会中断
- **上下文工程**: 精心管理传递给 Agent 的上下文
- **多引擎支持**: Claude Code, Codex, Cursor 等 AI 引擎
- **工作流复用**: 定义一次，反复使用
- **交互/自主模式**: 支持人工审核或全自动执行

## 技术栈
- 语言：TypeScript (98%)
- 运行时：Bun
- 容器：Docker（可观测性）
- 监控：Grafana
- CI/CD：GitHub Actions

## 使用方法
```bash
# 安装
npm i -g codemachine

# 配置 AI Agent
codemachine pair

# 运行工作流
codemachine run my-workflow

# 交互模式
codemachine run my-workflow --interactive
```

## 最佳实践
- **工作流即代码**: 将工作流定义为可版本控制的配置文件
- **上下文精简**: 只传递必要上下文给 Agent，减少幻觉
- **渐进自动化**: 先用交互模式验证，再切换自主模式
- **监控集成**: 用 Grafana 仪表板监控 Agent 执行情况

## 适用场景
- AI 辅助的代码生成和审查管道
- 多 Agent 协作的构建/测试/部署流程
- 重复性编码任务自动化
- 需要长时间运行的 AI 编码项目

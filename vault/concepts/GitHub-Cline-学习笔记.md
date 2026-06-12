---
title: Cline - IDE 和终端中的开源编程代理
created: 2026-06-03
tags: [github, ai, coding-agent, ide, sdk, typescript, multi-agent]
source: https://github.com/cline/cline
stars: 62653
---

# Cline - IDE 和终端中的开源编程代理

## 简介
开源编程代理，可在 IDE 和终端中运行。超越简单助手——能创建文件、执行命令、浏览网页、使用工具，且默认需要人工审批。

## 核心功能
- **CLI 模式** — 终端交互聊天或完全无头模式用于 CI/CD 和脚本
- **看板模式** — Web 任务板并行运行多个代理，每个卡片独立工作树、自动提交、依赖链
- **VS Code 扩展** — 编辑器内 AI 编码助手，支持文件创建、命令执行、Web 浏览
- **JetBrains 插件** — 覆盖 IntelliJ、PyCharm、WebStorm、GoLand 等
- **SDK** — 构建自定义 AI 代理和集成，支持自定义工具、多代理团队
- **跨项目代码编辑** — 理解项目结构和文件关系，监控 linter/compiler 错误并自动修复
- **Plan/Act 模式** — Plan 探索代码库制定策略，Act 执行（可自动审批）
- **规则和技能** — `.clinerules` 文件定义项目规范，技能按需加载特定规则
- **多代理团队** — 协调代理分解任务，分派给专家代理，状态跨会话持久
- **定时代理** — cron 调度运行，自动 PR 摘要、依赖检查、健康报告
- **消息平台连接器** — 从 Telegram、Slack、Discord、Google Chat、WhatsApp、Linear 与代理对话
- **无头 CLI** — 零交互模式 + JSON 输出，适合脚本和自动化

## 技术栈
- 语言：TypeScript/Node.js
- 安装：npm
- IDE 集成：VS Code 扩展、JetBrains 插件
- SDK：`@cline/sdk`（Node.js 编程式 API）
- LLM API：Anthropic、OpenAI、Google、OpenRouter（200+ 模型）、Vercel AI Gateway、AWS Bedrock、Azure/GCP Vertex、Ollama/LM Studio
- 协议：MCP（Model Context Protocol）连接外部工具和服务
- 许可证：Apache 2.0

## 使用方法
```bash
# CLI 安装
npm i -g cline

# 看板模式
npm i -g kanban

# SDK
npm install @cline/sdk

# VS Code 扩展
# 从 VS Code Marketplace 安装 saoudrizwan.claude-dev

# 消息连接器
cline connect telegram -k $BOT_TOKEN
cline connect slack --token $SLACK_TOKEN --signing-secret $SECRET --base-url $URL
```

## 最佳实践
- **人工审批优先** — 默认每次文件编辑和命令执行需审批（可切换自动审批）
- **Plan/Act 分离** — 明确区分探索/规划和执行阶段
- **插件架构** — 通过 SDK 插件扩展工具和生命周期钩子
- **MCP 协议** — 标准化连接外部工具和服务的协议
- **多代理编排** — 协调者 + 专家代理模式，持久化团队状态
- **检查点系统** — 所有变更带检查点，便于撤销/回滚
- **规则驱动行为** — `.clinerules` 文件提供项目特定指导，自动在所有界面生效
- **无头优先设计** — CLI 支持零交互、管道输入输出、JSON 输出

## 适用场景
- VS Code/JetBrains 中的 AI 辅助编码
- CI/CD 管道自动化（无头模式 + JSON 输出）
- 看板上并行运行多个代理处理任务
- 定时自动化（PR 摘要、依赖审计）
- 从消息平台（Slack、Telegram、Discord）与编程代理对话
- 通过 SDK 构建自定义 AI 代理集成
- 多代理团队协调处理复杂功能
- 代码审查自动化（`git diff | cline "Review these changes"`）
- 通过 MCP 服务器和插件构建领域特定工具

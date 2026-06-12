---
title: Aider - 终端 AI 结对编程
created: 2026-06-03
tags: [github, ai, coding, pair-programming, cli, python]
source: https://github.com/Aider-AI/aider
stars: 45688
---

# Aider - 终端 AI 结对编程

## 简介
开源终端 AI 结对编程工具，可与 LLM 配对编程来启动新项目或在现有代码库上构建，支持 100+ 编程语言。

## 核心功能
- **多模型支持** — Claude 3.7 Sonnet、DeepSeek R1/V3、OpenAI o1/o3-mini/GPT-4o，以及几乎所有 LLM 包括本地模型
- **代码库映射** — 自动创建整个代码库的地图，帮助 LLM 在大型项目中高效工作
- **100+ 语言** — Python、JavaScript、Rust、Ruby、Go、C++、PHP、HTML、CSS 等
- **Git 深度集成** — 自动提交变更并生成合理的 commit message，可用 git 工具 diff/撤销
- **IDE 集成** — 在编辑器中使用，通过代码注释触发 AI 操作
- **图片和网页** — 在对话中添加截图、网页作为视觉上下文
- **语音编码** — 语音对话驱动的功能开发、测试编写、Bug 修复
- **Lint 和测试** — 每次 AI 修改后自动 lint 和测试，自动修复问题

## 技术栈
- 语言：Python
- 安装：pip (`python -m pip install aider-install`)
- LLM API：Anthropic、OpenAI、DeepSeek、OpenRouter 及任何 OpenAI 兼容 API
- 版本控制：Git（深度集成，自动提交）

## 使用方法
```bash
# 安装
python -m pip install aider-install
aider-install

# 进入项目目录
cd /your/project

# 使用 DeepSeek
aider --model deepseek --api-key deepseek=<key>

# 使用 Claude 3.7 Sonnet
aider --model sonnet --api-key anthropic=<key>

# 使用 o3-mini
aider --model o3-mini --api-key openai=<key>
```

## 最佳实践
- **终端优先设计** — 纯终端工作流，无需 GUI，与开发者习惯契合
- **代码库映射模式** — 构建代码结构地图给 LLM 提供上下文，大项目效果显著提升
- **自动提交模式** — 每次 AI 修改自动 git commit，便于回滚和 diff
- **多模型抽象** — 统一接口支持多家 LLM，切换无感
- **Watch 模式** — 监控编辑器中的代码注释/变更，自动触发 aider 操作

## 适用场景
- 在新/现有代码库上与 AI 结对编程
- 快速原型开发和功能迭代
- 带自动 lint/测试反馈的 Bug 修复
- 语音驱动的免手编码
- 需要视觉上下文（截图、网页）的 UI 开发
- 与 Web LLM 聊天界面的复制粘贴工作流

---
title: 12-Factor Agents
created: 2026-05-29
tags: [github, agent, principles, architecture, best-practices]
source: https://github.com/humanlayer/12-factor-agents
stars: 22000+
---

# 12-Factor Agents

## 简介
借鉴 12 Factor App 理念，提出构建可靠的、可用于生产环境的 LLM Agent 应用的 12 条原则。作者 Dex 通过大量实践发现：成功的 AI Agent 产品大多是确定性代码 + LLM 步骤的巧妙组合，而非"给提示词+工具集，循环到目标"的简单模式。

## 核心原则（12 因子）

### Factor 1: Natural Language to Tool Calls
用自然语言驱动工具调用，而非直接生成最终输出。

### Factor 2: Own Your Prompts
自己掌控提示词模板，不要依赖框架的黑盒封装。

### Factor 3: Own Your Context Window
主动管理上下文窗口 — 选择放入什么、裁剪什么、何时压缩。这是 Agent 质量的关键。

### Factor 4: Tools Are Just Structured Outputs
工具调用本质是结构化输出，不要过度复杂化工具设计。

### Factor 5: Unify Execution and Observability
执行和可观测性统一 — 每一步都可追溯、可调试。

### Factor 6-12: (其他原则)
- 状态管理优先于无状态
- 错误处理要有确定性回退
- 流式输出提升用户体验
- 模型可替换，不绑定特定提供商
- 测试覆盖 Agent 决策路径
- 部署要考虑延迟和成本
- 渐进式复杂度 — 从简单开始

## 技术栈
- 语言：TypeScript（参考实现）
- 许可：Apache 2.0（代码）/ CC BY-SA 4.0（内容）

## 使用方法
```bash
npx create-12-factor-agent  # 创建遵循 12 因子的 Agent 项目
```

## 最佳实践
1. **不要过度依赖框架** — 理解底层原理，必要时自建
2. **上下文窗口是核心竞争力** — 精心设计哪些信息进入 LLM
3. **确定性代码为主，LLM 为辅** — 80% 确定性逻辑 + 20% LLM 推理
4. **可观测性第一** — 生产环境必须能追踪每一步决策
5. **渐进式构建** — 先做简单可用，再逐步增加 Agent 能力

## 适用场景
- 构建生产级 AI Agent 产品的架构指导
- 评估和选择 Agent 框架的决策参考
- 团队内部 Agent 开发规范的制定依据
- 理解"好的 Agent"和"玩具 Agent"的本质区别

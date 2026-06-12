---
title: MetaGPT
created: 2026-05-29
tags: [github, multi-agent, software-engineering, automation]
source: https://github.com/FoundationAgents/MetaGPT
stars: 68000+
---

# MetaGPT

## 简简介
多 Agent 框架，模拟"第一家 AI 软件公司"。通过定义产品经理、架构师、工程师、QA 等角色的 Agent，让多个 AI 协作完成从需求到代码的完整软件开发流程。

## 核心功能
- **多角色 Agent** — PM、架构师、工程师、QA 等角色分工明确
- **SOP 驱动** — 基于标准作业流程（Standard Operating Procedure）编排 Agent 协作
- **文档驱动** — 先产出 PRD、技术设计文档，再生成代码
- **代码生成** — 从自然语言需求直接生成可运行的完整项目
- **知识共享** — Agent 间通过共享记忆和文档传递信息

## 技术栈
- 语言：Python
- 许可：MIT
- 架构：基于消息传递的多 Agent 系统

## 使用方法
```bash
pip install metagpt

# 一行命令生成完整项目
metagpt "创建一个贪吃蛇游戏"
```

```python
from metagpt.software_company import SoftwareCompany
from metagpt.roles import ProjectManager, Architect, Engineer

company = SoftwareCompany()
await company.run("Build a CLI todo app with SQLite storage")
```

## 最佳实践
1. **角色定义清晰** — 每个 Agent 有明确的职责边界和输出格式
2. **SOP 编排** — 用标准流程而非随意调用来组织 Agent 协作
3. **文档先行** — 让 Agent 先写文档再写代码，提高输出质量
4. **渐进细化** — 从高层需求到细节实现，逐层拆解
5. **人工检查点** — 在关键节点（如 PRD 审核）插入人工确认

## 适用场景
- 快速原型开发 — 从想法到可运行代码
- 学习多 Agent 系统设计模式
- 自动化软件开发流程的探索
- 理解 Agent 协作中的信息流和职责划分

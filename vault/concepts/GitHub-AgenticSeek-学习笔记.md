---
title: AgenticSeek - 100% 本地 Manus AI 替代
created: 2026-06-11
tags: [github, ai, agent, local-ai, privacy, autonomous, stars]
source: https://github.com/Fosowl/agenticSeek
stars: 26000+
related: ["GitHub-CrewAI-学习笔记", "GitHub-MetaGPT-学习笔记", "GitHub-Browser-Use-学习笔记"]
---

# AgenticSeek - 100% 本地 Manus AI 替代

## 简介
AgenticSeek 是一个 100% 本地运行的自主 AI 助手，作为 Manus AI 的开源替代方案，支持语音交互、自主浏览网页、编写代码和任务规划。

## 核心功能
- **完全本地**：所有数据在本地处理，零云端依赖，完全隐私
- **智能网页浏览**：自主搜索、阅读、提取信息、填写表单
- **自主编程**：支持 Python、C、Go、Java 等语言的编写、调试和运行
- **智能 Agent 选择**：自动识别任务类型并选择最合适的 Agent
- **复杂任务规划**：将大任务分解为步骤，多 Agent 协作执行
- **语音交互**：语音输入输出，科幻电影般的交互体验

## 技术栈
- 语言：Python
- AI：本地推理模型（针对本地模型优化）
- 浏览器：自主浏览器自动化
- 语音：语音识别 + 合成
- Agent：多 Agent 协作框架

## 使用方法
```bash
# 克隆
git clone https://github.com/Fosowl/agenticSeek.git
cd agenticSeek

# 安装依赖
pip install -r requirements.txt

# 配置本地模型
# 编辑 config.ini 设置本地 LLM 端点

# 运行
python main.py
```

## 最佳实践
1. **本地模型选择**：选择适合本地推理的模型（如 Qwen、Llama 等）
2. **任务分解**：复杂任务让 AgenticSeek 自动分解，不要一次性给太复杂的指令
3. **Agent 路由**：信任智能 Agent 选择，它会根据任务类型自动分配
4. **隐私场景**：处理敏感数据时优先使用，避免数据泄露
5. **语音交互**：在 hands-free 场景下使用语音模式

## 适用场景
- 隐私敏感的自动化任务
- 本地代码编写和调试
- 自主网页研究和信息收集
- 多步骤复杂任务自动化
- 无法使用云端 AI 的离线环境

## 设计理念
"100% Local Manus AI" — 不需要每月 $200 的 API 费用，所有能力在本地硬件上实现。项目从一个副项目成长为 GitHub Trending 热门项目。

## 与同类项目的区别
- vs Manus AI：AgenticSeek 完全免费本地，Manus 需要云端付费
- vs CrewAI：AgenticSeek 更侧重单机本地运行，CrewAI 侧重多 Agent 编排
- vs Browser Use：AgenticSeek 是完整 Agent 框架，Browser Use 更专注于浏览器自动化
- vs OpenAI Codex：AgenticSeek 使用本地模型，Codex 依赖 OpenAI API

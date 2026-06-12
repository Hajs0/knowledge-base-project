---
title: UI-TARS-desktop
created: 2026-06-08
tags: [github, ai, agent, multimodal, desktop, computer-use]
source: https://github.com/bytedance/UI-TARS-desktop
stars: 36197
---

# UI-TARS-desktop

## 简介
字节跳动开源的多模态 AI Agent 桌面应用，连接前沿 AI 模型和 Agent 基础设施，支持桌面操作自动化。

## 核心功能
- **桌面操作自动化**: AI 直接操作桌面应用（点击、输入、导航）
- **多模态理解**: 通过视觉理解屏幕内容并执行操作
- **多模型支持**: 支持多种视觉语言模型
- **跨平台**: 支持 macOS, Windows, Linux
- **Agent 基础设施**: 内置工具调用、状态管理、错误恢复

## 技术栈
- 语言：TypeScript
- 框架：Electron
- AI 模型：视觉语言模型 (VLM)
- 自动化：屏幕截图 + 坐标定位

## 使用方法
```bash
git clone https://github.com/bytedance/UI-TARS-desktop.git
cd UI-TARS-desktop
npm install
npm run dev
```

## 最佳实践
- 使用清晰的指令描述需要执行的操作
- 配置合适的截图频率以平衡响应速度和资源消耗
- 对关键操作添加确认步骤防止误操作
- 利用 Agent 的记忆能力保持操作上下文

## 适用场景
- 桌面应用自动化测试
- 重复性桌面操作自动化
- RPA（机器人流程自动化）
- 辅助残障人士使用电脑

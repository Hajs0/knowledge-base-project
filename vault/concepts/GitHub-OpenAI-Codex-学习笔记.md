---
title: OpenAI Codex CLI
created: 2026-06-03
tags: [github, ai, coding-agent, cli, rust, openai]
source: https://github.com/openai/codex
stars: 87969
---

# OpenAI Codex CLI

## 简介
OpenAI 官方开源的本地终端编程代理，是 Codex 生态系统的 CLI 组件，可直接在用户机器上执行代码生成和编辑任务。

## 核心功能
- **本地优先执行** — 代码在用户机器上运行，不发送到云端沙箱
- **多模式支持** — CLI、IDE 扩展（VS Code/Cursor/Windsurf）、桌面应用、Web 界面
- **灵活认证** — 支持 ChatGPT 账号登录或 API Key
- **跨平台** — macOS（Apple Silicon + x86）、Linux（x86 + arm64）、Windows
- **IDE 集成** — 与 VS Code、Cursor、Windsurf 无缝集成

## 技术栈
- 语言：Rust（musl-linked 二进制）
- 分发方式：npm (`@openai/codex`)、Homebrew (`codex`)、Shell 安装脚本
- 许可证：Apache-2.0
- 连接 OpenAI 模型 API

## 使用方法
```bash
# Mac/Linux 一键安装
curl -fsSL https://chatgpt.com/codex/install.sh | sh

# npm 安装
npm install -g @openai/codex

# Homebrew 安装
brew install --cask codex

# 启动
codex
```
选择 "Sign in with ChatGPT" 或配置 API Key 即可使用。

## 最佳实践
- **本地优先原则** — 敏感代码不离开本地环境，适合企业场景
- **多分发策略** — 二进制、npm、Homebrew 三种安装方式覆盖不同用户偏好
- **模块化生态** — CLI、IDE、桌面、Web 共享品牌但独立服务，各取所需
- **认证灵活** — ChatGPT SSO 降低门槛，API Key 适合自动化

## 适用场景
- 终端内 AI 辅助编程
- 集成到 VS Code/Cursor 的 AI 编码工作流
- 自动化本地编码任务
- 不想将代码发送到云端沙箱的开发者

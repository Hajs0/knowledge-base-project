---
title: Screenpipe - 全天候屏幕录制 AI 助手
created: 2026-06-11
tags: [github, ai, screen-recording, knowledge-management, privacy, y-combinator, stars]
source: https://github.com/screenpipe/screenpipe
stars: 19000+
related: ["GitHub-Khoj-学习笔记", "GitHub-Mem0-学习笔记"]
---

# Screenpipe - 全天候屏幕录制 AI 助手

## 简介
Screenpipe 是 YC S26 孵化项目，将你的电脑变成一个知道你所见、所说、所听的个人 AI，24/7 录制屏幕和音频，全部本地处理。

## 核心功能
- **24/7 录制**：持续录制屏幕和音频，本地存储
- **AI 搜索**：用自然语言搜索你看过、听过的一切
- **自动化 Agent**：基于你的工作活动生成"管道"（Pipes）自动执行任务
- **PII 保护**：自研 AI PII 模型，9ms 推理速度，超越 Google/Microsoft/OpenAI
- **100% 本地**：数据永远不离开你的设备
- **跨平台**：支持桌面端应用

## 技术栈
- 语言：Rust（核心引擎）
- AI：本地模型 + 可选云端
- 存储：本地数据库
- UI：桌面应用
- PII：自研隐私保护模型

## 使用方法
```bash
# 下载桌面应用
# https://screenpi.pe/onboarding

# 或从源码构建
cargo build --release
```

- 官网：https://screenpi.pe
- Discord：https://discord.gg/screenpipe

## 最佳实践
1. **隐私第一**：PII 模型自动检测并脱敏敏感信息
2. **管道自动化**：创建 Pipes 基于屏幕活动触发自动化任务
3. **语义搜索**：不要记住精确位置，用自然语言描述来搜索
4. **选择性录制**：配置哪些应用/窗口需要录制，避免无关数据
5. **存储管理**：定期清理旧录制数据，管理本地存储空间

## 适用场景
- 工作记录回溯：忘记在哪里看过某个信息？搜索一下
- 会议记录：自动录制并可搜索会议内容
- 研究助手：浏览过的资料自动归档可检索
- 自动化工作流：基于屏幕活动触发 Agent 任务
- 隐私敏感用户：完全本地，数据不出设备

## 设计理念
```
屏幕 + 音频 → 本地存储 → AI 处理
```
核心思路是"被动记录 + 主动检索"，不需要手动保存任何东西，AI 自动理解你的所有活动。

## 与同类项目的区别
- vs Khoj：Screenpipe 是被动录制，Khoj 是主动导入文档
- vs Mem0：Screenpipe 录制原始屏幕/音频，Mem0 管理结构化记忆
- vs 传统截屏工具：Screenpipe 有 AI 语义搜索和自动化能力

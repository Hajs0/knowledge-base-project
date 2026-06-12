---
title: Open WebUI - 自托管 AI 界面
created: 2026-06-02
tags: [github, llm, ui, self-hosted, ollama, rag]
source: https://github.com/open-webui/open-webui
stars: 139000+
---

# Open WebUI

## 简介
可扩展、功能丰富、用户友好的自托管 AI 平台，支持完全离线运行，兼容 Ollama 和 OpenAI API。

## 核心功能
- **多模型支持**: Ollama 本地模型 + OpenAI 兼容 API（LMStudio、Groq、Mistral、OpenRouter 等）
- **RAG 内置**: 内置推理引擎支持文档检索增强生成
- **权限管理**: 细粒度用户角色和权限控制
- **响应式设计**: 支持桌面和移动端，PWA 支持
- **语音/视频**: 集成 Whisper STT 和多种 TTS 引擎
- **Python 工具**: 原生 Python 函数调用工具，BYOF（Bring Your Own Function）
- **模型构建器**: 通过 Web UI 创建和自定义 Ollama 模型
- **MCP 支持**: 内置 Model Context Protocol 支持

## 技术栈
- 语言：Python（后端）+ Svelte（前端）
- 框架：FastAPI
- 数据库：SQLite
- 容器化：Docker（支持 CUDA 加速）
- 许可证：自定义开源许可

## 使用方法

```bash
# Docker 一键部署（支持 Ollama）
docker run -d -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  --name open-webui \
  --restart always \
  ghcr.io/open-webui/open-webui:main

# 带 Ollama 的 Docker Compose
docker compose up -d
```

访问 http://localhost:3000 即可使用。

## 最佳实践
1. **本地优先** — 配合 Ollama 使用可完全离线运行，保护数据隐私
2. **多模型切换** — 在对话中随时切换不同模型对比效果
3. **文档 RAG** — 上传文档后直接对话提问，利用内置 RAG 能力
4. **自定义工具** — 用 Python 函数扩展 LLM 能力，如搜索、计算、API 调用
5. **团队使用** — 利用权限系统为不同团队配置不同模型和功能

## 适用场景
- 个人 AI 助手（替代 ChatGPT 网页版）
- 团队 AI 平台（企业内部共享 LLM 服务）
- 隐私敏感场景（本地部署，数据不出网）
- LLM 开发调试（对比不同模型效果）
- RAG 应用原型（快速验证文档问答方案）

## 与其他工具对比
- vs ChatGPT: Open WebUI 自托管，支持本地模型，数据隐私
- vs LibreChat: Open WebUI 社区更大，功能更丰富
- vs Ollama WebUI: Open WebUI 是 Ollama WebUI 的更名升级版

---
title: Ollama
created: 2026-06-12
tags: [github, llm, inference, local, go]
source: https://github.com/ollama/ollama
stars: 173881
---

# Ollama

## 简介
本地运行大语言模型的最简方案，一条命令即可启动模型服务。

## 核心功能
- **一键安装运行**：`ollama run llama3` 即可启动模型
- **多模型支持**：DeepSeek、Qwen、Gemma、GLM 等主流开源模型
- **OpenAI 兼容 API**：本地提供 OpenAI 格式 API 端点
- **模型管理**：下载、切换、自定义模型参数
- **多平台集成**：支持 Claude Code、Codex、Copilot 等工具对接

## 技术栈
- 语言：Go
- 推理引擎：llama.cpp（底层）
- 模型格式：GGUF 量化格式
- API：RESTful，兼容 OpenAI 格式

## 使用方法
```bash
# 安装
curl -fsSL https://ollama.com/install.sh | sh

# 运行模型
ollama run llama3
ollama run deepseek-coder
ollama run qwen2.5

# API 调用
curl http://localhost:11434/api/chat -d '{
  "model": "llama3",
  "messages": [{"role": "user", "content": "hello"}]
}'
```

## 最佳实践
- **量化模型选择**：7B 模型适合开发测试，70B+ 适合生产
- **Modelfile 自定义**：通过 Modelfile 定制系统提示词和参数
- **GPU 加速**：确保 CUDA/ROCm 驱动正确安装以获得最佳性能
- **API 网关模式**：用作本地 LLM 网关，统一管理多个模型

## 适用场景
- 本地开发和测试 LLM 应用
- 隐私敏感场景的数据处理
- 离线环境下的 AI 能力部署
- 低成本构建 AI 原型

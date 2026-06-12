---
title: Langfuse
created: 2026-06-04
tags: [github, llm, observability, monitoring, evaluation, yc]
source: https://github.com/langfuse/langfuse
stars: 28K+
---

# Langfuse

## 简介
开源 LLM 工程平台，提供可观测性、指标、评估、提示词管理、Playground 和数据集功能。YC W23 孵化项目。

## 核心功能
- **LLM 应用可观测性**：追踪 LLM 调用、检索、嵌入、Agent 动作等完整链路
- **提示词管理**：集中管理、版本控制、协作迭代提示词，客户端/服务端强缓存零延迟
- **评估系统**：支持 LLM-as-judge、代码评估器、用户反馈、手动标注、自定义评估管线
- **数据集**：构建测试集和基准，支持持续改进、部署前测试、结构化实验
- **LLM Playground**：交互式测试提示词和模型配置，缩短反馈循环
- **综合 API**：OpenAPI 规范、Postman 集合、Python/JS/TS 类型化 SDK

## 技术栈
- 语言：TypeScript, Python
- 数据库：ClickHouse（高性能分析）
- 部署：Docker Compose, Kubernetes (Helm), Terraform (AWS/Azure/GCP)
- 集成：OpenTelemetry, LangChain, OpenAI SDK, LiteLLM

## 使用方法
```bash
# 自托管 - Docker Compose 5分钟启动
git clone --depth=1 https://github.com/langfuse/langfuse.git
cd langfuse
docker compose up
```

Python SDK 集成：
```python
from langfuse import Langfuse
langfuse = Langfuse()
# 追踪 LLM 调用
trace = langfuse.trace(name="my-call")
# 记录 generation
trace.generation(model="gpt-4", input=prompt, output=response)
```

## 最佳实践
- 使用 LangSmith 风格的 trace 体系，对复杂 Agent 链路进行全链路追踪
- 利用提示词管理实现 A/B 测试和渐进式发布
- 部署评估管线实现自动化质量保障
- 结合数据集做回归测试，防止模型更新导致质量下降
- 使用 Playground 快速迭代调试 bad case

## 适用场景
- LLM 应用开发和调试
- 生产环境 LLM 监控和告警
- 提示词工程和版本管理
- RAG 系统质量评估
- 多模型性能对比
- 团队协作开发 AI 应用

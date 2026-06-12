---
title: LiteLLM
created: 2026-06-12
tags: [github, llm, gateway, proxy, api, python]
source: https://github.com/BerriAI/litellm
stars: 50073
---

# LiteLLM

## 简介
统一的 LLM API 网关，用 OpenAI 格式调用 100+ 个 LLM 提供商。

## 核心功能
- **统一 API**：所有 LLM 使用 OpenAI 兼容格式调用
- **代理服务器**：自托管 AI Gateway，支持负载均衡
- **成本追踪**：实时监控各模型的 token 使用和费用
- **Guardrails**：输入输出内容安全检查
- **故障转移**：自动重试和 fallback 模型切换
- **日志审计**：完整的请求日志和分析

## 技术栈
- 语言：Python
- 支持：OpenAI、Azure、Bedrock、VertexAI、Anthropic、Cohere 等 100+ 提供商
- 部署：Docker / Kubernetes / 云平台一键部署

## 使用方法
```python
from litellm import completion

# 统一格式调用不同模型
response = completion(
    model="gpt-4",           # OpenAI
    messages=[{"role": "user", "content": "hello"}]
)

response = completion(
    model="claude-3-opus",   # Anthropic
    messages=[{"role": "user", "content": "hello"}]
)

# 启动代理服务器
# litellm --model gpt-4 --port 4000
```

## 最佳实践
- **模型路由**：根据任务类型自动选择最优模型
- **预算控制**：设置每用户/每模型的费用上限
- **Fallback 策略**：主模型失败时自动切换备选模型
- **缓存层**：启用响应缓存减少重复调用成本

## 适用场景
- 多模型统一管理平台
- LLM 应用的成本优化
- 企业级 AI 网关部署
- 模型 A/B 测试和评估

---
title: SGLang
created: 2026-06-10
tags: [github, llm, inference, serving, high-performance, python]
source: https://github.com/sgl-project/sglang
stars: 28911
---

# SGLang

## 简介
SGLang 是高性能 LLM 推理和服务框架，通过 RadixAttention 等创新技术实现极致的推理速度和吞吐量。

## 核心功能
- **RadixAttention**: 基于基数树的 KV Cache 复用，大幅提升前缀共享场景性能
- **压缩 FSM 引擎**: 高效的结构化输出（JSON Schema 等）
- **连续批处理**: 动态批处理最大化 GPU 利用率
- **多模态支持**: 支持视觉语言模型
- **OpenAI 兼容 API**: 无缝替换 OpenAI 端点

## 技术栈
- 语言：Python + C++/CUDA
- 支持模型：Llama、Mistral、Qwen、DeepSeek 等主流模型
- 硬件：NVIDIA GPU（支持 Tensor Parallel）

## 使用方法
```bash
pip install sglang[all]

# 启动服务
python -m sglang.launch_server \
    --model-path meta-llama/Llama-3-8B-Instruct \
    --port 30000

# 使用 OpenAI 兼容客户端
curl http://localhost:30000/v1/chat/completions \
  -d '{"model":"default","messages":[{"role":"user","content":"Hello"}]}'
```

## 最佳实践
- **RadixAttention**: 多轮对话场景自动受益，无需额外配置
- **Tensor Parallel**: 大模型使用 `--tp 2` 或 `--tp 4` 跨多卡推理
- **量化**: 使用 `--quantization awq` 降低显存占用
- **批处理**: 高吞吐场景调大 `--max-running-requests`

## 适用场景
- LLM API 服务部署
- 高并发推理集群
- 结构化输出（JSON、代码）
- 多模态模型服务

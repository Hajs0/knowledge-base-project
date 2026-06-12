---
title: vLLM
created: 2026-06-08
tags: [github, llm, inference, serving, performance]
source: https://github.com/vllm-project/vllm
stars: 82153
---

# vLLM

## 简介
vLLM 是高吞吐量、高内存效率的 LLM 推理和服务引擎，是部署大模型的行业标准工具。

## 核心功能
- **PagedAttention**: 革新的注意力机制内存管理，显著降低内存浪费
- **连续批处理**: 动态批处理请求，最大化 GPU 利用率
- **张量并行**: 支持多 GPU 分布式推理
- **OpenAI 兼容 API**: 直接替换 OpenAI API
- **量化支持**: GPTQ, AWQ, INT4/8, FP8 等多种量化方式
- **多模态支持**: 支持视觉语言模型

## 技术栈
- 语言：Python + C++/CUDA
- 依赖：PyTorch, Transformers
- 支持模型：LLaMA, Mistral, Qwen, DeepSeek 等 100+ 模型

## 使用方法
```bash
pip install vllm

# 启动服务（OpenAI 兼容）
vllm serve meta-llama/Llama-3-8B-Instruct --host 0.0.0.0 --port 8000

# Python 调用
from vllm import LLM, SamplingParams
llm = LLM(model="meta-llama/Llama-3-8B-Instruct")
outputs = llm.generate(["你好，请介绍一下自己"], SamplingParams(temperature=0.7))
```

## 最佳实践
- 使用 PagedAttention 时适当增大 max_num_seqs 以提升吞吐
- 连续批处理模式下设置合理的 max_model_len
- 生产环境使用 --enable-prefix-caching 提升重复前缀的效率
- 多 GPU 环境使用 --tensor-parallel-size 进行张量并行
- 量化模型（AWQ/GPTQ）可显著降低显存需求

## 适用场景
- 生产环境 LLM API 服务
- 大规模推理集群部署
- 需要低延迟高吞吐的场景
- 多模型统一服务管理

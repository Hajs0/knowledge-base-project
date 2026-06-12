---
title: KTransformers - 异构 LLM 推理框架
created: 2026-06-11
tags: [github, ai, llm, inference, optimization, cpu-gpu, stars]
source: https://github.com/kvcache-ai/ktransformers
stars: 17000+
related: ["GitHub-vLLM-学习笔记", "GitHub-SGLang-学习笔记"]
---

# KTransformers - 异构 LLM 推理框架

## 简介
KTransformers 是一个专注于通过 CPU-GPU 异构计算实现大模型高效推理和微调的研究框架，让消费级硬件也能运行超大模型。

## 核心功能
- **CPU-GPU 异构推理**：将模型层智能分配到 CPU 和 GPU，突破显存限制
- **SFT 微调**：集成 LLaMA-Factory 支持监督微调和 RL-DPO
- **专家调度**：CPU-GPU Expert Scheduling，MoE 模型的智能分配
- **多精度支持**：原生 BF16 和 FP8 逐通道精度
- **AVX2 后端**：支持仅 AVX2 指令集的 CPU（无需高端硬件）
- **新模型 Day0 支持**：DeepSeek-V4-Flash、MiniMax-M2.5、GLM-5、Kimi-K2.5 等

## 技术栈
- 语言：Python + C++ (kt-kernel)
- 推理内核：自研 kt-kernel
- 计算：CPU-GPU 异构，支持 AVX2/AVX-512
- 微调：集成 LLaMA-Factory
- 硬件：支持消费级 GPU + 大内存 CPU

## 使用方法
```bash
# 安装
pip install ktransformers

# 推理示例（DeepSeek-V4-Flash）
# 参考 doc/en/DeepSeek-V4-Flash.md

# SFT 微调
# 参考 doc/en/SFT/KTransformers-Fine-Tuning_Quick-Start.md
```

## 最佳实践
1. **异构策略**：将 Attention 层放 GPU，FFN/Expert 层放 CPU 内存
2. **内存优化**：利用大容量 CPU 内存弥补 GPU 显存不足
3. **新模型跟进**：关注 Day0 支持公告，第一时间适配新模型
4. **AutoDL 云端**：结合 AutoDL 实现随用随租的低成本训推一体化
5. **Ascend NPU**：支持华为昇腾 NPU，国产硬件也能用

## 适用场景
- 消费级硬件运行超大模型（如 DeepSeek 671B）
- 显存不足但有大内存的服务器
- 低成本模型推理和微调
- 边缘设备 AI 推理
- 需要 CPU-GPU 混合计算的场景

## 与同类项目的区别
- vs vLLM：KTransformers 侧重 CPU-GPU 异构，vLLM 侧重纯 GPU 高吞吐
- vs llama.cpp：KTransformers 支持更大模型的异构推理和微调，llama.cpp 更轻量
- vs SGLang：KTransformers 关注硬件异构优化，SGLang 关注推理编排优化

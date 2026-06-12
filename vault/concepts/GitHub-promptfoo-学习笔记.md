---
title: promptfoo
created: 2026-06-04
tags: [github, llm, evaluation, testing, red-teaming, ci-cd]
source: https://github.com/promptfoo/promptfoo
stars: 22K+
---

# promptfoo

## 简介
LLM 提示词、Agent 和 RAG 系统的测试框架。支持红队测试/渗透测试/漏洞扫描，可对比 GPT、Claude、Gemini、DeepSeek 等模型性能。OpenAI 和 Anthropic 均在使用。

## 核心功能
- **提示词测试**：声明式配置，系统化测试提示词效果
- **模型对比**：横向对比不同 LLM 的输出质量和性能
- **红队测试**：自动化发现 LLM 应用的安全漏洞和越狱风险
- **RAG 评估**：评估检索增强生成系统的准确性和相关性
- **Agent 测试**：测试 AI Agent 的行为和决策质量
- **CI/CD 集成**：命令行工具，无缝集成到持续集成流程
- **声明式配置**：YAML/JSON 配置测试用例，易于版本管理

## 技术栈
- 语言：TypeScript
- 运行：Node.js CLI
- 配置：YAML/JSON 声明式
- 集成：CI/CD 管线

## 使用方法
```bash
# 安装
npm install -g promptfoo

# 初始化测试配置
promptfoo init

# 运行评估
promptfoo eval

# 查看结果 Web UI
promptfoo view
```

配置示例（promptfooconfig.yaml）：
```yaml
providers:
  - openai:gpt-4
  - anthropic:claude-3
prompts:
  - "Translate {{text}} to French"
tests:
  - vars:
      text: "Hello world"
    assert:
      - type: contains
        value: "Bonjour"
```

## 最佳实践
- 将 promptfoo 测试集成到 CI/CD，每次提示词变更自动回归测试
- 使用红队测试功能在上线前发现安全风险
- 建立评估基准线，量化每次迭代的改进幅度
- 用声明式配置管理测试用例，纳入版本控制
- 结合多种断言类型（contains、similar、llm-rubric）全面评估

## 适用场景
- 提示词工程迭代和优化
- 多模型性能对比选型
- LLM 应用安全审计
- RAG 系统质量保障
- Agent 行为测试
- CI/CD 中的 AI 质量门禁

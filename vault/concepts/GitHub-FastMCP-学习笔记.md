---
title: FastMCP
created: 2026-06-04
tags: [github, mcp, llm, agent, python, framework]
source: https://github.com/PrefectHQ/fastmcp
stars: 25K+
---

# FastMCP

## 简言
构建 MCP 服务器和客户端的快速 Pythonic 方案。FastMCP 1.0 已被纳入官方 MCP Python SDK，目前 70% 的 MCP 服务器基于 FastMCP 构建。

## 核心功能
- **Servers**：将 Python 函数暴露为 MCP 兼容的 tools、resources 和 prompts
- **Clients**：连接任意 MCP 服务器（本地或远程），完整协议支持
- **Apps**：为工具提供交互式 UI，直接在对话中渲染
- **自动 Schema 生成**：声明函数即自动生成 schema、验证和文档
- **传输协商**：连接服务器时自动处理传输协商、认证和协议生命周期
- **OAuth 代理**：内置 OAuth 代理支持安全访问

## 技术栈
- 语言：Python
- 安装：推荐 uv（`uv pip install fastmcp`）
- 企业版：Prefect Horizon（MCP 网关）

## 使用方法
```python
from fastmcp import FastMCP

mcp = FastMCP("Demo 🚀")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

if __name__ == "__main__":
    mcp.run()
```

安装：
```bash
uv pip install fastmcp
```

## 最佳实践
- 用装饰器声明 tool，让 FastMCP 自动生成 schema 和文档
- 利用 Clients 连接远程 MCP 服务器实现工具组合
- 使用 Apps 功能为复杂工具提供可视化交互界面
- 生产部署使用 Prefect Horizon 进行 SSO、RBAC 和审计
- 从 URL 连接服务器时利用内置的传输协商和认证

## 适用场景
- 为 LLM Agent 快速构建工具服务器
- 将现有 Python 函数暴露为 MCP 工具
- 构建多 Agent 工具协作系统
- 企业级 MCP 工具网关管理
- 快速原型验证 MCP 集成方案

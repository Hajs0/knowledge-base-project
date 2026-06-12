---
title: FastAPI-MCP - FastAPI 转 MCP 工具
created: 2026-06-02
tags: [github, mcp, fastapi, python, api, llm]
source: https://github.com/tadata-org/fastapi_mcp
stars: 11800+
---

# FastAPI-MCP

## 简介
将 FastAPI 端点一键暴露为 Model Context Protocol (MCP) 工具，内置认证支持。

## 核心功能
- **零配置**: 指向 FastAPI 应用即可工作
- **认证继承**: 直接复用 FastAPI 的 Depends() 认证机制
- **Schema 保留**: 保留请求/响应模型的完整 Schema
- **文档保留**: 端点文档原样保留，如同 Swagger
- **ASGI 传输**: 直接使用 FastAPI ASGI 接口，无需 HTTP 中转
- **灵活部署**: 可挂载到同一应用或独立部署

## 技术栈
- 语言：Python
- 框架：FastAPI
- 协议：Model Context Protocol (MCP)
- 传输：ASGI
- 许可证：MIT

## 使用方法

```bash
# 安装
pip install fastapi-mcp
# 或
uv add fastapi-mcp
```

```python
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

app = FastAPI()

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    """获取商品详情"""
    return {"item_id": item_id, "name": f"Item {item_id}"}

# 创建 MCP 服务器并挂载
mcp = FastApiMCP(app)
mcp.mount()

# MCP 端点自动在 /mcp 可用
```

## 最佳实践
1. **写好文档字符串** — MCP 工具描述来自端点的 docstring，写清楚让 LLM 更好理解
2. **复用认证** — 不要重新实现认证，直接用 FastAPI 的 Depends() 机制
3. **选择性暴露** — 只暴露需要给 LLM 使用的端点，避免暴露管理接口
4. **独立部署** — 生产环境建议 MCP 服务独立部署，避免影响主 API
5. **结合 Cursor/Windsurf** — 在 AI IDE 中配置 MCP 服务端点，让 AI 直接调用你的 API

## 适用场景
- 让 AI 助手调用已有的 FastAPI 后端服务
- 在 Cursor/Windsurf 中集成自定义 API 工具
- 快速构建 MCP 服务端，无需从零开始
- 将现有 REST API 桥接到 LLM 生态

## MCP 协议简介
MCP (Model Context Protocol) 是 Anthropic 提出的标准协议，让 LLM 能够调用外部工具和访问外部数据。FastAPI-MCP 使得已有的 FastAPI 服务可以无缝接入 MCP 生态。

## 与其他 MCP 工具对比
- vs 手写 MCP Server: FastAPI-MCP 零配置，自动从 OpenAPI Schema 生成
- vs LangChain Tools: MCP 是标准协议，跨框架兼容
- vs OpenAPI MCP 生成器: FastAPI-MCP 是 FastAPI 原生，支持 ASGI 直传

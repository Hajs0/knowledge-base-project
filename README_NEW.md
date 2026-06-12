# 📚 知识库 + 记忆系统

基于 LLM Wiki 模式（Karpathy）的可迁移知识管理系统，集成记忆功能。

## ✨ 特性

- 📝 **知识库**：纯 Markdown 文件，支持双向链接
- 🧠 **记忆系统**：四种记忆类型，支持语义搜索
- 🌐 **Web 访问**：浏览器管理知识和记忆
- 🔄 **可迁移**：复制 vault/ 目录即可迁移
- 🔍 **全文搜索**：支持标题、内容、标签搜索

## 🚀 快速开始

### 1. 启动服务器

```bash
cd /home/ubuntu/knowledge-base
python3 web/serve.py 8081
```

访问地址：http://10.0.0.5:8081

### 2. 使用 Obsidian 编辑

1. 安装 [Obsidian](https://obsidian.md/)
2. 打开 vault 目录
3. 开始编辑

### 3. 添加知识

在 `vault/concepts/` 目录下创建 `.md` 文件：

```markdown
---
title: 笔记标题
created: 2026-05-27
tags: [tag1, tag2]
---

# 笔记标题

内容...
```

## 📁 目录结构

```
knowledge-base/
├── vault/                  # 知识库（可迁移）
│   ├── SCHEMA.md           # 结构定义
│   ├── index.md            # 首页
│   ├── raw/                # 原始来源
│   ├── concepts/           # 概念知识
│   ├── entities/           # 实体信息
│   ├── memory/             # 记忆系统
│   └── .index/             # 索引文件
├── web/                    # Web 服务
│   ├── index.html          # 界面
│   └── serve.py            # 服务器
└── memory_manager.py       # 记忆模块
```

## 🧠 记忆系统

### 记忆类型

| 类型 | 说明 | 示例 |
|------|------|------|
| factual | 事实记忆 | 客观事实、数据 |
| procedural | 程序记忆 | 技能、工作流 |
| long_term | 长期记忆 | 用户偏好、历史 |
| short_term | 短期记忆 | 会话上下文 |

### 使用方式

```python
from memory_manager import MemoryManager, MemoryType

# 创建管理器
manager = MemoryManager("vault")

# 保存记忆
mid = manager.remember(
    title="用户偏好",
    content="用户偏好简洁回复",
    memory_type=MemoryType.FACTUAL,
    tags=["user", "preference"]
)

# 检索记忆
results = manager.recall("用户偏好")

# 获取统计
stats = manager.get_stats()
```

## 🌐 Web API

### 知识库

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/notes | 列出笔记 |
| GET | /api/notes/{path} | 获取笔记 |

### 记忆系统

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/memories | 列出记忆 |
| POST | /api/memories | 创建记忆 |
| GET | /api/memories/stats | 统计信息 |

## 🔄 迁移方法

### 方法 1：直接复制

```bash
cp -r vault/ /目标路径/
```

### 方法 2：Git

```bash
git init
git add .
git commit -m "备份知识库"
```

## 📊 当前数据

- 知识笔记：6 篇
- 记忆条目：4 条
- 标签数量：10 个

## 🤝 与 Hermes Agent 集成

Hermes Agent 可直接使用记忆系统：

```python
# 保存记忆
memory(action="add", target="user", content="用户偏好简洁回复")

# 查询记忆
memory(action="get", target="user")
```

## 📄 许可证

MIT License

---

*创建时间：2026-05-27*

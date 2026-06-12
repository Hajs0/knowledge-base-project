---
title: Mem0
created: 2026-06-12
tags: [github, memory, agent, long-term-memory, python]
source: https://github.com/mem0ai/mem0
stars: 58354
---

# Mem0

## 简介
AI Agent 的通用记忆层，为 Agent 提供长期记忆和个性化能力。

## 核心功能
- **长期记忆**：跨会话持久化用户偏好和上下文
- **自适应记忆**：自动提取、整合和遗忘过时信息
- **多用户支持**：每个用户独立的记忆空间
- **向量检索**：基于语义相似度的记忆检索
- **图记忆**：支持知识图谱结构的关系记忆

## 技术栈
- 语言：Python
- 向量数据库：支持 Qdrant、Chroma、Pinecone 等
- 嵌入模型：支持 OpenAI、Cohere 等
- 存储：PostgreSQL / SQLite

## 使用方法
```python
from mem0 import Memory

# 初始化
m = Memory()

# 添加记忆
m.add("我喜欢用 Python 写代码", user_id="user1")

# 搜索记忆
results = m.search("编程偏好", user_id="user1")

# 获取所有记忆
all_memories = m.get_all(user_id="user1")
```

## 最佳实践
- **记忆分类**：按用户/会话/主题组织记忆结构
- **定期清理**：设置 TTL 和遗忘策略避免记忆膨胀
- **隐私保护**：敏感信息加密存储，支持用户删除
- **增量更新**：用 add 而非重复创建，利用去重机制

## 适用场景
- 个性化 AI 助手（记住用户偏好）
- 长对话 Agent（保持上下文连贯）
- 客服系统（记录用户历史问题）
- 智能推荐（基于历史行为）

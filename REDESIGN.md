# 知识库重新设计方案

**项目名称**：知识库 + 记忆系统
**设计日期**：2026-05-27
**设计模式**：LLM Wiki Pattern (Karpathy)

---

## 一、设计理念

### 核心思想

基于 Karpathy 的 LLM Wiki 模式：
- **知识编译一次，持久使用**（不同于 RAG 每次重新检索）
- **纯 Markdown 文件**，无数据库依赖
- **双向链接**，知识相互关联
- **版本控制**，支持 Git 管理

### 三层架构

```
┌─────────────────────────────────────────────────────────┐
│  Layer 3: Schema（结构定义）                             │
│  - SCHEMA.md: 规范、标签体系、页面阈值                   │
│  - index.md: 内容目录                                    │
│  - log.md: 操作日志                                      │
├─────────────────────────────────────────────────────────┤
│  Layer 2: Wiki Pages（知识页面）                         │
│  - entities/: 实体页面（人物、组织、产品）               │
│  - concepts/: 概念页面（技术、理论）                     │
│  - comparisons/: 对比分析                                │
│  - queries/: 查询结果                                    │
├─────────────────────────────────────────────────────────┤
│  Layer 1: Raw Sources（原始来源）                        │
│  - raw/articles/: 文章                                   │
│  - raw/papers/: 论文                                     │
│  - raw/transcripts/: 会议记录                            │
│  - raw/assets/: 图片、附件                               │
└─────────────────────────────────────────────────────────┘
```

---

## 二、目录结构

```
/home/ubuntu/knowledge-base/
├── vault/                          # 知识库主目录
│   ├── SCHEMA.md                   # 结构定义
│   ├── index.md                    # 内容目录
│   ├── log.md                      # 操作日志
│   ├── raw/                        # Layer 1: 原始来源
│   │   ├── articles/               # 文章
│   │   ├── papers/                 # 论文
│   │   ├── transcripts/            # 会议记录
│   │   └── assets/                 # 图片、附件
│   ├── entities/                   # Layer 2: 实体页面
│   ├── concepts/                   # Layer 2: 概念页面
│   ├── comparisons/                # Layer 2: 对比分析
│   ├── queries/                    # Layer 2: 查询结果
│   ├── memory/                     # 记忆系统
│   │   ├── short_term/             # 短期记忆
│   │   ├── long_term/              # 长期记忆
│   │   ├── factual/                # 事实记忆
│   │   └── procedural/             # 程序记忆
│   └── daily/                      # 每日笔记
├── web/                            # Web 访问
│   ├── index.html                  # 主页面
│   └── serve.py                    # 服务器
└── tools/                          # 工具脚本
    ├── sync.py                     # 同步工具
    ├── lint.py                     # 检查工具
    └── import.py                   # 导入工具
```

---

## 三、记忆系统设计

### 记忆类型

| 类型 | 说明 | 存储位置 | 示例 |
|------|------|----------|------|
| short_term | 短期记忆（会话内） | memory/short_term/ | 当前对话上下文 |
| long_term | 长期记忆（跨会话） | memory/long_term/ | 用户偏好、历史事实 |
| factual | 事实记忆 | memory/factual/ | 客观事实、数据 |
| procedural | 程序记忆 | memory/procedural/ | 技能、工作流 |

### 记忆页面格式

```markdown
---
title: 用户偏好
created: 2026-05-27
updated: 2026-05-27
type: factual
tags: [user, preference]
confidence: high
sources: []
---

# 用户偏好

## 编程偏好
- 语言: Python
- 框架: FastAPI
- 编辑器: VS Code

## 沟通偏好
- 语言: 中文
- 风格: 简洁直接

## 相关记忆
- [[用户环境]]
- [[项目历史]]
```

---

## 四、与 Hermes Agent 集成

### 1. 自动记忆

```python
# Hermes Agent 自动保存记忆
memory(action="add", target="user", content="用户偏好简洁回复")
memory(action="add", target="memory", content="项目使用 Python + FastAPI")
```

### 2. 知识库查询

```python
# 查询知识库
search_files(pattern="RAG", path="vault/", file_glob="*.md")

# 获取记忆
memory(action="get", target="user", content="用户偏好")
```

### 3. 双向链接

```markdown
# 在记忆中链接知识
用户学习了 [[RAG 检索增强生成]] 技术

# 在知识中引用记忆
参考 [[用户偏好]] 中的编程风格
```

---

## 五、Web 访问

### 功能

1. **浏览知识库**：按分类查看所有页面
2. **搜索功能**：全文搜索、标签搜索
3. **记忆查看**：查看所有记忆
4. **图谱可视化**：知识关系图

### 启动

```bash
cd /home/ubuntu/knowledge-base/web
python serve.py 8080
```

访问：http://10.0.0.5:8080

---

## 六、迁移方案

### 方法 1：直接复制

```bash
cp -r vault/ /目标路径/
```

### 方法 2：Git 版本控制

```bash
cd /home/ubuntu/knowledge-base
git init
git add .
git commit -m "知识库备份"
git remote add origin <仓库地址>
git push
```

### 方法 3：Obsidian 同步

1. 安装 Obsidian
2. 打开 vault 目录
3. 使用 Obsidian Sync 同步

---

## 七、实施计划

### 阶段 1：重构目录（1 天）

- [ ] 创建新的目录结构
- [ ] 迁移现有知识到新结构
- [ ] 创建 SCHEMA.md

### 阶段 2：记忆系统（2 天）

- [ ] 实现记忆存储
- [ ] 实现记忆检索
- [ ] 实现记忆更新

### 阶段 3：Web 界面（1 天）

- [ ] 重新设计 Web 界面
- [ ] 添加记忆查看功能
- [ ] 添加图谱可视化

### 阶段 4：集成测试（1 天）

- [ ] 测试与 Hermes Agent 集成
- [ ] 测试迁移功能
- [ ] 性能优化

---

## 八、技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| 存储 | Markdown | 纯文本，可迁移 |
| 索引 | JSON | 快速查询 |
| 搜索 | TF-IDF | 内置实现 |
| Web | Python HTTP | 轻量级服务 |
| 版本控制 | Git | 可选 |

---

## 九、优势

1. **可迁移**：纯 Markdown 文件，无依赖
2. **可扩展**：支持添加新类型、新标签
3. **可搜索**：支持全文、语义搜索
4. **可协作**：Git 版本控制
5. **可集成**：与 Hermes Agent 无缝集成

---

*设计时间：2026-05-27*

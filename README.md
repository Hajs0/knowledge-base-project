# 📚 轻量级可迁移知识库

一个简单、可迁移的个人知识管理系统，基于 Markdown 文件，支持 Web 访问。

## ✨ 特性

- 📝 **纯 Markdown**：所有知识以 Markdown 格式存储，易于编辑和迁移
- 🌐 **Web 访问**：通过浏览器访问知识库，支持搜索和浏览
- 🔄 **可迁移**：复制 `vault/` 目录即可迁移到任意环境
- 🔍 **全文搜索**：支持标题、内容、标签搜索
- 📊 **Obsidian 兼容**：可直接用 Obsidian 打开编辑

## 🚀 快速开始

### 1. 启动 Web 服务器

```bash
cd /home/ubuntu/knowledge-base-project/web
python serve.py
```

默认访问地址：http://localhost:8080

### 2. 使用 Obsidian 编辑

1. 安装 [Obsidian](https://obsidian.md/)
2. 打开 vault 目录：`/home/ubuntu/knowledge-base-project/vault`
3. 开始编辑笔记

### 3. 添加新知识

在 `vault/knowledge/` 目录下创建新的 Markdown 文件：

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
knowledge-base-project/
├── PROGRESS.md          # 项目进度文档
├── README.md            # 本文件
├── vault/               # Obsidian 知识库（可迁移）
│   ├── .obsidian/       # Obsidian 配置
│   ├── daily/           # 每日笔记
│   ├── knowledge/       # 知识分类
│   │   ├── ai/          # AI 相关
│   │   ├── coding/      # 编程相关
│   │   └── business/    # 业务相关
│   ├── templates/       # 模板
│   └── Home.md          # 首页
└── web/                 # Web 访问
    ├── index.html       # 主页面
    └── serve.py         # 服务器脚本
```

## 🔄 迁移方法

### 方法 1：直接复制

```bash
# 复制整个 vault 目录
cp -r /home/ubuntu/knowledge-base-project/vault /目标路径/

# 在新环境用 Obsidian 打开
```

### 方法 2：Git 版本控制

```bash
# 初始化 Git 仓库
cd /home/ubuntu/knowledge-base-project
git init
git add .
git commit -m "初始化知识库"

# 推送到远程仓库
git remote add origin <仓库地址>
git push -u origin main
```

## 🛠️ 高级功能

### 添加向量搜索（可选）

如需语义搜索功能，可集成 Chroma 向量数据库：

```bash
pip install chromadb
```

### 自定义 Web 界面

编辑 `web/index.html` 自定义界面样式和功能。

## 📝 使用建议

1. **定期备份**：使用 Git 或云存储备份 vault 目录
2. **标签系统**：使用统一的标签便于检索
3. **双向链接**：使用 `[[笔记名]]` 链接相关笔记
4. **每日笔记**：在 `daily/` 目录记录每日学习

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

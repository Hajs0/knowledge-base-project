---
title: SiYuan (思源笔记)
created: 2026-05-31
tags: [github, knowledge-management, note-taking, pkms, self-hosted]
source: https://github.com/siyuan-note/siyuan
stars: 23614
---

# SiYuan (思源笔记)

## 简介
隐私优先的自托管个人知识管理软件，支持块级引用、双向链接和知识图谱。

## 核心功能
- **块级引用**：每个段落、列表项都是独立 Block，可精确引用
- **双向链接**：`((文档名))` 语法创建双向链接
- **知识图谱**：全局关系图谱可视化文档间的连接
- **间隔重复**：内置 Anki 风格的闪卡复习系统
- **所见即所得**：Markdown WYSIWYG 编辑，支持数学公式、图表
- **端到端加密同步**：数据同步到云端时全程加密
- **模板系统**：支持文档模板和动态模板

## 技术栈
- 核心：Golang (数据层、同步)
- 前端：TypeScript (编辑器、UI)
- 存储：SQLite (本地)
- 跨平台：Electron (桌面), Capacitor (移动端)

## 使用方法
```bash
# 下载安装（桌面端）
# 访问 https://b3log.org/siyuan/download.html

# Docker 部署
docker run -d \
  -v siyuan:/siyuan/workspace \
  -p 6806:6806 \
  b3log/siyuan:latest \
  --workspace=/siyuan/workspace

# API 调用示例
curl -X POST http://127.0.0.1:6806/api/block/appendBlock \
  -H "Authorization: Token xxx" \
  -d '{"id":"block-id","dataType":"markdown","data":"新内容"}'
```

## 最佳实践
1. **块级设计**：学习其 Block 粒度设计——每个内容单元独立可引用，是构建知识图谱的基础
2. **IADP 函数**：思源的"间隔重复 + 主动回忆"学习方法论值得借鉴
3. **SQL 查询**：支持对笔记库执行 SQL 查询，适合高级检索和数据分析
4. **API 驱动**：丰富的 REST API 支持自动化操作和第三方集成
5. **数据格式**：使用 JSON 存储文档树，便于程序化处理

## 适用场景
- 个人知识管理（PKM）
- 学术研究笔记和文献管理
- 日记和日志记录
- 需要本地优先+云同步的场景
- 闪卡学习和知识巩固

## 与其他笔记工具对比
| 特性 | SiYuan | Logseq | Obsidian |
|------|--------|--------|----------|
| 块级引用 | ✅ 原生 | ✅ 原生 | ⚠️ 插件 |
| 知识图谱 | ✅ 内置 | ✅ 内置 | ✅ 内置 |
| WYSIWYG | ✅ 强 | ⚠️ 弱 | ⚠️ 插件 |
| 间隔重复 | ✅ 内置 | ✅ 插件 | ✅ 插件 |
| 自托管 | ✅ | ❌ | ❌ |
| 加密同步 | ✅ | ❌ | ⚠️ 付费 |
| 开源协议 | AGPL | AGPL | 闭源 |

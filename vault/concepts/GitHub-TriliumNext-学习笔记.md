---
title: TriliumNext
created: 2026-06-01
tags: [github, knowledge-management, wiki, notes, pkm]
source: https://github.com/TriliumNext/Trilium
stars: 36300+
---

# TriliumNext

## 简介
功能强大的个人知识库系统，支持层级笔记、克隆、富编辑、脚本扩展，可处理 10 万+ 笔记。

## 核心功能
- **层级笔记树**: 树状结构组织，支持笔记克隆（一个笔记出现在多个位置）
- **多编辑器**: WYSIWYG 富文本 + 代码编辑器，支持 Markdown
- **版本控制**: 笔记历史版本，可回溯
- **关系图谱**: 关系地图、思维导图、地理位置地图
- **加密**: 端到端加密保护隐私
- **同步**: 服务端同步，多设备共享
- **REST API**: 完整的 API 支持二次开发
- **脚本系统**: 用 JavaScript 编写自定义脚本
- **Web Clipper**: 浏览器剪藏扩展

## 技术栈
- 语言：TypeScript (50.7%)、JavaScript (21.5%)
- 框架：Electron、Node.js
- 编辑器：CKEditor 5
- 数据库：SQLite

## 使用方法
### Docker 部署
```bash
docker run -d --name trilium -p 8080:8080 -v ~/trilium-data:/home/node/trilium-data triliumnext/notes:latest
```

### 桌面应用
从 GitHub Releases 下载对应平台的安装包。

## 最佳实践
- **善用克隆**: 将笔记克隆到多个分类下，避免重复
- **关系映射**: 用 relation map 梳理概念间的关系
- **属性系统**: 用 #label 和 ~relation 定义笔记元数据
- **脚本自动化**: 编写脚本自动处理重复性操作
- **定期备份**: 虽然有版本控制，仍建议定期导出备份

## 适用场景
- 个人知识管理（替代 Evernote/OneNote）
- 团队内部 Wiki
- 研究笔记和文献管理
- 项目文档管理
- 需要自托管的知识库

---
title: Dendron
created: 2026-05-30
tags: [github, knowledge-management, pkm, markdown, vscode, zettelkasten]
source: https://github.com/dendronhq/dendron
stars: 7406+
---

# Dendron

## 简介
本地优先、Markdown 基础的个人知识管理工具（PKM），深度集成 VS Code，采用层级化命名和 Zettelkasten 理念。

> ⚠️ 注意：Dendron 目前已进入维护模式，活跃开发已停止。但其设计理念仍值得学习。

## 核心功能
- **层级化笔记** — 用 `.` 分隔的层级命名（如 `aws.s3.buckets`）
- **多根工作区** — 一个工作区可包含多个 vault（笔记仓库）
- **双向链接** — 支持 `[[wikilinks]]` 语法
- **Markdown 原生** — 纯 Markdown 文件，可被任何编辑器打开
- **VS Code 深度集成** — 作为 VS Code 扩展运行
- **Zettelkasten 支持** — 支持 Zettelkasten 笔记方法
- **查找功能** — 快速模糊搜索和层级浏览
- **发布功能** — 可将笔记发布为网站
- **导入/导出** — 支持从 Evernote、Notion 等导入

## 技术栈
- 语言：TypeScript
- 许可：Apache-2.0
- 平台：VS Code 扩展
- 存储：本地 Markdown 文件

## 使用方法
1. 在 VS Code 中安装 Dendron 扩展
2. 运行 `Dendron: Initialize Workspace` 命令
3. 开始创建笔记，使用 `.` 建立层级关系

```markdown
# 层级命名示例
programming.python.data-structures.lists
programming.python.data-structures.dicts
devops.docker.basics
devops.kubernetes.overview
```

## 最佳实践
1. **层级命名规划** — 提前规划好笔记的层级结构，类似文件系统目录
2. **利用 Lookup 快速导航** — 用快捷键快速查找和跳转笔记
3. **双向链接建立知识网络** — 积极使用 `[[链接]]` 连接相关笔记
4. **纯 Markdown 保底** — 即使工具不可用，Markdown 文件依然可读
5. **Vault 分离不同领域** — 用多个 vault 分隔工作/个人/项目笔记
6. **自引用设计** — Dendron 的层级结构让笔记自成索引

## 适用场景
- 开发者的技术笔记管理
- 大量笔记需要层级化组织的场景
- 希望笔记本地化、不依赖云服务的用户
- 已有 VS Code 工作流的开发者
- 需要从 Evernote/Notion 迁移到本地存储

## 设计理念启示
- **Local-first** — 数据在本地，用户拥有完全控制权
- **Markdown-based** — 不绑定特定工具，开放格式
- **Hierarchy over Tags** — 层级结构比扁平标签更适合组织大量知识
- **渐进式结构** — 不需要一开始就规划好所有结构，可以随使用逐步演进

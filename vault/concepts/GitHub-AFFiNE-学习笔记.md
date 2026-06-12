---
title: AFFiNE
created: 2026-05-31
tags: [github, knowledge-base, whiteboard, collaboration, notion-alternative]
source: https://github.com/toeverything/AFFiNE
stars: 50944
---

# AFFiNE

## 简介
下一代知识库平台，融合文档编辑、白板画布和项目管理，开源的 Notion + Miro 替代品。

## 核心功能
- **文档 + 白板融合**：在同一界面切换文档编辑和无限画布
- **Block 编辑器**：基于 Block 的富文本编辑，支持 Markdown
- **本地优先**：数据默认存储在本地，可选云同步
- **实时协作**：多人同时编辑，冲突自动解决
- **知识图谱**：页面间双向链接和关系可视化
- **插件系统**：可扩展的插件架构

## 技术栈
- 前端：TypeScript, React
- 编辑器：自研 BlockSuite 编辑器框架
- 数据层：IndexedDB (本地), Cloud (同步)
- 构建：Vite, Turborepo
- 包管理：yarn/pnpm

## 使用方法
```bash
# 在线使用
# 访问 https://affine.pro

# 本地部署
git clone https://github.com/toeverything/AFFiNE.git
cd AFFiNE
yarn install
yarn dev
```

## 最佳实践
1. **本地优先架构**：学习其 CRDT-based 数据同步方案，适用于任何需要离线能力的应用
2. **Block 编辑器设计**：BlockSuite 框架是独立项目，可复用于其他编辑器需求
3. **文档白板融合**：将结构化文档和自由画布结合，适合创意和规划场景
4. **渐进式 Web 应用**：PWA 架构让用户无需安装即可使用

## 适用场景
- 个人知识管理（替代 Notion）
- 团队协作文档
- 项目规划和看板
- 创意白板和头脑风暴
- 需要隐私保护的知识库

## 架构亮点
- **BlockSuite**：独立的 Block 编辑器框架，支持文档和白板模式
- **OctoBase**：本地优先的分布式数据库层
- **CRDT 同步**：基于 CRDT 的无冲突数据同步

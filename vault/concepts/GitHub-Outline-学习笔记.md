---
title: Outline
created: 2026-06-06
tags: [github, knowledge-base, wiki, collaboration, typescript]
source: https://github.com/outline/outline
stars: 38000+
---

# Outline - 快速协作知识库

## 简介
Outline 是一个面向团队的快速、实时协作知识库，使用 React 和 Node.js 构建，支持 Markdown，界面美观，功能丰富。

## 核心功能
- **实时协作**: 多人同时编辑，类似 Google Docs 体验
- **Markdown 兼容**: 原生 Markdown 支持，导入导出便捷
- **文档组织**: 集合(Collection)、嵌套文档、标签系统
- **全文搜索**: 快速检索所有文档内容
- **权限管理**: 细粒度的团队和文档权限控制
- **API 驱动**: 完整的 REST API，支持集成和自动化
- **多语言国际化**: 支持多语言翻译
- **Webhook 集成**: 文档变更通知

## 技术栈
- 前端：React + TypeScript + Styled Components + MobX
- 后端：Node.js + TypeScript
- 数据库：PostgreSQL (Sequelize ORM)
- 测试：Vitest
- 部署：Docker
- 许可证：BSL 1.1 (Business Source License)

## 使用方法

### 快速部署
```bash
# 使用 Docker 部署
docker pull outlinewiki/outline
# 配置 .env 文件后启动
docker-compose up -d
```

### 开发环境
```bash
git clone https://github.com/outline/outline.git
cd outline
yarn install
make test  # 创建测试数据库并运行测试
```

### API 使用示例
```bash
# 创建文档
curl -X POST https://your-outline.com/api/documents.create \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"text": "# Hello World", "collectionId": "..."}'
```

## 最佳实践
1. **架构清晰**: 前后端分离，API 优先设计
2. **代码质量**: Prettier 格式化，严格 TypeScript
3. **测试策略**: 聚焦 API 端点和认证逻辑，不追求 100% 覆盖率
4. **贡献规范**: 拒绝 AI 生成的 PR，要求理解代码后再提交
5. **Sequelize 迁移**: 数据库变更通过迁移脚本管理

## 适用场景
- 团队内部知识库/Wiki
- 产品文档和技术文档
- 需要实时协作的文档平台
- 替代 Confluence/Notion 的自托管方案
- 需要 API 集成的知识管理系统

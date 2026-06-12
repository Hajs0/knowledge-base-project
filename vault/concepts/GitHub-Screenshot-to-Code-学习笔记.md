---
title: Screenshot-to-Code
created: 2026-06-08
tags: [github, ai, code-generation, frontend, vision]
source: https://github.com/abi/screenshot-to-code
stars: 72826
---

# Screenshot-to-Code

## 简介
Screenshot-to-Code 使用 AI 将截图、设计稿、Figma 文件和屏幕录制转换为干净可用的代码。

## 核心功能
- **截图转代码**: 上传截图自动生成 HTML/CSS 代码
- **多框架支持**: HTML+Tailwind, React, Vue, Bootstrap, Ionic
- **设计稿支持**: 支持 Figma 设计稿导入
- **屏幕录制转代码**: 从视频录制生成交互代码
- **多模型支持**: Gemini, GPT, Claude 等主流视觉模型

## 技术栈
- 前端：TypeScript, React
- 后端：Python (FastAPI)
- AI 模型：Gemini Flash, GPT-5, Claude Opus
- 图像生成：Replicate

## 使用方法
```bash
# 前端
cd frontend && yarn install && yarn dev

# 后端
cd backend && pip install -r requirements.txt && uvicorn main:app
```

直接访问 screenshottocode.com 可在线使用。

## 最佳实践
- 使用高清晰度截图获得更好的转换效果
- 选择合适的框架（Tailwind 最通用）
- 对复杂布局分区域截图转换
- 生成后手动微调细节和交互逻辑

## 适用场景
- 快速原型开发（从设计稿到代码）
- 遗留项目 UI 重建
- 设计师与开发者协作
- 学习前端代码的最佳实践

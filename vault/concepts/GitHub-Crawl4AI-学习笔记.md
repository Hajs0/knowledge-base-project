---
title: Crawl4AI
created: 2026-06-08
tags: [github, ai, crawler, scraper, llm, python]
source: https://github.com/unclecode/crawl4ai
stars: 68007
---

# Crawl4AI

## 简介
Crawl4AI 是专为 LLM 设计的开源网页爬虫和抓取工具，能将网页内容转换为 LLM 友好的格式。

## 核心功能
- **LLM 友好输出**: 自动将网页转为干净的 Markdown，适合 RAG 和 LLM 消费
- **智能提取**: 基于 CSS 选择器、XPath 或 LLM 的内容提取
- **批量爬取**: 支持并发爬取多个 URL
- **JavaScript 渲染**: 内置浏览器引擎处理动态页面
- **会话管理**: 支持登录态保持和 Cookie 管理
- **媒体提取**: 自动提取图片、视频、音频等媒体内容

## 技术栈
- 语言：Python
- 依赖：Playwright (浏览器自动化), BeautifulSoup
- 输出格式：Markdown, JSON

## 使用方法
```bash
pip install crawl4ai
crawl4ai-setup  # 安装浏览器依赖
```

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://example.com")
        print(result.markdown)  # 获取 Markdown 格式内容

asyncio.run(main())
```

## 最佳实践
- 使用 CSS 选择器精确定位需要的内容区域
- 配置合适的等待时间处理动态加载内容
- 使用批量模式爬取大量页面提升效率
- 结合 LLM 做内容摘要和结构化提取

## 适用场景
- RAG 系统的知识源数据采集
- 竞品网站内容监控和分析
- 大规模网页数据采集
- 将网页内容转为 LLM 可消费的格式

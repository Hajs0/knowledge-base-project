---
title: MarkItDown
created: 2026-06-08
tags: [github, document, markdown, converter, python]
source: https://github.com/microsoft/markitdown
stars: 147171
---

# MarkItDown

## 简介
微软开源的 Python 工具，用于将各种文件和办公文档转换为 Markdown 格式，特别适合 LLM 和 RAG 场景。

## 核心功能
- **多格式支持**: PDF, Word, Excel, PowerPoint, 图片, HTML, JSON, CSV, 音频等
- **OCR 支持**: 图片中的文字识别
- **表格保留**: 智能保留文档中的表格结构
- **元数据提取**: 提取文档元信息
- **插件系统**: 支持自定义转换插件
- **LLM 集成**: 可结合 LLM 做图片描述

## 技术栈
- 语言：Python
- 依赖：pdfplumber, python-docx, openpyxl, beautifulsoup4
- 可选：Azure Document Intelligence, Tesseract OCR

## 使用方法
```bash
pip install markitdown
```

```python
from markitdown import MarkItDown

md = MarkItDown()

# 转换 PDF
result = md.convert("document.pdf")
print(result.text_content)

# 转换 Word
result = md.convert("report.docx")
print(result.text_content)

# 转换图片（需要 LLM 支持）
result = md.convert("screenshot.png")
print(result.text_content)
```

```bash
# 命令行使用
markitdown document.pdf -o output.md
```

## 最佳实践
- 对于扫描版 PDF，启用 OCR 或 Azure Document Intelligence
- 处理 Excel 时，指定 sheet 名称获取特定工作表
- 批量转换时使用 Python API 而非命令行
- 与 LlamaIndex/LangChain 集成作为文档加载器

## 适用场景
- RAG 系统的文档预处理（转为 Markdown 后向量化）
- 文档迁移和格式统一
- 批量文档内容提取
- LLM 输入的文档准备

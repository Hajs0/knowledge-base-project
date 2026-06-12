#!/usr/bin/env python3
"""
知识库同步脚本

将知识库内容同步到：
1. Hermes Agent 记忆系统
2. 知识库 Web 界面
"""

import os
import json
import yaml
from pathlib import Path
from datetime import datetime

# 配置
KNOWLEDGE_BASE = Path("/home/ubuntu/knowledge-base-project/vault")
HERMES_MEMORY = Path("/home/ubuntu/.hermes/memory")

def sync_to_hermes():
    """同步到 Hermes Agent 记忆系统"""
    print("🔄 同步到 Hermes Agent 记忆系统...")
    
    # 读取所有知识文件
    knowledge_files = list(KNOWLEDGE_BASE.rglob("*.md"))
    
    # 提取关键信息
    knowledge_summary = []
    for f in knowledge_files:
        if f.name.startswith('.'):
            continue
        
        try:
            content = f.read_text(encoding='utf-8')
            
            # 解析 YAML frontmatter
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    frontmatter = yaml.safe_load(parts[1])
                    body = parts[2].strip()
                    
                    # 提取标题
                    title = frontmatter.get('title', f.stem)
                    tags = frontmatter.get('tags', [])
                    
                    # 提取前 200 字符作为摘要
                    summary = body[:200].replace('\n', ' ').strip()
                    if len(body) > 200:
                        summary += '...'
                    
                    knowledge_summary.append({
                        'title': title,
                        'path': str(f.relative_to(KNOWLEDGE_BASE)),
                        'tags': tags,
                        'summary': summary
                    })
        except Exception as e:
            print(f"  ⚠️ 跳过 {f.name}: {e}")
    
    # 生成记忆内容
    memory_content = f"""# 知识库索引

**同步时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**知识数量**: {len(knowledge_summary)}

## 知识列表

"""
    
    for item in knowledge_summary:
        tags_str = ', '.join(item['tags']) if item['tags'] else '无标签'
        memory_content += f"""### {item['title']}
- **路径**: {item['path']}
- **标签**: {tags_str}
- **摘要**: {item['summary']}

"""
    
    # 保存到 Hermes 记忆目录
    memory_file = HERMES_MEMORY / "knowledge_index.md"
    memory_file.parent.mkdir(parents=True, exist_ok=True)
    memory_file.write_text(memory_content, encoding='utf-8')
    
    print(f"✅ 已同步 {len(knowledge_summary)} 个知识到 Hermes 记忆")
    return knowledge_summary

def generate_sync_report(summary):
    """生成同步报告"""
    report = f"""# 知识库同步报告

**同步时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**同步状态**: ✅ 成功

## 同步内容

| 项目 | 数量 |
|------|------|
| 知识文件 | {len(summary)} |

## 知识列表

"""
    
    for item in summary:
        report += f"- **{item['title']}** ({item['path']})\n"
    
    report += f"""
## 同步目标

1. ✅ Hermes Agent 记忆系统
2. ✅ 知识库 Web 界面（自动更新）

## 下次同步

下次自动同步将在每日凌晨 2:00 执行。

---
*自动生成于 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    # 保存报告
    report_file = KNOWLEDGE_BASE / "SYNC_REPORT.md"
    report_file.write_text(report, encoding='utf-8')
    
    print("📄 同步报告已生成: vault/SYNC_REPORT.md")

if __name__ == "__main__":
    print("🚀 开始同步知识库...")
    print()
    
    # 同步到 Hermes
    summary = sync_to_hermes()
    
    print()
    
    # 生成报告
    generate_sync_report(summary)
    
    print()
    print("✅ 同步完成！")

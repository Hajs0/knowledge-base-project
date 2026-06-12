#!/usr/bin/env python3
"""
记忆系统 - 核心模块

基于 LLM Wiki 模式的记忆管理系统
支持短期/长期/事实/程序四种记忆类型
"""

import os
import json
import yaml
import hashlib
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum

# 记忆类型枚举
class MemoryType(Enum):
    SHORT_TERM = "short_term"    # 短期记忆（会话内）
    LONG_TERM = "long_term"      # 长期记忆（跨会话）
    FACTUAL = "factual"          # 事实记忆（客观事实）
    PROCEDURAL = "procedural"    # 程序记忆（技能工作流）

# 记忆条目数据类
@dataclass
class MemoryEntry:
    id: str                      # 唯一标识
    title: str                   # 标题
    content: str                 # 内容
    type: MemoryType             # 记忆类型
    tags: List[str]              # 标签
    created: str                 # 创建时间
    updated: str                 # 更新时间
    confidence: float            # 置信度 (0-1)
    sources: List[str]           # 来源
    related: List[str]           # 相关记忆
    metadata: Dict[str, Any]     # 元数据

# 记忆管理器
class MemoryManager:
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.memory_path = self.vault_path / "memory"
        self.index_path = self.vault_path / ".index" / "memory.json"
        self._ensure_dirs()
        self._load_index()

    def _ensure_dirs(self):
        """确保目录存在"""
        for mem_type in MemoryType:
            (self.memory_path / mem_type.value).mkdir(parents=True, exist_ok=True)
        self.index_path.parent.mkdir(parents=True, exist_ok=True)

    def _load_index(self):
        """加载索引"""
        if self.index_path.exists():
            with open(self.index_path, 'r', encoding='utf-8') as f:
                self.index = json.load(f)
        else:
            self.index = {
                "memories": {},
                "tags": {},
                "types": {},
                "links": {}
            }

    def _save_index(self):
        """保存索引"""
        with open(self.index_path, 'w', encoding='utf-8') as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def _generate_id(self, title: str, content: str) -> str:
        """生成唯一 ID"""
        text = f"{title}:{content}:{datetime.now().isoformat()}"
        return hashlib.md5(text.encode()).hexdigest()[:12]

    def _generate_markdown(self, entry: MemoryEntry) -> str:
        """生成 Markdown 格式"""
        frontmatter = {
            "title": entry.title,
            "created": entry.created,
            "updated": entry.updated,
            "type": entry.type.value,
            "tags": entry.tags,
            "confidence": entry.confidence,
            "sources": entry.sources,
            "related": entry.related,
        }

        # 添加元数据
        if entry.metadata:
            frontmatter.update(entry.metadata)

        # 生成 YAML frontmatter
        yaml_str = yaml.dump(frontmatter, allow_unicode=True, default_flow_style=False)

        # 生成内容
        content = f"---\n{yaml_str}---\n\n"
        content += f"# {entry.title}\n\n"
        content += entry.content

        # 添加相关记忆链接
        if entry.related:
            content += "\n\n## 相关记忆\n\n"
            for related_id in entry.related:
                content += f"- [[{related_id}]]\n"

        return content

    def _parse_markdown(self, file_path: Path) -> Optional[MemoryEntry]:
        """解析 Markdown 文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 解析 YAML frontmatter
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    yaml_str = parts[1].strip()
                    frontmatter = yaml.safe_load(yaml_str)

                    # 提取内容（去掉标题）
                    body = parts[2].strip()
                    lines = body.split('\n')
                    content_lines = []
                    for line in lines:
                        if line.startswith('# '):
                            continue
                        content_lines.append(line)
                    body = '\n'.join(content_lines).strip()

                    # 创建 MemoryEntry
                    return MemoryEntry(
                        id=file_path.stem,
                        title=frontmatter.get('title', file_path.stem),
                        content=body,
                        type=MemoryType(frontmatter.get('type', 'factual')),
                        tags=frontmatter.get('tags', []),
                        created=frontmatter.get('created', ''),
                        updated=frontmatter.get('updated', ''),
                        confidence=frontmatter.get('confidence', 0.8),
                        sources=frontmatter.get('sources', []),
                        related=frontmatter.get('related', []),
                        metadata={k: v for k, v in frontmatter.items()
                                 if k not in ['title', 'created', 'updated', 'type', 'tags',
                                             'confidence', 'sources', 'related']}
                    )
        except Exception as e:
            print(f"解析文件失败 {file_path}: {e}")
        return None

    def remember(self, title: str, content: str, memory_type: MemoryType = MemoryType.FACTUAL,
                 tags: List[str] = None, confidence: float = 0.8,
                 sources: List[str] = None, related: List[str] = None,
                 metadata: Dict[str, Any] = None) -> str:
        """创建新记忆"""
        # 生成 ID
        memory_id = self._generate_id(title, content)

        # 创建记忆条目
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = MemoryEntry(
            id=memory_id,
            title=title,
            content=content,
            type=memory_type,
            tags=tags or [],
            created=now,
            updated=now,
            confidence=confidence,
            sources=sources or [],
            related=related or [],
            metadata=metadata or {}
        )

        # 生成 Markdown
        markdown = self._generate_markdown(entry)

        # 保存文件
        file_path = self.memory_path / memory_type.value / f"{memory_id}.md"
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(markdown)

        # 更新索引
        self.index["memories"][memory_id] = {
            "title": title,
            "type": memory_type.value,
            "tags": tags or [],
            "created": now,
            "updated": now,
            "confidence": confidence
        }

        # 更新标签索引
        for tag in (tags or []):
            if tag not in self.index["tags"]:
                self.index["tags"][tag] = []
            self.index["tags"][tag].append(memory_id)

        # 更新类型索引
        type_key = memory_type.value
        if type_key not in self.index["types"]:
            self.index["types"][type_key] = []
        self.index["types"][type_key].append(memory_id)

        # 更新链接索引
        for related_id in (related or []):
            if memory_id not in self.index["links"]:
                self.index["links"][memory_id] = []
            self.index["links"][memory_id].append(related_id)

            # 反向链接
            if related_id not in self.index["links"]:
                self.index["links"][related_id] = []
            self.index["links"][related_id].append(memory_id)

        # 保存索引
        self._save_index()

        print(f"记忆已保存: {memory_id} ({title})")
        return memory_id

    def recall(self, query: str, memory_type: MemoryType = None,
               tags: List[str] = None, limit: int = 10) -> List[MemoryEntry]:
        """检索记忆"""
        results = []

        # 搜索所有记忆文件
        for mem_type in MemoryType:
            if memory_type and mem_type != memory_type:
                continue

            type_path = self.memory_path / mem_type.value
            if not type_path.exists():
                continue

            for file_path in type_path.glob("*.md"):
                entry = self._parse_markdown(file_path)
                if not entry:
                    continue

                # 标签过滤
                if tags and not any(tag in entry.tags for tag in tags):
                    continue

                # 内容匹配（简单文本匹配）
                if query.lower() in entry.title.lower() or query.lower() in entry.content.lower():
                    results.append(entry)

                if len(results) >= limit:
                    break

        return results

    def get(self, memory_id: str) -> Optional[MemoryEntry]:
        """获取单个记忆"""
        # 在所有类型目录中查找
        for mem_type in MemoryType:
            file_path = self.memory_path / mem_type.value / f"{memory_id}.md"
            if file_path.exists():
                return self._parse_markdown(file_path)
        return None

    def update(self, memory_id: str, content: str = None, tags: List[str] = None,
               confidence: float = None, related: List[str] = None) -> bool:
        """更新记忆"""
        entry = self.get(memory_id)
        if not entry:
            return False

        # 更新内容
        if content:
            entry.content = content
        if tags:
            entry.tags = tags
        if confidence:
            entry.confidence = confidence
        if related:
            entry.related = related

        # 更新时间
        entry.updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # 重新生成 Markdown
        markdown = self._generate_markdown(entry)

        # 保存文件
        file_path = self.memory_path / entry.type.value / f"{memory_id}.md"
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(markdown)

        # 更新索引
        if memory_id in self.index["memories"]:
            self.index["memories"][memory_id].update({
                "updated": entry.updated,
                "tags": entry.tags,
                "confidence": entry.confidence
            })
            self._save_index()

        return True

    def forget(self, memory_id: str) -> bool:
        """删除记忆"""
        entry = self.get(memory_id)
        if not entry:
            return False

        # 删除文件
        file_path = self.memory_path / entry.type.value / f"{memory_id}.md"
        if file_path.exists():
            file_path.unlink()

        # 从索引中移除
        if memory_id in self.index["memories"]:
            del self.index["memories"][memory_id]

        # 从标签索引中移除
        for tag in entry.tags:
            if tag in self.index["tags"]:
                self.index["tags"][tag] = [
                    mid for mid in self.index["tags"][tag] if mid != memory_id
                ]

        # 从类型索引中移除
        type_key = entry.type.value
        if type_key in self.index["types"]:
            self.index["types"][type_key] = [
                mid for mid in self.index["types"][type_key] if mid != memory_id
            ]

        # 从链接索引中移除
        if memory_id in self.index["links"]:
            for related_id in self.index["links"][memory_id]:
                if related_id in self.index["links"]:
                    self.index["links"][related_id] = [
                        mid for mid in self.index["links"][related_id] if mid != memory_id
                    ]
            del self.index["links"][memory_id]

        self._save_index()
        return True

    def list_memories(self, memory_type: MemoryType = None,
                      tags: List[str] = None) -> List[Dict]:
        """列出所有记忆"""
        results = []

        for mid, info in self.index["memories"].items():
            # 类型过滤
            if memory_type and info["type"] != memory_type.value:
                continue

            # 标签过滤
            if tags and not any(tag in info["tags"] for tag in tags):
                continue

            results.append({
                "id": mid,
                **info
            })

        return results

    def get_related(self, memory_id: str) -> List[MemoryEntry]:
        """获取相关记忆"""
        related_ids = self.index["links"].get(memory_id, [])
        return [self.get(mid) for mid in related_ids if self.get(mid)]

    def get_stats(self) -> Dict:
        """获取统计信息"""
        return {
            "total": len(self.index["memories"]),
            "by_type": {k: len(v) for k, v in self.index["types"].items()},
            "tags": len(self.index["tags"]),
            "links": sum(len(v) for v in self.index["links"].values()) // 2
        }


# 测试代码
if __name__ == "__main__":
    # 创建记忆管理器
    manager = MemoryManager("/home/ubuntu/knowledge-base/vault")

    # 测试创建记忆
    mid1 = manager.remember(
        title="用户偏好",
        content="用户偏好简洁直接的回复，使用中文沟通",
        memory_type=MemoryType.FACTUAL,
        tags=["user", "preference"],
        confidence=0.9
    )

    mid2 = manager.remember(
        title="Python 编程习惯",
        content="用户喜欢使用 Python 3.10+，偏好 FastAPI 框架",
        memory_type=MemoryType.PROCEDURAL,
        tags=["user", "coding", "python"],
        confidence=0.85,
        related=[mid1]
    )

    # 测试检索记忆
    results = manager.recall("Python")
    print(f"检索到 {len(results)} 条记忆")

    # 测试获取统计
    stats = manager.get_stats()
    print(f"统计: {stats}")

    print("测试完成")

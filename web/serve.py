#!/usr/bin/env python3
"""
知识库 Web 服务器

提供知识库和记忆系统的 Web 访问
"""

import http.server
import socketserver
import json
import os
import yaml
from pathlib import Path
from urllib.parse import urlparse, parse_qs

# 导入记忆管理器
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from memory_manager import MemoryManager, MemoryType

# 配置
BASE_DIR = Path(__file__).parent.parent
VAULT_DIR = BASE_DIR / "vault"
WEB_DIR = BASE_DIR / "web"

class KnowledgeBaseHandler(http.server.SimpleHTTPRequestHandler):
    """知识库请求处理器"""

    def __init__(self, *args, **kwargs):
        self.memory_manager = MemoryManager(str(VAULT_DIR))
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def do_GET(self):
        """处理 GET 请求"""
        parsed = urlparse(self.path)
        path = parsed.path

        # API 端点
        if path == '/api/memories':
            self._handle_list_memories(parsed)
        elif path == '/api/memories/stats':
            self._handle_stats()
        elif path == '/api/notes':
            self._handle_list_notes()
        elif path == '/api/graph':
            self._handle_graph()
        elif path == '/api/tags':
            self._handle_get_tags()
        elif path == '/api/timeline':
            self._handle_get_timeline()
        elif path == '/api/stats':
            self._handle_get_stats()
        elif path == '/api/links':
            self._handle_get_links()
        elif path.startswith('/api/memories/'):
            memory_id = path.split('/')[-1]
            self._handle_get_memory(memory_id)
        elif path.startswith('/api/notes/'):
            note_path = path[11:]
            self._handle_get_note(note_path)
        else:
            # 默认行为：提供静态文件
            super().do_GET()

    def do_POST(self):
        """处理 POST 请求"""
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8')

        try:
            data = json.loads(body) if body else {}
        except json.JSONDecodeError:
            data = {}

        if self.path == '/api/memories':
            self._handle_create_memory(data)
        elif self.path == '/api/memories/search':
            self._handle_search_memories(data)
        else:
            self.send_error(404, "Not Found")

    def do_DELETE(self):
        """处理 DELETE 请求"""
        if self.path.startswith('/api/memories/'):
            memory_id = self.path.split('/')[-1]
            self._handle_delete_memory(memory_id)
        else:
            self.send_error(404, "Not Found")

    def do_OPTIONS(self):
        """处理 OPTIONS 请求（CORS 预检）"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def _handle_list_memories(self, parsed):
        """列出所有记忆"""
        params = parse_qs(parsed.query)
        memory_type = params.get('type', [None])[0]
        tags = params.get('tags', [None])[0]

        mem_type = MemoryType(memory_type) if memory_type else None
        tag_list = tags.split(',') if tags else None

        memories = self.memory_manager.list_memories(mem_type, tag_list)
        self._send_json({"memories": memories})

    def _handle_get_memory(self, memory_id):
        """获取单个记忆"""
        memory = self.memory_manager.get(memory_id)
        if memory:
            self._send_json({
                "id": memory.id,
                "title": memory.title,
                "content": memory.content,
                "type": memory.type.value,
                "tags": memory.tags,
                "created": memory.created,
                "updated": memory.updated,
                "confidence": memory.confidence
            })
        else:
            self.send_error(404, "Memory not found")

    def _handle_create_memory(self, data):
        """创建新记忆"""
        try:
            memory_type = MemoryType(data.get('type', 'factual'))
            memory_id = self.memory_manager.remember(
                title=data['title'],
                content=data['content'],
                memory_type=memory_type,
                tags=data.get('tags', []),
                confidence=data.get('confidence', 0.8)
            )
            self._send_json({"id": memory_id, "status": "created"})
        except Exception as e:
            self.send_error(400, str(e))

    def _handle_delete_memory(self, memory_id):
        """删除记忆"""
        success = self.memory_manager.forget(memory_id)
        if success:
            self._send_json({"status": "deleted"})
        else:
            self.send_error(404, "Memory not found")

    def _handle_search_memories(self, data):
        """搜索记忆"""
        query = data.get('query', '')
        memory_type = data.get('type')
        tags = data.get('tags')

        mem_type = MemoryType(memory_type) if memory_type else None
        tag_list = tags if tags else None

        results = self.memory_manager.recall(query, mem_type, tag_list)
        self._send_json({
            "results": [
                {
                    "id": r.id,
                    "title": r.title,
                    "content": r.content[:200] + "..." if len(r.content) > 200 else r.content,
                    "type": r.type.value,
                    "tags": r.tags,
                    "confidence": r.confidence
                }
                for r in results
            ]
        })

    def _handle_stats(self):
        """获取统计信息"""
        stats = self.memory_manager.get_stats()
        self._send_json(stats)

    def _handle_list_notes(self):
        """列出所有笔记"""
        notes = []
        if VAULT_DIR.exists():
            for md_file in VAULT_DIR.rglob("*.md"):
                relative_path = md_file.relative_to(VAULT_DIR)
                notes.append({
                    "path": str(relative_path),
                    "name": md_file.stem,
                    "size": md_file.stat().st_size,
                    "modified": md_file.stat().st_mtime
                })
        self._send_json({"notes": notes})

    def _handle_get_note(self, note_path):
        """获取笔记内容"""
        from urllib.parse import unquote
        decoded_path = unquote(note_path)
        full_path = VAULT_DIR / decoded_path
        if full_path.exists() and full_path.suffix == '.md':
            content = full_path.read_text(encoding='utf-8')
            self._send_json({"path": decoded_path, "content": content})
        else:
            self.send_error(404, "Note not found")

    def _handle_graph(self):
        """获取知识图谱数据"""
        nodes = []
        links = []
        title_to_path = {}
        
        # 读取所有知识文件
        if VAULT_DIR.exists():
            # 第一遍：收集所有节点和标题映射
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    relative_path = str(md_file.relative_to(VAULT_DIR))
                    
                    title = md_file.stem
                    tags = []
                    related = []
                    
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                title = frontmatter.get('title', title)
                                tags = frontmatter.get('tags', [])
                                related = frontmatter.get('related', [])
                    
                    # 确定类别
                    category = 'other'
                    if 'ai' in tags or 'rag' in tags or 'llm' in tags:
                        category = 'ai'
                    elif 'hermes' in tags or 'agent' in tags:
                        category = 'hermes'
                    elif 'github' in tags:
                        category = 'github'
                    elif 'tool' in tags or 'database' in tags:
                        category = 'tool'
                    elif 'spring' in tags or 'java' in tags:
                        category = 'spring'
                    elif 'pkm' in tags or 'obsidian' in tags:
                        category = 'pkm'
                    
                    nodes.append({
                        'id': relative_path,
                        'label': title[:20],
                        'category': category,
                        'path': relative_path
                    })
                    title_to_path[title] = relative_path
                    title_to_path[md_file.stem] = relative_path
                    
                    for rel in related:
                        links.append({
                            'source': relative_path,
                            'target': rel
                        })
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
            
            # 第二遍：规范化链接 target（标题 -> 路径）
            valid_ids = {n['id'] for n in nodes}
            normalized_links = []
            for link in links:
                target = link['target']
                if target not in valid_ids:
                    target = title_to_path.get(target, target)
                if target in valid_ids and link['source'] != target:
                    normalized_links.append({
                        'source': link['source'],
                        'target': target
                    })
            links = normalized_links
        
        self._send_json({"nodes": nodes, "links": links})

    def _send_json(self, data):
        """发送 JSON 响应"""
        response = json.dumps(data, ensure_ascii=False, indent=2)
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', len(response.encode('utf-8')))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))

    def _handle_get_tags(self):
        """获取所有标签及其计数"""
        tags_count = {}
        if VAULT_DIR.exists():
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                tags = frontmatter.get('tags', [])
                                for tag in tags:
                                    tags_count[tag] = tags_count.get(tag, 0) + 1
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
        
        # 转换为列表格式
        tags_list = [{"tag": tag, "count": count} for tag, count in tags_count.items()]
        tags_list.sort(key=lambda x: x["count"], reverse=True)
        
        self._send_json({"tags": tags_list})

    def _handle_get_timeline(self):
        """获取时间线数据"""
        timeline = []
        if VAULT_DIR.exists():
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    created = None
                    title = md_file.stem
                    
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                created = frontmatter.get('created')
                                title = frontmatter.get('title', title)
                    
                    # 如果没有创建时间，使用文件修改时间
                    if not created:
                        from datetime import datetime
                        created = datetime.fromtimestamp(md_file.stat().st_mtime).strftime('%Y-%m-%d')
                    elif not isinstance(created, str):
                        created = str(created)
                    
                    timeline.append({
                        "path": str(md_file.relative_to(VAULT_DIR)),
                        "title": title,
                        "created": created,
                        "size": md_file.stat().st_size
                    })
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
        
        # 按创建时间排序
        timeline.sort(key=lambda x: x["created"], reverse=True)
        
        self._send_json({"timeline": timeline})

    def _handle_get_stats(self):
        """获取知识库统计信息"""
        stats = {
            "total_notes": 0,
            "total_size": 0,
            "categories": {},
            "tags_count": 0,
            "recent_notes": []
        }
        
        if VAULT_DIR.exists():
            notes = []
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    stats["total_notes"] += 1
                    stats["total_size"] += md_file.stat().st_size
                    
                    content = md_file.read_text(encoding='utf-8')
                    category = 'other'
                    tags = []
                    
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                tags = frontmatter.get('tags', [])
                                # 根据标签确定类别
                                if 'ai' in tags or 'rag' in tags or 'llm' in tags:
                                    category = 'ai'
                                elif 'hermes' in tags or 'agent' in tags:
                                    category = 'hermes'
                                elif 'github' in tags:
                                    category = 'github'
                                elif 'tool' in tags or 'database' in tags:
                                    category = 'tool'
                                elif 'spring' in tags or 'java' in tags:
                                    category = 'spring'
                                elif 'pkm' in tags or 'obsidian' in tags:
                                    category = 'pkm'
                    
                    stats["categories"][category] = stats["categories"].get(category, 0) + 1
                    
                    # 收集最近笔记
                    notes.append({
                        "path": str(md_file.relative_to(VAULT_DIR)),
                        "title": md_file.stem,
                        "modified": md_file.stat().st_mtime,
                        "size": md_file.stat().st_size
                    })
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
            
            # 统计标签总数
            all_tags = set()
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                tags = frontmatter.get('tags', [])
                                all_tags.update(tags)
                except Exception as e:
                    pass
            stats["tags_count"] = len(all_tags)
            
            # 获取最近修改的5个笔记
            notes.sort(key=lambda x: x["modified"], reverse=True)
            stats["recent_notes"] = notes[:5]
        
        self._send_json(stats)

    def _handle_get_links(self):
        """获取双向链接关系"""
        links = []
        notes = {}
        
        if VAULT_DIR.exists():
            # 首先收集所有笔记
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    title = md_file.stem
                    
                    if content.startswith('---'):
                        parts = content.split('---', 2)
                        if len(parts) >= 3:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter:
                                title = frontmatter.get('title', title)
                    
                    relative_path = str(md_file.relative_to(VAULT_DIR))
                    notes[relative_path] = {
                        "path": relative_path,
                        "title": title
                    }
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
            
            # 然后查找双向链接
            for md_file in VAULT_DIR.rglob("*.md"):
                if md_file.name.startswith('.'):
                    continue
                try:
                    content = md_file.read_text(encoding='utf-8')
                    relative_path = str(md_file.relative_to(VAULT_DIR))
                    
                    # 查找 [[wiki links]]
                    import re
                    wiki_links = re.findall(r'\[\[(.*?)\]\]', content)
                    for link in wiki_links:
                        # 处理链接格式：[[title]] or [[path|title]]
                        link_path = link.split('|')[0].strip()
                        if link_path in notes:
                            links.append({
                                "source": relative_path,
                                "target": link_path,
                                "type": "wiki"
                            })
                    
                    # 查找 [markdown links](path)
                    md_links = re.findall(r'\[.*?\]\((.*?)\)', content)
                    for link in md_links:
                        if link.endswith('.md') and link in notes:
                            links.append({
                                "source": relative_path,
                                "target": link,
                                "type": "markdown"
                            })
                except Exception as e:
                    print(f"Error processing {md_file}: {e}")
        
        self._send_json({"links": links, "notes": notes})

    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[知识库] {self.client_address[0]} - {format % args}")


def main():
    """主函数"""
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

    with socketserver.TCPServer(("", port), KnowledgeBaseHandler) as httpd:
        print(f"""
╔════════════════════════════════════════════════════════════╗
║            📚 知识库 + 记忆系统 Web 服务器                 ║
╠════════════════════════════════════════════════════════════╣
║  访问地址: http://0.0.0.0:{port}                            ║
║  知识图谱: http://0.0.0.0:{port}/graph.html                 ║
║  知识库路径: {str(VAULT_DIR):<43}║
║  按 Ctrl+C 停止服务器                                     ║
╚════════════════════════════════════════════════════════════╝
        """)

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务器已停止")
            httpd.shutdown()


if __name__ == "__main__":
    main()

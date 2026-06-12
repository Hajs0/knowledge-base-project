---
title: jc
created: 2026-06-01
tags: [github, cli, devtools, json, automation]
source: https://github.com/kellyjonbrazil/jc
stars: 8600+
---

# jc

## 简介
将 CLI 命令输出（arp, df, ps, ls 等）转换为 JSON/YAML/Dict 的工具，让 shell 数据可结构化处理。

## 核心功能
- **100+ 解析器**: 覆盖常用命令（arp, curl, df, docker, ps, ping, ls, mount 等）
- **文件解析**: CSV, INI, XML, YAML, JSONL 等格式
- **Magic 语法**: `jc arp` 直接替代 `arp` 命令
- **管道模式**: `ps aux | jc --ps`
- **流式处理**: 支持流式 JSON 输出
- **Python 库**: 可作为 Python 库导入使用
- **跨平台**: Linux, macOS, Windows, BSD

## 技术栈
- 语言：Python
- 安装：pip / apt / brew

## 使用方法
```bash
# 安装
pip install jc

# Magic 语法（直接替代命令）
jc arp
jc df
jc ls -la

# 管道模式
ps aux | jc --ps
cat /etc/hosts | jc --hosts
dig example.com | jc --dig

# 结合 jq 过滤
jc df | jq '.[] | select(.mount_point == "/")'
jc ps | jq '.[] | select(.mem_percent > 5)'

# Python 库
import jc
result = jc.parse('ps', ps_output_string)
```

## 最佳实践
- **结合 jq 使用**: jc 负责结构化，jq 负责过滤和转换
- **Magic 语法优先**: 比管道模式更简洁
- **自动化脚本**: 在 shell 脚本中用 jc 替代 awk/sed 解析
- **监控告警**: 解析系统命令输出，配合 jq 提取关键指标

## 适用场景
- Shell 脚本中需要结构化数据时
- DevOps 自动化（解析 docker, systemctl 等输出）
- 系统监控和告警
- 将 CLI 输出导入数据库或 API
- 数据管道中的 ETL 步骤

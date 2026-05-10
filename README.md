# Conversation Miner - Session Graph

<div align="center">

**会话知识图谱挖掘工具**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-green.svg)](https://openclaw.ai)

[English](#english) | [中文](#中文)

</div>

---

## English

### 📖 Overview

**Conversation Miner - Session Graph** is an intelligent tool that automatically extracts entities and relationships from conversation sessions to build a structured knowledge graph. It provides powerful search and query capabilities for archived conversation content.

### ✨ Features

#### Knowledge Graph
- 📊 View graph statistics (entities, relations, type distribution)
- 🔍 List all entities or filter by type
- 🔗 Query entity relationships
- 🌐 Get neighbor nodes (multi-hop support)
- 📤 Export complete graph

#### Session Storage Management
- 📦 View storage status (sessions, compressed, archived)
- 📋 List recent sessions
- 🔎 Search session content by keyword
- 🗂️ Manage session files

#### Session Compression/Archive
- 📜 View compressed session list
- 📚 View archived session list
- 🔍 Search archived content
- 📈 View compression/archive statistics

### 🚀 Quick Start

#### Installation

```bash
# Clone to OpenClaw skills directory
git clone https://github.com/quick123-666/conversation-miner-session-graph-anonymized.git ~/.openclaw/skills/conversation-miner-session-graph-anonymized
```

#### Usage

```bash
# View graph statistics
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/conversation_miner_query.py stats

# Search sessions
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/conversation_miner_query.py search "keyword"

# View storage status
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/storage_manager.py status

# List recent sessions
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/storage_manager.py list 10
```

### 📁 Project Structure

```
conversation-miner-session-graph-anonymized/
├── README.md                          # This file
├── SKILL.md                           # OpenClaw skill definition
├── .gitignore                         # Git ignore rules
└── scripts/
    ├── conversation_miner_query.py    # Query tool
    ├── storage_manager.py             # Storage management
    └── anonymize.py                   # Data anonymization
```

### 📊 Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| `stats` | Graph statistics | `python script.py stats` |
| `list` | List entities | `python script.py list --type Person` |
| `query <name>` | Query entity | `python script.py query "OpenClaw"` |
| `search <keyword>` | Search sessions | `python script.py search "GitHub"` |
| `compressed` | View compressed | `python script.py compressed` |
| `archived` | View archived | `python script.py archived` |
| `archive-stats` | Archive statistics | `python script.py archive-stats` |

### ⏰ Scheduled Tasks

| Task | Schedule | Function |
|------|----------|----------|
| `conversation-miner-check-hourly` | Every hour (:00) | Check session and graph status |
| `conversation-miner-builder-hourly` | Every hour (:15) | Incremental graph building |

### 🔐 Privacy & Security

This is an **anonymized version**. All sensitive information has been removed:
- ✅ GitHub Tokens → `[GITHUB_TOKEN_REDACTED]`
- ✅ Wallet Addresses → `[WALLET_ADDRESS_REDACTED]`
- ✅ Mnemonic Phrases → `[MNEMONIC_REDACTED]`

**Safe to share and distribute.**

### 📝 Data Storage

| Data Type | Location |
|-----------|----------|
| Graph Data | `~/.qclaw/workspace/graph_memory/knowledge_graph.json` |
| Session Files | `~/.openclaw/agents/main/sessions/*.jsonl` |
| Compress State | `~/.qclaw/workspace/session_compress_state.json` |
| Archive State | `~/.qclaw/workspace/session_archiver_state.json` |

### 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 中文

### 📖 简介

**会话知识图谱挖掘工具** 是一个智能工具，可自动从对话会话中提取实体和关系，构建结构化知识图谱。提供强大的归档会话内容搜索和查询功能。

### ✨ 功能特性

#### 知识图谱
- 📊 查看图谱统计（实体数、关系数、类型分布）
- 🔍 列出所有实体或按类型筛选
- 🔗 查询实体关系
- 🌐 获取邻居节点（支持多跳）
- 📤 导出完整图谱

#### 会话存储管理
- 📦 查看存储状态（会话数、压缩数、归档数）
- 📋 列出最近会话
- 🔎 按关键词搜索会话内容
- 🗂️ 管理会话文件

#### 会话压缩/归档
- 📜 查看已压缩会话列表
- 📚 查看已归档会话列表
- 🔍 搜索归档内容
- 📈 查看压缩/归档统计

### 🚀 快速开始

#### 安装

```bash
# 克隆到 OpenClaw 技能目录
git clone https://github.com/quick123-666/conversation-miner-session-graph-anonymized.git ~/.openclaw/skills/conversation-miner-session-graph-anonymized
```

#### 使用

```bash
# 查看图谱统计
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/conversation_miner_query.py stats

# 搜索会话
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/conversation_miner_query.py search "关键词"

# 查看存储状态
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/storage_manager.py status

# 列出最近会话
python3 ~/.openclaw/skills/conversation-miner-session-graph-anonymized/scripts/storage_manager.py list 10
```

### 📁 项目结构

```
conversation-miner-session-graph-anonymized/
├── README.md                          # 本说明文件
├── SKILL.md                           # OpenClaw 技能定义
├── .gitignore                         # Git 忽略规则
└── scripts/
    ├── conversation_miner_query.py    # 查询工具
    ├── storage_manager.py             # 存储管理
    └── anonymize.py                   # 数据脱敏
```

### 📊 命令参考

| 命令 | 功能 | 示例 |
|------|------|------|
| `stats` | 图谱统计 | `python script.py stats` |
| `list` | 列出实体 | `python script.py list --type Person` |
| `query <名称>` | 查询实体 | `python script.py query "OpenClaw"` |
| `search <关键词>` | 搜索会话 | `python script.py search "GitHub"` |
| `compressed` | 查看压缩 | `python script.py compressed` |
| `archived` | 查看归档 | `python script.py archived` |
| `archive-stats` | 归档统计 | `python script.py archive-stats` |

### ⏰ 定时任务

| 任务 | 频率 | 功能 |
|------|------|------|
| `conversation-miner-check-hourly` | 每小时 0 分 | 检查会话和图谱状态 |
| `conversation-miner-builder-hourly` | 每小时 15 分 | 增量构建图谱 |

### 🔐 隐私与安全

这是**脱敏版本**，所有敏感信息已移除：
- ✅ GitHub Token → `[GITHUB_TOKEN_REDACTED]`
- ✅ 钱包地址 → `[WALLET_ADDRESS_REDACTED]`
- ✅ 助记词 → `[MNEMONIC_REDACTED]`

**可安全分享和分发。**

### 📝 数据存储

| 数据类型 | 存储位置 |
|---------|---------|
| 图谱数据 | `~/.qclaw/workspace/graph_memory/knowledge_graph.json` |
| 会话文件 | `~/.openclaw/agents/main/sessions/*.jsonl` |
| 压缩状态 | `~/.qclaw/workspace/session_compress_state.json` |
| 归档状态 | `~/.qclaw/workspace/session_archiver_state.json` |

### 🤝 贡献

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 📄 许可证

基于 MIT 许可证分发。详见 `LICENSE` 文件。

---

<div align="center">

**Made with ❤️ for OpenClaw Community**

[Report Bug](https://github.com/quick123-666/conversation-miner-session-graph-anonymized/issues) · [Request Feature](https://github.com/quick123-666/conversation-miner-session-graph-anonymized/issues)

</div>

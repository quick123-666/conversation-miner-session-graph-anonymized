---
name: conversation-miner-session-graph
description: 会话知识图谱挖掘工具。自动从会话中提取实体和关系，构建结构化知识图谱。支持查询、浏览、统计和搜索压缩/归档会话内容。触发词：查看图谱、查询实体、知识图谱、graph、查看数据库、图谱统计、会话挖掘、conversation miner。
---

# Conversation Miner - Session Graph

## 核心功能

### 知识图谱
- 查看图谱统计（实体数、关系数、类型分布）
- 列出所有实体或按类型筛选
- 查询特定实体的所有关系
- 按关系类型筛选
- 获取实体的邻居节点（支持多跳）
- 导出完整图谱内容
- **自动从会话中提取实体和关系**（每小时 15 分）

### 会话压缩/归档
- 查看已压缩的会话列表
- 查看已归档的会话列表
- 搜索归档内容（关键词）
- 查看压缩/归档统计

### 会话存储管理
- 查看存储状态（会话数、压缩数、归档数）
- 列出最近会话
- 搜索会话内容（关键词）
- 管理会话文件

### 统一搜索
- 优先搜索知识图谱（秒级响应）
- 回退搜索会话原文（精确匹配）

## 数据位置

- 图谱数据：`~/.qclaw/workspace/graph_memory/knowledge_graph.json`
- 实体索引：`~/.qclaw/workspace/graph_memory/entity_index.json`
- 会话存储：`~/.openclaw/agents/main/sessions/*.jsonl`
- 压缩状态：`~/.qclaw/workspace/session_compress_state.json`
- 归档状态：`~/.qclaw/workspace/session_archiver_state.json`

## 使用方法

### 1. 查看图谱统计

```bash
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py stats
```

输出示例：
```
实体数：2
关系数：1
实体类型：2
关系类型：1
```

### 2. 列出所有实体

```bash
# 列出全部
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py list

# 按类型筛选
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py list --type Person
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py list --type Project
```

### 3. 查询特定实体

```bash
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py query "实体名称"
```

输出示例：
```
用户 91FC --[uses]--> OpenClaw
```

### 4. 按关系类型筛选

```bash
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py relations --type uses
```

### 5. 获取邻居节点

```bash
# 一度邻居
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py neighbors "实体名称"

# 多度邻居（2 跳）
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py neighbors "实体名称" --depth 2
```

### 6. 导出完整图谱

```bash
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py export
```

### 7. 查看压缩/归档状态

```bash
# 查看已压缩的会话
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py compressed

# 查看已归档的会话
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py archived

# 搜索归档内容
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py search "关键词"

# 查看压缩/归档统计
python3 ~/.openclaw/skills/graph-viewer/scripts/graph_query.py archive-stats
```

## 实体类型

支持以下预定义类型：
- Person（人物）
- Project（项目）
- Task（任务）
- Event（事件）
- Document（文档）
- Organization（组织）
- Location（地点）
- Product（产品）

## 关系类型

常见关系类型：
- uses（使用）
- owns（拥有）
- works_on（从事）
- depends_on（依赖）
- created（创建）
- located_in（位于）
- part_of（属于）
- related_to（相关）

## 脚本参数

```
graph_query.py <command> [options]

命令:
  stats              显示图谱统计
  list               列出实体 (--type 筛选)
  query <name>       查询实体关系
  relations          列出关系 (--type 筛选)
  neighbors <name>   获取邻居 (--depth N)
  export             导出完整图谱

选项:
  --type <type>      按类型/关系类型筛选
  --depth <N>        邻居查询深度（默认 1）
  --json             输出 JSON 格式
```

## 示例场景

### 知识图谱

**场景 1：快速查看图谱状态**
```
用户：看看知识图谱里有什么
→ 执行：graph_query.py stats
→ 执行：graph_query.py list
```

**场景 2：查询某人相关的项目**
```
用户：用户 91FC 和什么项目有关？
→ 执行：graph_query.py query "用户 91FC"
```

**场景 3：查找所有项目**
```
用户：有哪些项目？
→ 执行：graph_query.py list --type Project
```

**场景 4：查看依赖关系**
```
用户：哪些东西有依赖关系？
→ 执行：graph_query.py relations --type depends_on
```

### 会话压缩/归档

**场景 5：查看已压缩的会话**
```
用户：哪些会话被压缩了？
→ 执行：graph_query.py compressed
```

**场景 6：查看已归档的会话**
```
用户：有多少会话已归档？
→ 执行：graph_query.py archived
```

**场景 7：搜索归档内容**
```
用户：搜索关于"中文输入法"的会话
→ 执行：graph_query.py search "中文输入法"
```

**场景 8：查看压缩/归档统计**
```
用户：压缩和归档的运行情况如何？
→ 执行：graph_query.py archive-stats
```

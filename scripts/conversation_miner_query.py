#!/usr/bin/env python3
"""graph_query.py - Knowledge graph query CLI for graph-viewer skill"""
import json
import argparse
import sys
from pathlib import Path

try:
    import networkx as nx
    from networkx.readwrite import json_graph
except ImportError:
    print("NetworkX not installed. Run: pip3 install networkx")
    sys.exit(1)

GRAPH_DIR = Path.home() / ".qclaw" / "workspace" / "graph_memory"
GRAPH_PATH = GRAPH_DIR / "knowledge_graph.json"
INDEX_PATH = GRAPH_DIR / "entity_index.json"

COMPRESS_STATE = Path.home() / ".qclaw" / "workspace" / "session_compress_state.json"
ARCHIVE_STATE = Path.home() / ".qclaw" / "workspace" / "session_archiver_state.json"
ARCHIVE_LOG = Path.home() / ".qclaw" / "workspace" / "session_archiver_log.jsonl"
SESSIONS_DIR = Path.home() / ".openclaw" / "agents" / "main" / "sessions"

def load_graph():
    """Load graph from files"""
    G = nx.MultiDiGraph()
    entity_index = {}
    
    if GRAPH_PATH.exists():
        with open(GRAPH_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
            G = json_graph.node_link_graph(data, multigraph=True, directed=True, edges="links")
    
    if INDEX_PATH.exists():
        with open(INDEX_PATH, 'r', encoding='utf-8') as f:
            entity_index = json.load(f)
    
    return G, entity_index

def stats(G, entity_index, as_json=False):
    """Show graph statistics"""
    if len(G.nodes) == 0:
        if as_json:
            print(json.dumps({"error": "图谱为空"}, ensure_ascii=False))
        else:
            print("图谱为空")
        return
    
    entity_types = set(G.nodes[n].get('type') for n in G.nodes)
    relation_types = set(G.edges[e].get('type') for e in G.edges)
    
    result = {
        "实体数": len(G.nodes),
        "关系数": len(G.edges),
        "实体类型": len(entity_types),
        "关系类型": len(relation_types),
        "实体类型分布": {},
        "关系类型分布": {}
    }
    
    if entity_types:
        for et in sorted(entity_types):
            count = sum(1 for n in G.nodes if G.nodes[n].get('type') == et)
            result["实体类型分布"][et] = count
    
    if relation_types:
        for rt in sorted(relation_types):
            count = sum(1 for e in G.edges if G.edges[e].get('type') == rt)
            result["关系类型分布"][rt] = count
    
    if as_json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        print(f"实体数：{result['实体数']}")
        print(f"关系数：{result['关系数']}")
        print(f"实体类型：{result['实体类型']}")
        print(f"关系类型：{result['关系类型']}")
        
        if result["实体类型分布"]:
            print(f"\n实体类型分布:")
            for et, count in result["实体类型分布"].items():
                print(f"  - {et}: {count}")
        
        if result["关系类型分布"]:
            print(f"\n关系类型分布:")
            for rt, count in result["关系类型分布"].items():
                print(f"  - {rt}: {count}")

def list_entities(G, entity_index, entity_type=None, as_json=False):
    """List entities, optionally filtered by type"""
    results = []
    
    for node_id, data in G.nodes(data=True):
        if entity_type is None or data.get('type') == entity_type:
            results.append({
                'name': data.get('name', 'unknown'),
                'type': data.get('type', 'unknown'),
                'id': node_id
            })
    
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("无实体")
            return
        print(f"实体列表 ({len(results)} 个):")
        for r in results:
            print(f"  - {r['name']} ({r['type']})")

def query_entity(G, entity_index, name, as_json=False):
    """Query relations for a specific entity"""
    if name not in entity_index:
        print(f"未找到实体：{name}")
        return
    
    node_id = entity_index[name]
    results = []
    
    # Outgoing edges
    for u, v, key, data in G.out_edges(node_id, keys=True, data=True):
        to_name = G.nodes[v].get('name', 'unknown')
        results.append({
            'direction': 'out',
            'from': name,
            'relation': data.get('type', key),
            'to': to_name
        })
    
    # Incoming edges
    for u, v, key, data in G.in_edges(node_id, keys=True, data=True):
        from_name = G.nodes[u].get('name', 'unknown')
        results.append({
            'direction': 'in',
            'from': from_name,
            'relation': data.get('type', key),
            'to': name
        })
    
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print(f"{name} 没有关系")
            return
        print(f"{name} 的关系 ({len(results)} 条):")
        for r in results:
            arrow = "-->" if r['direction'] == 'out' else "<--"
            print(f"  {r['from']} --[{r['relation']}] {arrow} {r['to']}")

def list_relations(G, entity_index, relation_type=None, as_json=False):
    """List all relations, optionally filtered by type"""
    results = []
    
    for from_id, to_id, data in G.edges(data=True):
        rel_type = data.get('type', 'unknown')
        if relation_type is None or rel_type == relation_type:
            from_name = G.nodes[from_id].get('name', 'unknown')
            to_name = G.nodes[to_id].get('name', 'unknown')
            results.append({
                'from': from_name,
                'relation': rel_type,
                'to': to_name
            })
    
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        if not results:
            print("无关系")
            return
        print(f"关系列表 ({len(results)} 条):")
        for r in results:
            print(f"  {r['from']} --[{r['relation']}]--> {r['to']}")

def get_neighbors(G, entity_index, name, depth=1, as_json=False):
    """Get neighbors within N hops"""
    if name not in entity_index:
        print(f"未找到实体：{name}")
        return
    
    node_id = entity_index[name]
    neighbors = set()
    
    if depth == 1:
        for neighbor_id in G.neighbors(node_id):
            neighbor_name = G.nodes[neighbor_id].get('name', 'unknown')
            neighbors.add(neighbor_name)
    else:
        visited = {node_id}
        queue = [(node_id, 0)]
        while queue:
            current, d = queue.pop(0)
            if d >= depth:
                continue
            for neighbor_id in G.neighbors(current):
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    neighbor_name = G.nodes[neighbor_id].get('name', 'unknown')
                    neighbors.add(neighbor_name)
                    queue.append((neighbor_id, d + 1))
    
    if as_json:
        print(json.dumps(list(neighbors), ensure_ascii=False, indent=2))
    else:
        if not neighbors:
            print(f"{name} 没有邻居节点")
            return
        print(f"{name} 的邻居 (深度={depth}):")
        for n in sorted(neighbors):
            print(f"  - {n}")

def export_graph(G, entity_index, as_json=False):
    """Export full graph as readable text"""
    if as_json:
        data = json_graph.node_link_data(G, edges="links")
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return
    
    lines = []
    
    # Stats
    lines.append(f"知识图谱统计:")
    lines.append(f"  实体数：{len(G.nodes)}")
    lines.append(f"  关系数：{len(G.edges)}")
    lines.append("")
    
    # Entities
    lines.append("=== 实体列表 ===")
    for name, node_id in sorted(entity_index.items()):
        data = G.nodes[node_id]
        lines.append(f"  - {name} ({data.get('type', 'unknown')})")
    lines.append("")
    
    # Relations
    lines.append("=== 关系列表 ===")
    for from_id, to_id, data in G.edges(data=True):
        from_name = G.nodes[from_id].get('name', 'unknown')
        to_name = G.nodes[to_id].get('name', 'unknown')
        lines.append(f"  - {from_name} --[{data.get('type', 'unknown')}]--> {to_name}")
    
    print('\n'.join(lines))

def show_compressed():
    """Show compressed sessions"""
    if not COMPRESS_STATE.exists():
        print("未找到压缩状态文件")
        return
    
    with open(COMPRESS_STATE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    sessions = data.get('compressed_sessions', [])
    last_run = data.get('last_run', 'unknown')
    
    print(f"已压缩会话：{len(sessions)}")
    print(f"最后运行：{last_run}")
    print()
    if sessions:
        print("会话列表:")
        for sid in sessions:
            # Try to get session info
            session_file = SESSIONS_DIR / f"{sid}.jsonl"
            if session_file.exists():
                size = session_file.stat().st_size
                print(f"  - {sid} ({size} bytes)")
            else:
                print(f"  - {sid} (文件已删除)")

def show_archived():
    """Show archived sessions"""
    if not ARCHIVE_STATE.exists():
        print("未找到归档状态文件")
        return
    
    with open(ARCHIVE_STATE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    sessions = data if isinstance(data, list) else []
    
    print(f"已归档会话：{len(sessions)}")
    print()
    if sessions:
        # Show first 20
        print(f"会话列表 (前 20 个):")
        for sid in sessions[:20]:
            session_file = SESSIONS_DIR / f"{sid}.jsonl"
            if session_file.exists():
                size = session_file.stat().st_size
                print(f"  - {sid} ({size} bytes)")
            else:
                print(f"  - {sid} (文件已删除)")
        if len(sessions) > 20:
            print(f"  ... 还有 {len(sessions) - 20} 个")

def search_archived(keyword):
    """Search archived content"""
    print(f"搜索归档内容：'{keyword}'")
    print()
    
    results = []
    count = 0
    
    for session_file in SESSIONS_DIR.glob("*.jsonl"):
        if ".bak" in str(session_file) or ".deleted" in str(session_file):
            continue
        
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if keyword in content:
                    count += 1
                    results.append({
                        'file': session_file.name,
                        'size': session_file.stat().st_size
                    })
        except:
            pass
    
    print(f"找到 {count} 个匹配的会话")
    if results:
        print()
        for r in results[:10]:
            print(f"  - {r['file']} ({r['size']} bytes)")
        if len(results) > 10:
            print(f"  ... 还有 {len(results) - 10} 个")

def show_archive_stats():
    """Show archive statistics"""
    print("=== 会话压缩/归档统计 ===")
    print()
    
    # Compressed
    if COMPRESS_STATE.exists():
        with open(COMPRESS_STATE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        sessions = data.get('compressed_sessions', [])
        last_run = data.get('last_run', 'unknown')
        print(f"压缩:")
        print(f"  已压缩会话数：{len(sessions)}")
        print(f"  最后运行时间：{last_run}")
    else:
        print("压缩：无数据")
    print()
    
    # Archived
    if ARCHIVE_STATE.exists():
        with open(ARCHIVE_STATE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        sessions = data if isinstance(data, list) else []
        print(f"归档:")
        print(f"  已归档会话数：{len(sessions)}")
    else:
        print("归档：无数据")
    print()
    
    # Archive log
    if ARCHIVE_LOG.exists():
        with open(ARCHIVE_LOG, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        print(f"归档日志:")
        print(f"  记录数：{len(lines)}")
        if lines:
            last = json.loads(lines[-1])
            print(f"  最近归档：{last.get('time', 'unknown')} - {last.get('session', 'unknown')} ({last.get('entries_archived', 0)} 条)")
    else:
        print("归档日志：无")

def main():
    parser = argparse.ArgumentParser(description='Knowledge graph query CLI')
    parser.add_argument('command', choices=['stats', 'list', 'query', 'relations', 'neighbors', 'export', 'compressed', 'archived', 'search', 'archive-stats'],
                        help='Command to execute')
    parser.add_argument('name', nargs='?', help='Entity name (for query/neighbors)')
    parser.add_argument('--type', dest='filter_type', help='Filter by entity type or relation type')
    parser.add_argument('--depth', type=int, default=1, help='Neighbor query depth')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    G, entity_index = load_graph()
    
    if args.command == 'stats':
        stats(G, entity_index, args.json)
    
    elif args.command == 'list':
        list_entities(G, entity_index, args.filter_type, args.json)
    
    elif args.command == 'query':
        if not args.name:
            print("Error: query requires entity name")
            sys.exit(1)
        query_entity(G, entity_index, args.name, args.json)
    
    elif args.command == 'relations':
        list_relations(G, entity_index, args.filter_type, args.json)
    
    elif args.command == 'neighbors':
        if not args.name:
            print("Error: neighbors requires entity name")
            sys.exit(1)
        get_neighbors(G, entity_index, args.name, args.depth, args.json)
    
    elif args.command == 'export':
        export_graph(G, entity_index, args.json)
    
    elif args.command == 'compressed':
        show_compressed()
    
    elif args.command == 'archived':
        show_archived()
    
    elif args.command == 'search':
        if not args.name:
            print("Error: search requires keyword")
            sys.exit(1)
        search_archived(args.name)
    
    elif args.command == 'archive-stats':
        show_archive_stats()

if __name__ == "__main__":
    main()

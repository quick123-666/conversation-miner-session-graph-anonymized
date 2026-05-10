#!/usr/bin/env python3
"""storage_manager.py - Manage session storage and archives"""
import json
from pathlib import Path
from datetime import datetime

STORAGE_DIR = Path(__file__).parent.parent / "storage"
SESSIONS_DIR = STORAGE_DIR / "sessions"
GRAPH_MEMORY_DIR = STORAGE_DIR / "graph_memory"

def get_storage_status():
    """Get storage status summary"""
    status = {
        "timestamp": datetime.now().isoformat(),
        "sessions": {
            "total": 0,
            "compressed": 0,
            "archived": 0
        },
        "graph": {
            "entities": 0,
            "relations": 0
        }
    }
    
    # Count sessions
    if SESSIONS_DIR.exists():
        session_files = list(SESSIONS_DIR.glob("*.jsonl"))
        status["sessions"]["total"] = len([f for f in session_files if not f.name.endswith(('.bak', '.deleted', '.lock'))])
    
    # Count compressed
    compress_state = STORAGE_DIR / "session_compress_state.json"
    if compress_state.exists():
        data = json.loads(compress_state.read_text())
        status["sessions"]["compressed"] = len(data.get("compressed_sessions", []))
    
    # Count archived
    archive_state = STORAGE_DIR / "session_archiver_state.json"
    if archive_state.exists():
        data = json.loads(archive_state.read_text())
        status["sessions"]["archived"] = len(data) if isinstance(data, list) else 0
    
    # Graph stats
    graph_file = GRAPH_MEMORY_DIR / "knowledge_graph.json"
    if graph_file.exists():
        data = json.loads(graph_file.read_text())
        status["graph"]["entities"] = len(data.get("nodes", []))
        status["graph"]["relations"] = len(data.get("links", []))
    
    return status

def list_sessions(limit=10):
    """List recent session files"""
    if not SESSIONS_DIR.exists():
        return []
    
    sessions = []
    for f in sorted(SESSIONS_DIR.glob("*.jsonl"), key=lambda x: x.stat().st_mtime, reverse=True)[:limit]:
        if f.name.endswith(('.bak', '.deleted', '.lock')):
            continue
        sessions.append({
            "id": f.stem,
            "size": f.stat().st_size,
            "modified": datetime.fromtimestamp(f.stat().st_mtime).isoformat()
        })
    
    return sessions

def search_sessions(keyword, limit=10):
    """Search session content"""
    results = []
    if not SESSIONS_DIR.exists():
        return results
    
    for session_file in SESSIONS_DIR.glob("*.jsonl"):
        if session_file.name.endswith(('.bak', '.deleted', '.lock')):
            continue
        try:
            content = session_file.read_text(encoding='utf-8')
            if keyword.lower() in content.lower():
                results.append({
                    "session": session_file.stem,
                    "size": session_file.stat().st_size,
                    "matches": content.lower().count(keyword.lower())
                })
                if len(results) >= limit:
                    break
        except:
            pass
    
    return results

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: storage_manager.py <command> [args]")
        print("  status              - Show storage status")
        print("  list [limit]        - List recent sessions")
        print("  search <keyword>    - Search sessions")
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "status":
        status = get_storage_status()
        print(json.dumps(status, indent=2, ensure_ascii=False))
    
    elif cmd == "list":
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        sessions = list_sessions(limit)
        print(f"Recent sessions ({len(sessions)}):")
        for s in sessions:
            print(f"  {s['id']} ({s['size']} bytes, {s['modified']})")
    
    elif cmd == "search":
        keyword = sys.argv[2]
        sessions = search_sessions(keyword)
        print(f"Search '{keyword}' ({len(seessions)} matches):")
        for s in sessions:
            print(f"  {s['session']} ({s['matches']} matches)")

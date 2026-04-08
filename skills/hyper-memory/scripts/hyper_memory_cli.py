"""
hyper-memory CLI
超级记忆引擎核心脚本
融合 cognitive-memory × cortex-engine × memory-qdrant × memory-manager × memory-curator × memory-dream
"""
import os
import sys
import json
import time
import math
from datetime import datetime, timedelta
from pathlib import Path
import re

WORKSPACE = Path(os.environ.get("WORKSPACE_DIR", r"C:\Users\16671\.openclaw\workspace"))
MEMORY_DIR = WORKSPACE / "memory"
MEMORY_FILE = WORKSPACE / "MEMORY.md"

# ── 衰减参数 ──────────────────────────────────────────────
DECAY_LAMBDA = 0.03
DECAY_THRESHOLD = 0.05
STORAGE_WEIGHTS = {
    "vault": float("inf"),
    "semantic/decisions": 1.5,
    "semantic/preferences": 1.3,
    "semantic/characters": 1.2,
    "semantic/projects": 1.0,
    "semantic/skills": 1.0,
    "semantic/misc": 0.9,
    "episodic": 0.8,
    "procedural": 1.0,
}

# ── 路由逻辑 ──────────────────────────────────────────────
PIN_KEYWORDS = ["密码", "密钥", "token", "secret", "账号", "QQ号", "password", "api_key"]
TYPE_KEYWORDS = {
    "semantic/preferences/": ["喜欢", "偏好", "爱用", " prefer", " favor"],
    "semantic/decisions/": ["决定", "决策", "选了", " chose", " decided"],
    "semantic/characters/": ["人物", "角色", " character", "将军的"],
    "semantic/projects/": ["项目", " project", "任务", "task"],
    "semantic/skills/": ["技能", "本事", "会", "工具", " skill"],
    "procedural/": ["怎么做", "流程", "步骤", " how to", "流程"],
}

def route_store(content: str, implicit_type: str = None) -> str:
    """根据内容决定存储路径"""
    c = content.lower()
    # PIN检查
    if any(kw in c for kw in PIN_KEYWORDS):
        return "vault/"
    if implicit_type:
        return f"semantic/{implicit_type}/"
    for path, keywords in TYPE_KEYWORDS.items():
        if any(kw in c for kw in keywords):
            return path
    return "semantic/misc/"

def calc_decay(base: float, days: int, accesses: int, weight: float) -> float:
    """计算衰减分"""
    if weight == float("inf"):
        return 1.0
    score = base * math.exp(-DECAY_LAMBDA * days) * math.log2(accesses + 1) * weight
    return min(1.0, score)

# ── 文件操作 ──────────────────────────────────────────────
def ensure_dirs():
    dirs = [
        MEMORY_DIR / "episodic",
        MEMORY_DIR / "semantic" / "preferences",
        MEMORY_DIR / "semantic" / "decisions",
        MEMORY_DIR / "semantic" / "characters",
        MEMORY_DIR / "semantic" / "projects",
        MEMORY_DIR / "semantic" / "skills",
        MEMORY_DIR / "semantic" / "misc",
        MEMORY_DIR / "procedural",
        MEMORY_DIR / "vault",
        MEMORY_DIR / "meta",
    ]
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

def load_decay_scores() -> dict:
    path = MEMORY_DIR / "meta" / "decay-scores.json"
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_decay_scores(scores: dict):
    path = MEMORY_DIR / "meta" / "decay-scores.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)

def get_storage_weight(path: str) -> float:
    for key, val in STORAGE_WEIGHTS.items():
        if key in path:
            return val
    return 1.0

# ── 命令实现 ──────────────────────────────────────────────
def cmd_store(content: str, mem_type: str = None, pin: bool = False) -> dict:
    """存储记忆"""
    store_path = "vault/" if pin else route_store(content, mem_type)
    slug = re.sub(r"[^\w\u4e00-\u9fff-]", "_", content[:20])
    slug = re.sub(r"_+", "_", slug).strip("_")
    filename = f"{int(time.time())}_{slug}.md"
    filepath = MEMORY_DIR / store_path / filename
    
    weight = get_storage_weight(store_path)
    decay_scores = load_decay_scores()
    mem_id = str(filepath.relative_to(MEMORY_DIR)).replace("\\", "/")
    decay_scores[mem_id] = {
        "score": 1.0, "last_access": time.time(), "access_count": 1,
        "weight": weight, "created": datetime.now().isoformat()
    }
    save_decay_scores(decay_scores)
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {content[:50]}\n\n{content}\n\n---\n*创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n")
    
    return {"status": "ok", "stored": mem_id, "path": str(filepath), "type": store_path.strip("/")}

def cmd_search(query: str, limit: int = 10) -> dict:
    """搜索记忆"""
    ensure_dirs()
    results = []
    decay_scores = load_decay_scores()
    query_lower = query.lower()
    now = time.time()
    
    for md_path in MEMORY_DIR.rglob("*.md"):
        rel = str(md_path.relative_to(MEMORY_DIR)).replace("\\", "/")
        try:
            with open(md_path, "r", encoding="utf-8") as f:
                text = f.read()
        except:
            continue
        
        if query_lower in text.lower():
            mem_id = rel
            info = decay_scores.get(mem_id, {"score": 1.0, "last_access": now, "access_count": 1})
            days = (now - info.get("last_access", now)) / 86400
            weight = info.get("weight", 1.0)
            score = calc_decay(info.get("score", 1.0), days, info.get("access_count", 1), weight)
            
            if score < DECAY_THRESHOLD:
                continue
            
            # 更新访问
            info["last_access"] = now
            info["access_count"] = info.get("access_count", 1) + 1
            info["score"] = min(1.0, score + 0.05)
            decay_scores[mem_id] = info
            
            snippet = text[:150].replace("\n", " ")
            results.append({"path": rel, "score": round(score, 3), "snippet": snippet})
    
    save_decay_scores(decay_scores)
    results.sort(key=lambda x: x["score"], reverse=True)
    return {"status": "ok", "query": query, "found": len(results), "results": results[:limit]}

def cmd_status() -> dict:
    """记忆状态统计"""
    ensure_dirs()
    decay_scores = load_decay_scores()
    now = time.time()
    
    stats = {k: {"active": 0, "fading": 0, "dormant": 0, "archived": 0} for k in ["total", "vault", "semantic", "episodic", "procedural"]}
    
    for md_path in MEMORY_DIR.rglob("*.md"):
        rel = str(md_path.relative_to(MEMORY_DIR)).replace("\\", "/")
        info = decay_scores.get(rel, {"score": 1.0, "last_access": now})
        days = (now - info.get("last_access", now)) / 86400
        weight = info.get("weight", 1.0)
        score = calc_decay(info.get("score", 1.0), days, info.get("access_count", 1), weight)
        
        bucket = "total"
        if "/vault/" in rel: bucket = "vault"
        elif "/semantic/" in rel: bucket = "semantic"
        elif "/episodic/" in rel: bucket = "episodic"
        elif "/procedural/" in rel: bucket = "procedural"
        
        if score >= 0.5: stats[bucket]["active"] += 1
        elif score >= 0.2: stats[bucket]["fading"] += 1
        elif score >= DECAY_THRESHOLD: stats[bucket]["dormant"] += 1
        else: stats[bucket]["archived"] += 1
    
    total = sum(stats["total"].values())
    return {"status": "ok", "total_memories": total, "stats": stats}

def cmd_forget(pattern: str) -> dict:
    """软删除记忆（设置衰减为0）"""
    decay_scores = load_decay_scores()
    count = 0
    for k in list(decay_scores.keys()):
        if pattern.lower() in k.lower():
            decay_scores[k]["score"] = 0.0
            count += 1
    save_decay_scores(decay_scores)
    return {"status": "ok", "forgotten": count, "pattern": pattern}

def cmd_list(limit: int = 20) -> dict:
    """列出最近/最重要的记忆"""
    decay_scores = load_decay_scores()
    now = time.time()
    
    items = []
    for md_path in MEMORY_DIR.rglob("*.md"):
        rel = str(md_path.relative_to(MEMORY_DIR)).replace("\\", "/")
        info = decay_scores.get(rel, {"score": 1.0, "last_access": now})
        days = (now - info.get("last_access", now)) / 86400
        weight = info.get("weight", 1.0)
        score = calc_decay(info.get("score", 1.0), days, info.get("access_count", 1), weight)
        if score >= DECAY_THRESHOLD:
            items.append({"path": rel, "score": round(score, 3), "last_access": datetime.fromtimestamp(info["last_access"]).strftime("%Y-%m-%d")})
    
    items.sort(key=lambda x: x["score"], reverse=True)
    return {"status": "ok", "count": len(items), "items": items[:limit]}

def cmd_decay_run() -> dict:
    """运行衰减计算"""
    decay_scores = load_decay_scores()
    now = time.time()
    updated = 0
    archived = 0
    
    for k, info in list(decay_scores.items()):
        days = (now - info.get("last_access", now)) / 86400
        weight = info.get("weight", 1.0)
        new_score = calc_decay(info.get("score", 1.0), days, info.get("access_count", 1), weight)
        decay_scores[k]["score"] = new_score
        if new_score < DECAY_THRESHOLD:
            archived += 1
        updated += 1
    
    save_decay_scores(decay_scores)
    return {"status": "ok", "updated": updated, "archived": archived}

# ── 主程序 ──────────────────────────────────────────────
def main():
    ensure_dirs()
    
    if len(sys.argv) < 2:
        print("Usage: hyper-memory <store|search|status|forget|list|decay> [args]")
        print("  store <content> [--type TYPE] [--pin]  存储记忆")
        print("  search <query> [--limit N]              搜索记忆")
        print("  status                                  状态统计")
        print("  forget <pattern>                        软删除")
        print("  list [--limit N]                        列出记忆")
        print("  decay                                   运行衰减")
        sys.exit(1)
    
    cmd = sys.argv[1].lower()
    result = {}
    
    if cmd == "store":
        content = sys.argv[2] if len(sys.argv) > 2 else ""
        pin = "--pin" in sys.argv
        mem_type = None
        if "--type" in sys.argv:
            idx = sys.argv.index("--type")
            mem_type = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else None
        if not content:
            print("Error: content required")
            sys.exit(1)
        result = cmd_store(content, mem_type, pin)
    elif cmd == "search":
        query = sys.argv[2] if len(sys.argv) > 2 else ""
        limit = 10
        if "--limit" in sys.argv:
            idx = sys.argv.index("--limit")
            limit = int(sys.argv[idx + 1]) if idx + 1 < len(sys.argv) else 10
        result = cmd_search(query, limit)
    elif cmd == "status":
        result = cmd_status()
    elif cmd == "forget":
        pattern = sys.argv[2] if len(sys.argv) > 2 else ""
        result = cmd_forget(pattern)
    elif cmd == "list":
        limit = 20
        if "--limit" in sys.argv:
            idx = sys.argv.index("--limit")
            limit = int(sys.argv[idx + 1]) if idx + 1 < len(sys.argv) else 20
        result = cmd_list(limit)
    elif cmd == "decay":
        result = cmd_decay_run()
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

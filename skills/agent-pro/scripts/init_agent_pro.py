"""
agent-pro 初始化脚本
创建 .learnings/ 目录和日志文件
"""
import os
from pathlib import Path

WORKSPACE = Path(os.environ.get("WORKSPACE_DIR", r"C:\Users\16671\.openclaw\workspace"))
LEARNINGS_DIR = WORKSPACE / ".learnings"

def init():
    LEARNINGS_DIR.mkdir(parents=True, exist_ok=True)
    
    files = {
        "LEARNINGS.md": """# Learnings

Corrections, insights, and knowledge gaps captured during development.

**Categories**: correction | insight | knowledge_gap | best_practice

---
""",
        "ERRORS.md": """# Errors

Command failures and integration errors.

---
""",
        "FEATURE_REQUESTS.md": """# Feature Requests

Capabilities requested by the user.

---
"""
    }
    
    for name, content in files.items():
        path = LEARNINGS_DIR / name
        if not path.exists():
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Created: {path}")
        else:
            print(f"Already exists: {path}")
    
    # Create working-buffer.md
    buffer_dir = WORKSPACE / "memory"
    buffer_dir.mkdir(parents=True, exist_ok=True)
    buffer_file = buffer_dir / "working-buffer.md"
    if not buffer_file.exists():
        with open(buffer_file, "w", encoding="utf-8") as f:
            f.write("# Working Buffer (Danger Zone)\n\n**Status:** EMPTY\n\n---\n")
        print(f"Created: {buffer_file}")
    
    # Create SESSION-STATE.md if not exists
    state_file = WORKSPACE / "SESSION-STATE.md"
    if not state_file.exists():
        with open(state_file, "w", encoding="utf-8") as f:
            f.write("# Session State\n\n**Last Updated:** \n\n## Active Task\n\n## Key Decisions\n\n## Pending Items\n\n## User Preferences\n\n")
        print(f"Created: {state_file}")
    
    print(f"\n✅ agent-pro initialized at: {WORKSPACE}")
    print(f"   .learnings/ -> {LEARNINGS_DIR}")

if __name__ == "__main__":
    init()

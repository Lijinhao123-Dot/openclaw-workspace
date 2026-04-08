---
name: remember
description: >
  Cross-session memory management. Trigger: "remember this", "save this for later", "记住".
  Stores and retrieves important context across sessions.
---

# Remember — Cross-Session Memory

## When to Use
- User says "remember this", "记住", "save for later"
- Important context about a project or task
- User preferences or working style
- Architecture decisions or key information

## Memory Storage

### File Location
`memory/YYYY-MM-DD.md` — Daily session notes
`MEMORY.md` — Long-term curated memories

### What to Remember

#### Project Context
- Project name and purpose
- Key files and directories
- Architecture decisions
- Current state/status

#### User Preferences
- Communication style (direct/verbose)
- Preferred tools and workflows
- Timezone and availability
- Important people and relationships

#### Task Context
- Active projects and their status
- Blockers or challenges
- Next steps and deadlines

## Memory Format

### For Quick Saves
```
REMEMBER: [Key information to remember]
Source: [Context]
Date: YYYY-MM-DD
```

### For Important Decisions
```markdown
## Decision: [What was decided]
Date: YYYY-MM-DD
Context: [Why this was decided]
Alternatives considered: [Other options]
```

### For User Preferences
```markdown
## User: [Preference name]
Value: [What user prefers]
First observed: YYYY-MM-DD
Usage: [When this matters]
```

## Memory Recall

### On Session Start
Always check:
1. `MEMORY.md` — Long-term memories
2. `memory/YYYY-MM-DD.md` — Recent context
3. `memory/YYYY-MM-DD.md` — Yesterday

### Before Important Tasks
Check if relevant memories exist:
- Project-specific context
- Past attempts (successful and failed)
- User preferences

### Memory Search
Use `memory_search` tool to find relevant memories:
```
memory_search(query="project X architecture")
```

## Remember Command

When user says "remember this":

1. **Confirm what to save**
2. **Ask where (if unclear)**
3. **Write to appropriate memory file**
4. **Confirm save**

### Example Dialog

**User:** "记住我偏好用 winget 安装软件"

**Agent:** 
```
[Confirm] I'll save that preference.

MEMORY.md updated:
## Tool Preference: winget
Preference: Use winget as first choice for software installation
Date: 2026-04-08
```

**User:** "记住这个项目的数据库用 PostgreSQL"

**Agent:**
```
Noted and saved to project context.

Saved to: memory/projects/[project-name].md
- Database: PostgreSQL
```

## Memory Hygiene

### Weekly Review
During heartbeats, periodically:
1. Read recent `memory/*.md` files
2. Extract important items to `MEMORY.md`
3. Remove outdated information
4. Consolidate duplicates

### Cleanup Rules
- Move daily notes → long-term memory after 1 week
- Delete truly obsolete information
- Update when context changes
- Never delete user preferences

## Key Principle
**"Mental notes" don't survive sessions. If you want to remember it, write it to a file.**

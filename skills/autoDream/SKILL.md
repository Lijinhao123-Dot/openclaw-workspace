---
name: autoDream
description: >
  Periodic memory review and skill evolution. Trigger: Automatic on heartbeat or "evolve", "review memories".
  Reviews recent memories, promotes important ones to long-term, and identifies patterns.
---

# AutoDream — Memory Review & Skill Evolution

## When to Trigger
- On heartbeat (periodic check)
- User says "review memories", "evolve", "整理记忆"
- Memory files getting large
- New project context detected

## Review Process

### Step 1: Collect Recent Memories
Read all `memory/YYYY-MM-DD.md` files from last 7 days.

### Step 2: Identify Patterns
Look for:
- Recurring topics/themes
- User preferences expressed multiple times
- Successful solutions to problems
- Failed approaches to avoid

### Step 3: Quality Assessment
Rate each memory:
- **High**: Important decisions, user preferences, project architecture
- **Medium**: Useful context, task outcomes
- **Low**: Routine information, temporary state

### Step 4: Promote & Organize

#### Promote to MEMORY.md
Move high-value memories to long-term:
```markdown
## [Category]
- Memory text
Source: memory/YYYY-MM-DD.md
```

#### Create Skills
If a pattern appears 3+ times, consider creating a skill:
- Use skillify to extract
- Save to skills directory

#### Archive Low-Value
Move routine items to archive section or delete.

### Step 5: Cleanup
- Remove duplicates
- Consolidate similar items
- Mark outdated as obsolete

## Evolution Triggers

### Pattern: Same Error 3+ Times
→ Create skill with workaround

### Pattern: Same Solution Used Multiple Times
→ Create reusable skill

### Pattern: User Preference Expressed
→ Update USER.md or MEMORY.md

### Pattern: Project Architecture Change
→ Update project context in MEMORY.md

## Output Format

```markdown
# Memory Review — YYYY-MM-DD

## Reviewed
- Files checked: X
- Items reviewed: Y

## Promotions
- → MEMORY.md: [count]
- → New skills: [count]
- → Archived: [count]

## Patterns Found
- Pattern 1
- Pattern 2

## Actions Taken
- [List of changes made]
```

## Example Review

**Recent memories show:**
- User configured Zhipu API 3 times for different projects
- GitHub token issues appeared twice
- ffprobe/ffmpeg installation referenced multiple times

**Actions:**
1. Promoted Zhipu config pattern to MEMORY.md
2. Created "common-setup-issues" skill
3. Updated USER.md with GitHub token note

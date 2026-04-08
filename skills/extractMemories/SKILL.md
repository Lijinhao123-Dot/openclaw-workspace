---
name: extractMemories
description: >
  Automatically extracts important information from sessions to memory files.
  Trigger: End of session, session summary, or automatic memory promotion.
---

# ExtractMemories — Session Memory Extraction

## When to Trigger
- Session ending / user says goodbye
- Significant decisions or conclusions reached
- Important information discovered
- Task completed successfully
- Error patterns identified

## What to Extract

### 1. Decisions Made
- Architectural choices
- Tool selections
- Strategy decisions
- User preferences expressed

### 2. Key Findings
- Research results
- Problem solutions found
- Important facts about the project

### 3. Task Outcomes
- What was completed
- What was modified
- What still needs work

### 4. Error Patterns
- Recurring errors
- Known workarounds
- Tools that failed

## Extraction Process

### Step 1: Review Recent Context
Look at the last 20-30 messages for:
- Important statements
- Decisions made
- Solutions found
- Errors encountered

### Step 2: Categorize
```
Decisions: [list]
Findings: [list]
Outcomes: [list]
Errors: [list]
```

### Step 3: Write to Memory
Save to `memory/YYYY-MM-DD.md`:
```markdown
## Session Summary — YYYY-MM-DD

### Decisions Made
- Decision 1
- Decision 2

### Key Findings
- Finding 1
- Finding 2

### Tasks Completed
- ✓ Task 1
- ✓ Task 2

### Issues Encountered
- Issue 1 (workaround: ...)
- Issue 2

### Next Steps
- [ ] Next action 1
- [ ] Next action 2
```

### Step 4: Update Long-term Memory
If information is important and durable, also update `MEMORY.md`:
- Project architecture changes
- New user preferences
- Significant learnings

## Quality Guidelines

### DO
- Be specific and concrete
- Include context (why it matters)
- Note sources/confidence
- Date everything

### DON'T
- Don't summarize everything (only important stuff)
- Don't overwrite existing memories (append)
- Don't include sensitive information
- Don't forget to save

## Example

**Session excerpt showing decisions:**
```
User: Let's use Zhipu API for this project
Agent: OK, configured glm-4-flash
User: And store everything in Projects folder
```

**Extracted:**
```markdown
### Decisions Made
- Zhipu glm-4-flash as LLM provider
- Project files stored in C:\Users\16671\Projects\
```

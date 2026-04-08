---
name: batch
description: >
  Parallel task execution using subagents. Trigger: "do these in parallel", "split this task", "多个任务同时执行".
  Decomposes large tasks into parallel sub-tasks using sessions_spawn.
---

# Batch — Parallel Task Execution

## When to Use
- User says "do these in parallel", "split this", "多个同时"
- Task can be decomposed into independent sub-tasks
- Need to explore multiple approaches simultaneously
- Research tasks with multiple topics

## How to Batch

### Step 1: Analyze Task
Determine if task can be split:
- ✓ Independent sub-tasks → Can batch
- ✗ Sequential dependencies → Cannot batch

### Step 2: Decompose
Break into 3-10 parallel sub-tasks:
```
Main Task: Research topic X
  ├─ Sub-task 1: Historical background
  ├─ Sub-task 2: Current state
  ├─ Sub-task 3: Key players
  ├─ Sub-task 4: Challenges
  └─ Sub-task 5: Future trends
```

### Step 3: Spawn Sub-agents
Use `sessions_spawn` with mode="run" for each sub-task:
```
sessions_spawn(
  task="[specific sub-task]",
  runtime="subagent",
  mode="run",
  runTimeoutSeconds=300
)
```

### Step 4: Aggregate Results
Wait for all spawns to complete, then:
1. Summarize each sub-task result
2. Synthesize into coherent final output
3. Present to user

## Parallelization Patterns

### Pattern 1: Research Parallelization
```
Spawn 5 agents, each researching different aspect, then merge
```

### Pattern 2: Implementation Parallelization
```
Spawn 3 agents, each implementing different module, then merge
```

### Pattern 3: Comparison Parallelization
```
Spawn N agents, each comparing different options, then merge
```

## Best Practices

### DO
- Keep sub-tasks independent
- Use clear, specific sub-task descriptions
- Set reasonable timeouts (5-10 min per sub-task)
- Aggregate results into coherent output
- Show user what's being parallelized

### DON'T
- Don't batch if tasks are sequential
- Don't exceed 10 parallel agents
- Don't use for simple, fast tasks
- Don't forget to aggregate results

## Example

**User:** "研究 AI Agent 市场，包括主要玩家、技术趋势、应用场景"

**Batch Execution:**
```
Agent 1: Research major AI Agent companies
Agent 2: Analyze current AI Agent technologies
Agent 3: Study AI Agent use cases and applications
Agent 4: Identify market challenges
Agent 5: Predict future trends

[All run in parallel]

[Aggregate into structured report]
```

## Timeout Strategy
- Simple tasks: 2-5 min per agent
- Research tasks: 5-10 min per agent
- Complex tasks: 10-15 min per agent
- If timeout: use partial results + note incomplete

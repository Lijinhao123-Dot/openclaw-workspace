---
name: multiagent-workflow
description: >
  Multi-agent coordination and parallel task execution workflow.
  Trigger: "do these in parallel", "split the task", "多个任务同时", "多线程", "fork agents".
---

# Multiagent Workflow

## When to Use
- Task can be divided into independent sub-tasks
- Need to explore multiple approaches simultaneously
- Research/brainstorm tasks with multiple aspects
- Large task that would benefit from parallel execution

## Multiagent Patterns

### Pattern 1: Research Fan-out
```
Main Task: Research topic X
  ├─ Agent 1: Historical background
  ├─ Agent 2: Current state analysis
  ├─ Agent 3: Key players/companies
  ├─ Agent 4: Challenges and risks
  └─ Agent 5: Future predictions

[All run in parallel, results merged]
```

### Pattern 2: Implementation Fan-out
```
Main Task: Build feature X
  ├─ Agent 1: Implement module A
  ├─ Agent 2: Implement module B
  ├─ Agent 3: Write tests
  └─ Agent 4: Write documentation

[All run in parallel, then integrate]
```

### Pattern 3: Comparison Fan-out
```
Main Task: Compare solutions
  ├─ Agent 1: Option A analysis
  ├─ Agent 2: Option B analysis
  └─ Agent 3: Option C analysis

[All run in parallel, results compared]
```

## Implementation via sessions_spawn

### Step 1: Decompose Task
Break into 3-10 independent sub-tasks:
- Each sub-task should be self-contained
- Clear inputs and expected outputs
- No dependencies between sub-tasks

### Step 2: Spawn Sub-agents
```javascript
// Spawn in parallel (mode="run")
sessions_spawn(
  task="[specific sub-task for agent 1]",
  runtime="subagent",
  mode="run",
  runTimeoutSeconds=300,
  label="research-aspect-1"
)

sessions_spawn(
  task="[specific sub-task for agent 2]",
  runtime="subagent", 
  mode="run",
  runTimeoutSeconds=300,
  label="research-aspect-2"
)

// ... spawn remaining agents
```

### Step 3: Wait for Completion
```javascript
// Wait for all spawns to complete
// Monitor progress
// If one fails, decide: retry, skip, or fail all
```

### Step 4: Aggregate Results
```javascript
// Collect outputs from each agent
// Synthesize into coherent response
// Present to user with clear structure
```

## Best Practices

### DO
- ✅ Keep sub-tasks truly independent
- ✅ Use clear, specific sub-task descriptions
- ✅ Set appropriate timeouts (5-10 min per sub-task)
- ✅ Show user what's being parallelized
- ✅ Aggregate results into coherent output

### DON'T
- ❌ Don't batch if tasks have dependencies
- ❌ Don't exceed 10 parallel agents
- ❌ Don't use for simple, fast tasks (overhead not worth it)
- ❌ Don't forget to aggregate results

## Timeout Strategy
| Task Type | Timeout per Agent |
|-----------|-------------------|
| Simple research | 2-5 minutes |
| Standard tasks | 5-10 minutes |
| Complex analysis | 10-15 minutes |
| Code implementation | 10-20 minutes |

## Example: Market Research

**User:** "研究 AI Agent 市场，包括主要玩家、技术趋势、应用场景"

**Execution:**
```
[Agent 1] Research major AI Agent companies
  → Output: List of 10 companies with descriptions

[Agent 2] Analyze current AI Agent technologies  
  → Output: Technology landscape with pros/cons

[Agent 3] Study AI Agent use cases
  → Output: 15 use cases across industries

[Agent 4] Identify market challenges
  → Output: Top 5 challenges with analysis

[Agent 5] Predict future trends
  → Output: 5 predictions for next 2 years

[Aggregate into structured report]
```

## When to Use Single Agent vs Multi-Agent

| Scenario | Approach |
|----------|----------|
| Simple task (< 5 min) | Single agent |
| Sequential dependencies | Single agent |
| Multiple independent aspects | Multi-agent |
| Parallel research | Multi-agent |
| Need diverse perspectives | Multi-agent |
| Large code change with modules | Multi-agent |

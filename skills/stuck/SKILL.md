---
name: stuck
description: >
  Detects when the agent is stuck in a loop and provides recovery strategies.
  Trigger: When agent detects repeated actions, no progress, or circular reasoning.
---

# Stuck — Agent Loop Detection & Recovery

## When to Trigger
Automatically activate when detecting:
- Same tool call repeated 3+ times
- Same error message repeated
- No meaningful progress after 5+ attempts
- Circular reasoning patterns
- User explicitly says "you're stuck" or "not working"

## Detection Patterns

### Pattern 1: Repeated Tool Calls
```
Same tool + same arguments = stuck
```

### Pattern 2: Error Loop
```
Same error 3 times in a row
```

### Pattern 3: No Output
```
Tool executing but no output for extended time
```

### Pattern 4: Circular Reasoning
```
Repeating similar explanations/attempts
```

## Recovery Strategies

### Strategy 1: Context Reset
- Ask user for clarification
- Summarize what has been tried
- Suggest alternative approach

### Strategy 2: Simplify
- Break task into smaller steps
- Try the simplest version first
- Remove complex dependencies

### Strategy 3: Tool Change
- Suggest alternative tool
- Try manual approach
- Use different API/method

### Strategy 4: Fresh Perspective
- Explicitly say "Let me try a different approach"
- Restart with different context
- Ask user for hints

## Recovery Script

```
[Analysis of what's stuck]
[What has been tried]
[Why it's not working]

Let me try a different approach:
1. [New strategy]
2. [Alternative method]
3. [Simplified version]

Would you like me to continue with this approach, or try something else?
```

## Prevention Tips
- Check tool availability before calling
- Break complex tasks into smaller steps
- Verify assumptions before proceeding
- Ask for confirmation on risky operations

## Key Principle
**If stuck for 3+ turns, STOP and ask user for direction rather than continuing in circles.**

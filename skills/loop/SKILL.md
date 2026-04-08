---
name: loop
description: >
  Natural language cron scheduling. Trigger: When user says "every X", "repeat", "loop", "定期", "每隔".
  Converts natural language time expressions into cron jobs.
---

# Loop — Natural Language Cron Scheduler

## When to Use
- User says "every 5 minutes", "每隔2小时", "定期", "repeat"
- User wants ongoing monitoring or periodic tasks
- Task should run automatically on a schedule

## Natural Language → Cron Conversion

### Format Patterns
| Input | Cron Expression | Meaning |
|-------|----------------|---------|
| `5m` | `*/5 * * * *` | Every 5 minutes |
| `30m` | `*/30 * * * *` | Every 30 minutes |
| `1h` | `0 * * * *` | Every hour |
| `2h` | `0 */2 * * *` | Every 2 hours |
| `1d` | `0 0 * * *` | Every day at midnight |
| `9am every weekday` | `0 9 * * 1-5` | Weekdays at 9 AM |
| `every Monday 3pm` | `0 15 * * 1` | Every Monday at 3 PM |

### Chinese Patterns
| Input | Cron Expression | Meaning |
|-------|----------------|---------|
| `每5分钟` | `*/5 * * * *` | Every 5 minutes |
| `每隔2小时` | `0 */2 * * *` | Every 2 hours |
| `每天早上9点` | `0 9 * * *` | Every day at 9 AM |
| `每周一` | `0 0 * * 1` | Every Monday |
| `工作日` | `0 9 * * 1-5` | Weekdays |

## How to Create a Loop

### Step 1: Parse Natural Language
Extract:
- Interval (minutes/hours/days)
- Specific time (if any)
- Day of week (if any)
- Task description

### Step 2: Generate Cron Expression
Convert parsed info to cron format:
```
┌───────────── minute (0-59)
│ ┌───────────── hour (0-23)
│ │ ┌───────────── day of month (1-31)
│ │ │ ┌───────────── month (1-12)
│ │ │ │ ┌───────────── day of week (0-6, Sunday=0)
│ │ │ │ │
* * * * *
```

### Step 3: Create Cron Job
Use the cron tool to add the job:
```
name: [descriptive name]
schedule: cron expression
sessionTarget: current or isolated
payload: agentTurn message
```

### Step 4: Confirm with User
Show the user:
- What will run
- When it will run
- How to cancel

## Examples

### Example 1: Monitor Deploy
**User:** "every 5m check if the deploy is done"
```
Schedule: */5 * * * *
Message: "Check deploy status. Report if running or completed."
```

### Example 2: Daily Summary
**User:** "每天早上9点给我一个总结"
```
Schedule: 0 9 * * *
Message: "Generate a summary of yesterday's activities and tasks."
```

### Example 3: Weekly Report
**User:** "每周一早上生成周报"
```
Schedule: 0 8 * * 1
Message: "Generate weekly report from last week's sessions and tasks."
```

## Cancellation
When user says "stop loop", "取消定时", "stop monitoring":
- Find the cron job by name
- Remove it with `cron remove [jobId]`
- Confirm cancellation

## Important Notes
- Always confirm before creating a loop
- Set appropriate timeoutSeconds for the task
- Use `isolated` sessionTarget for background tasks
- Set delivery mode if results should be sent somewhere

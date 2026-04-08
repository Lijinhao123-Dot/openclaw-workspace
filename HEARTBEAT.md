# HEARTBEAT.md

```markdown
# Periodic heartbeat checks for the agent.
# Format: bullet list of items to check when heartbeat fires.
# Leave empty or comment-only to skip API calls.
# Based on Claude Code's heartbeat pattern + autoDream concept.
```

# Heartbeat Checks

## Every 4-6 hours (rotate through these):
- **Emails** — Any urgent unread messages?
- **Calendar** — Upcoming events in next 24-48h?
- **OpenClaw status** — Gateway still running? QQ Bot connected?
- **Memory review** — Check memory/YYYY-MM-DD.md for items worth promoting to MEMORY.md

## Weekly (Monday morning):
- Run autoDream: review recent memories, promote important items
- Check for stale skills (unused for 30+ days)
- Review system health: gateway, cron jobs, disk space

## When to reach out:
- Important email arrived
- Calendar event < 2h away
- System issue detected
- Significant finding worth sharing

## When to stay quiet (HEARTBEAT_OK):
- Late night (23:00-08:00) unless urgent
- Human is clearly busy
- Nothing new since last check
- Checked < 30 min ago

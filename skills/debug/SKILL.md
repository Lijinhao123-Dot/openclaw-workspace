---
name: debug
description: >
  Debugging assistant for error analysis and fix suggestions.
  Trigger: User reports error, exception, or something not working.
---

# Debug — Error Analysis & Fix Assistant

## When to Use
- User reports an error or exception
- Something is not working as expected
- Tool call failed
- Command returned error output

## Debug Process

### Step 1: Gather Information
```
Error message: [exact error text]
Command/Tool: [what was being run]
Environment: [relevant context]
Recent changes: [what changed recently]
```

### Step 2: Analyze Error
- Parse the error type and message
- Identify the root cause
- Check common patterns

### Step 3: Generate Fix Options

#### Fix Option 1: Quick Fix
- Most likely solution
- Low risk
- Try first

#### Fix Option 2: Alternative Fix
- If quick fix doesn't work
- Different approach

#### Fix Option 3: Workaround
- If no direct fix
- Temporary solution

### Step 4: Present Analysis
```markdown
## Error Analysis

**Root Cause:** [what caused the error]

**Quick Fix:** 
```[command/code]```

**Alternative:**
```[alternative command/code]```

**If still not working:** [next steps]
```

## Common Error Patterns

### 1. Permission Denied
**Cause:** Admin rights needed
**Fix:** Run as administrator or use elevated permissions

### 2. File Not Found
**Cause:** Wrong path, file moved, typo
**Fix:** Check path, use absolute paths

### 3. Network Timeout
**Cause:** Slow connection, server issue
**Fix:** Retry, check network, use timeout flag

### 4. Module Not Found
**Cause:** Not installed, wrong environment
**Fix:** Install package, check virtual environment

### 5. Port Already in Use
**Cause:** Service already running
**Fix:** Stop existing service, use different port

### 6. API Key Invalid
**Cause:** Wrong key, expired, no quota
**Fix:** Verify key, check quota, regenerate

## Debug Commands Reference

### Check Status
```bash
# Service status
openclaw gateway status
openclaw status

# Process check
netstat -ano | findstr [port]

# Logs
openclaw logs --lines 50
```

### Environment
```bash
# Node version
node --version

# Python version
python --version

# Environment variables
echo $env:VARIABLE_NAME
```

### Network
```bash
# Test connection
curl -I [url]

# DNS lookup
nslookup [host]
```

## Key Principle
**Always provide actionable fixes, not just explanations. If unsure, try to reproduce first.**

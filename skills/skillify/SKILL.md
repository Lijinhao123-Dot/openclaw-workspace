---
name: skillify
description: >
  Analyzes session history and successful executions to extract reusable skills.
  Trigger: When user says "extract a skill", "learn from this", "create skill from this".
  This skill converts patterns from successful sessions into reusable skills.
---

# Skillify — Automatic Skill Extraction

## When to Use
- User asks to "extract a skill", "learn from this", "make this reusable"
- A complex multi-step task was completed successfully
- User wants to automate a recurring workflow

## How to Extract a Skill

### Step 1: Analyze the Session
Look at the conversation history and identify:
- What task was accomplished
- What tools/APIs were used and in what order
- What decisions were made
- What context was needed

### Step 2: Identify Trigger Patterns
Extract the exact phrases/patterns that should trigger this skill:
- Specific user request patterns
- Keywords or phrases
- Context conditions

### Step 3: Generate Skill Template
Write a SKILL.md file in this format:

```markdown
---
name: [skill-name]
description: >
  [2-3 sentence description of when to use this skill]
---

# [Skill Name]

## When to Use
[Specific trigger conditions]

## What It Does
[Step by step description]

## Required Context
[What context this skill needs]

## Examples
[1-2 usage examples]
```

### Step 4: Save to Skills Directory
Save to: `~/.openclaw/workspace/skills/[skill-name]/SKILL.md`

### Step 5: Register
After creating, tell the user the skill is ready and how to use it.

## Quality Checklist
- [ ] Clear, specific trigger conditions
- [ ] Actionable step-by-step instructions
- [ ] Handles edge cases
- [ ] Has 1-2 examples
- [ ] Not overly specific (too narrow) or too generic

## Example Extraction

**Session excerpt:**
User: "帮我下载这个视频"
Agent: Used yt-dlp to download, extracted audio, converted format

**Extracted skill:**
```markdown
---
name: video-download
description: >
  Download videos from URLs using yt-dlp, extract audio, convert formats.
---

# Video Download Skill

## When to Use
User asks to download a video, extract audio, or convert media files.

## Steps
1. Check if yt-dlp is installed
2. Download video: `yt-dlp [URL]`
3. Extract audio: `yt-dlp -x [URL]`
4. Convert format if needed

## Required Tools
- yt-dlp
- ffmpeg (optional, for conversion)
```

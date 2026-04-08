# MEMORY.md — Long-Term Memory

_Last updated: 2026-04-08_

---

## User Preferences

- **Communication**: 高效直接，重视逻辑与实效
- **Timezone**: Asia/Shanghai (GMT+8)
- **Installation preference**: winget as first choice for software
- **OpenClaw**: 主要通过 Web UI 控制

---

## System Setup

### OpenClaw
- Version: 2026.4.5
- Gateway: ws://127.0.0.1:18789 (loopback)
- Node.js: v24.14.1
- Model: MiniMax-M2.7 (205k context)
- QQ Bot: Configured (appId: 1903740414)

### Installed Software
- ffmpeg N-123852 — 手动安装到桌面后加入 PATH
- GitHub CLI (gh) — MSI 安装
- GitHub SSH key — `1667124320@qq.com`
- OpenSpace — `C:\Users\16671\Projects\OpenSpace`

### Config Files
- OpenClaw: `C:\Users\16671\.openclaw\openclaw.json`
- OpenSpace: `C:\Users\16671\Projects\OpenSpace\openspace\.env`
- OpenSpace MCP: `C:\Users\16671\Projects\OpenSpace\openspace\config\config_mcp.json`
- OpenSpace Grounding: `C:\Users\16671\Projects\OpenSpace\openspace\config\config_grounding.json`

---

## API Keys & Credentials

| Service | Key | Notes |
|---------|-----|-------|
| Zhipu AI | `[REDACTED]` | glm-4-flash 免费模型 |
| OpenSpace API | `[REDACTED]` | open-space.cloud 社区 |
| GitHub Token | `[REDACTED]` | SSH 认证 |

---

## Projects

### OpenSpace (HKUDS)
- Location: `C:\Users\16671\Projects\OpenSpace`
- Model: openai/glm-4-flash via Zhipu API
- MCP: github, fetch
- Embedding: bge-m3 (多语言)
- Skills: 36个 Skills 在 workspace/skills/

### Desktop Workspace
- 桌面已清理，仅保留快捷方式
- 大文件移到 `C:\Users\16671\Projects\`

---

## Known Issues

| Issue | Status | Workaround |
|-------|--------|------------|
| Node.js 24 + OpenClaw 栈溢出 | 已知，不影响核心 | 避免 --deep |
| TTS 未配置 | 暂不可用 | QQ 语音消息暂不需要 |
| Gateway restart 超时 | 避免用 restart | 用 stop + start |

---

## Skills (40 total)

### Applied from Claude Code Study (2026-04-08)
- **skillify** — 自动从会话提取可复用技能
- **stuck** — 检测卡顿并提供恢复策略
- **loop** — 自然语言定时任务（`每5分钟`→cron）
- **batch** — 多 Agent 并行任务执行（需 gateway 配对）
- **remember** — 跨会话记忆管理
- **extractMemories** — 自动从会话提取重要信息
- **debug** — 错误分析与修复建议
- **autoDream** — 周期性记忆审查与技能进化
- **multiagent-workflow** — 多 Agent 协作工作流
- **openspace-setup** — OpenSpace 安装配置指南
- **github-clone-workaround** — GitHub 网络问题解决方案
- **windows-dev-env** — Windows 开发环境配置

### Other Notable Skills
- agent-pro, behavior-judge, coding-master
- context-engineering, deep-work-orchestrator
- desktop-control-win, gh-issues

---

_Last compaction: 2026-04-08_

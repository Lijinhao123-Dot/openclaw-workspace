# Session: 2026-04-07 10:47:05 UTC

- **Session Key**: agent:main:main
- **Session ID**: 1b7263a8-c9f2-44b3-a2cd-1cae2e1dd35a
- **Source**: webchat

## Conversation Summary

user: Sender (untrusted metadata):
```json
{
  "label": "openclaw-control-ui",
  "id": "openclaw-control-ui"
}
```

[Tue 2026-04-07 18:41 GMT+8] Check system health
assistant: Running read-only system checks now.

assistant: **System Health Report** ✅

| Component | Status |
|-----------|--------|
| **Gateway** | ✅ Running on `ws://127.0.0.1:18789` (local loopback) |
| **Gateway Service** | ✅ Scheduled Task installed |
| **OpenClaw Version** | ✅ `stable` channel, npm `2026.4.5` available |
| **Node** | ✅ v24.14.1 on Windows 10.0.26200 |
| **Tailscale** | ⚪ Off |
| **Memory Plugin** | ⚠️ Enabled but unavailable |
| **Heartbeat** | ✅ 30m interval |

**Security Audit** ⚠️ 0 critical · 4 warn · 1 info

| Warning | Risk | Fix |
|---------|------|-----|
| `allowInsecureAuth=true` | Medium | Disable when not debugging |
| `trustedProxies` empty | Low | OK for loopback-only |
| Some `denyCommands` ineffective | Low | Use exact command names |

**Key Issues:**
1. **Update available** — run `openclaw update` to upgrade
2. **`allowInsecureAuth`** — only keep enabled if actively debugging; otherwise disable
3. **Memory unavailable** — the memory plugin is enabled but not accessible

**Recommendations:**
- Run `openclaw update` to get the latest version
- If you don't need insecure auth debugging, disable it in config
- Otherwise, your setup looks solid for a local workstation deployment

Want me to fix the warnings or run a deeper audit (`--deep`)?
user: Sender (untrusted metadata):
```json
{
  "label": "openclaw-control-ui",
  "id": "openclaw-control-ui"
}
```

[Tue 2026-04-07 18:43 GMT+8] 做更深入的审计
assistant: Running deep audit now.

assistant: **深度审计报告** 🔍

---

## 📡 网络暴露面

| Port | Process | Interface | 说明 |
|------|---------|-----------|------|
| **18789** | OpenClaw (PID 19120) | `127.0.0.1` + `::1` | Gateway 主端口 ✅ 仅本地 |
| **18791** | OpenClaw (PID 19120) | `127.0.0.1` | Gateway 辅助端口 ✅ 仅本地 |
| 135, 445, 7680 | System | `0.0.0.0` / `::` | Windows RPC/SMB（系统级，无法禁用）|

**结论**: Gateway 仅绑定本地回环，暴露面极小 ✅

---

## 🔐 安全配置

| 项目 | 状态 | 说明 |
|------|------|------|
| Gateway bind | ✅ | `loopback` — 不对外暴露 |
| Auth mode | ✅ | Token 认证已启用 |
| Tailscale | ⚠️ off | 未安装/未连接 |
| Webhooks | ✅ | 已禁用 |
| Internal hooks | ✅ | 已启用（boot, session-memory 等） |
| Browser control | ⚠️ | 已启用 — 注意隐私风险 |
| tools.elevated | ⚠️ | `coding` profile — exec 权限较高 |
| allowInsecureAuth | 🔴 | `true` — 如非调试必须关闭 |

---

## ⚠️ 需立即处理

**1. `allowInsecureAuth: true`（高风险）**
```
gateway.controlUi.allowInsecureAuth=true
```
这条允许在非安全上下文中绕过设备认证。如果 Gateway 不需要调试，建议关闭。

**2. `denyCommands` 无效（中/低风险）**
你配置了 `camera.snap`、`sms.send` 等禁止命令，但 OpenClaw 的 `denyCommands` 只匹配精确命令 ID，不支持 shell 文本过滤。真正的限制需要通过 `tools.exec` policy 或从 `allowCommands` 中移除这些命令 ID。

**3. Memory 插件不可用**
```
Memory: enabled (plugin memory-core) · unavailable
```
内存插件已启用但无法访问 — 可能是依赖未安装或配置问题。

**4. Tailscale 未安装**
```
error: spawn tailscale ENOENT
```
如果你需要远程访问，建议安装 Tailscale。

---

## 📋 完整配置分析

```
gateway.bind = loopback        ✅ 本地仅限
gateway.controlUi.allowInsecureAuth = true   🔴 需确认
gateway.nodes.denyCommands     ⚠️  无效（见上文）
tools.profile = coding          ⚠️  exec 权限高
session.dmScope = per-channel-peer  ✅ 隔离良好
hooks.internal = enabled        ✅
plugins.entries.tavily         ✅  已配置
```

---

## 🛡️ 修复建议

**立即修复（如果不需要调试）:**
```bash
openclaw config set gateway.controlUi.allowInsecureAuth false
```

**建议（可选）:**
1. 如果不需要浏览器控制，考虑禁用
2. 安装 Tailscale 以实现安全远程访问
3. 修复 memory-core 插件问题
4. 审查 `tools.exec` policy 是否需要收紧

---

**是否需要我帮你修复 `allowInsecureAuth` 或进行其他配置调整？**

---
name: context-compression
description: >
  Context engineering for long-running agent sessions. Includes: Claude Code System Reminders mechanism, Claude Code budget allocation + progressive truncation (CC-1180), structured summarization, tokens-per-task optimization, artifact trail, and compaction recovery.
  Trigger: compress context, summarize history, tokens warnings, agent forgets, session exceeds limits.
---

# Context Engineering — 上下文压缩与长期会话管理

_融合 Claude Code System Reminders 机制 × 上下文工程最佳实践 × Tokens-Per-Task 优化_

## 核心问题

长期会话的头号敌人：**遗忘**

Claude Code 发现：在几百步之后，Agent 会忘记：
- 最初的任务是什么
- 已经完成了什么
- 接下来的计划是什么

**解决思路不是更长的上下文，而是更好的提醒机制。**

---

## Claude Code 的 System Reminders 机制

Claude Code 不靠更长上下文解决这个问题，而是**周期性注入动态提醒**：

```markdown
<system-reminder>
你的 TODO 列表当前是空的。
如果任务需要 TODO 列表，请使用 TodoWrite 工具创建。
不要向用户提及此提醒。
</system-reminder>
```

```markdown
<system-reminder>
你的 TODO 列表已更新：
- [进行中] 实现登录API
- [待开始] 编写测试
- [待开始] 更新文档

继续推进当前任务，完成后更新 TODO。
</system-reminder>
```

**关键设计：**
- 每次工具调用后动态生成
- 附在用户消息上一起发送
- 内容取决于当前状态（TODO、任务阶段等）
- 重复提醒确保不会遗忘

---

## 上下文压缩 vs System Reminders

| 方案 | 优点 | 缺点 |
|------|------|------|
| **System Reminders** | 不丢信息、实时更新、无需压缩 | Token 开销（每次都带） |
| **传统压缩** | 减少 Token | 有损、可能遗忘关键细节 |
| **混合方案** | 两者结合最优 | 实现复杂 |

**Claude Code 的选择**：System Reminders 为主，压缩为辅。

---

## 何时激活

| 触发词 | 场景 |
|--------|------|
| "压缩上下文" | 用户明确要求压缩 |
| "总结对话历史" | 需要摘要 |
| "太长了" | Token 过多警告 |
| "你忘了吗" | Agent 遗忘迹象 |
| "tokens" / "上下文" | 讨论上下文管理 |
| 会话超过 50 轮 | 自动触发检查 |

---

## 核心策略一：TODO 驱动（Claude Code 模式）

### 为什么 TODO 比计划更好？

1. **结构化** — 每条任务有状态（进行中/已完成）
2. **可操作** — 下一件事很明确
3. **机器可读** — 工具可以直接理解和更新
4. **周期性提醒** — 通过 System Reminder 强制保持

### TODO 列表格式

```json
{
  "todos": [
    { "id": "1", "content": "分析现有代码结构", "status": "completed", "priority": "high" },
    { "id": "2", "content": "实现 /login 路由", "status": "in_progress", "priority": "high" },
    { "id": "3", "content": "实现 JWT 验证", "status": "pending", "priority": "high" },
    { "id": "4", "content": "运行测试验证", "status": "pending", "priority": "medium" }
  ]
}
```

### TODO 创建时机

**第一个工具调用通常是创建 TODO 列表**。如果任务需要超过 2 个步骤，立即创建。

### TODO 更新时机

- 完成一个任务 → 更新状态 + 启动下一个
- 用户新增需求 → 添加到列表
- 遇到阻塞 → 标记并说明原因

### TODO 系统提醒模板

```markdown
<system-reminder>
你的 TODO 列表：
{{current_todos}}

{{if_in_progress}}继续推进 [进行中] 任务。
{{if_completed}}标记完成并启动下一个。
{{if_blocked}}输出"阻塞: [原因]"，等待指示。
不要向用户提及此提醒。
</system-reminder>
```

---

## 核心策略二：Structured Summary（结构化摘要）

### 为什么结构化比纯文本更好？

结构化摘要有**强制填入的槽位**，防止静默遗忘：

```markdown
## Session Intent
[用户最初的目标是什么]

## Files Modified
- file-a.ts: 修改内容摘要
- file-b.ts: 修改内容摘要

## Decisions Made
- [决策1] - 原因
- [决策2] - 原因

## Current State
- 完成度：X/Y 任务
- 状态：进行中/阻塞/完成

## Next Steps
1. [下一步1]
2. [下一步2]
```

**与 System Reminders 的区别：**
- System Reminders → 短周期、实时、附在每条消息上
- Structured Summary → 长周期、总结、可丢失细节

### 何时更新摘要

| 触发 | 动作 |
|------|------|
| 完成一个 TODO | 更新 Files Modified + Next Steps |
| 做一个重大决策 | 添加到 Decisions Made |
| 遇到阻塞 | 更新 Current State + 说明原因 |
| 完成阶段转换 | 生成新的结构化摘要段落 |

---

## 核心策略三：Claude Code 预算分配体系

Claude Code 的压缩不是"尽量压"，而是**提前分配预算**。

### Claude Code 压缩后的 Token 预算

```
Post-Compact Token Budget: 50,000 tokens
├─ 文件恢复预算：25,000（最多 5 个文件 × 5,000）
├─ 技能恢复预算：25,000
└─ 摘要消息本身：剩余
```

### 渐进截断策略（CC-1180 修复）

当压缩请求本身超长时（Prompt Too Long），Claude Code 不是放弃，而是**渐进截断**：

```typescript
// 策略：去掉最老的 API 调用组，直到能压缩成功
for (const group of groups) {
  acc += roughTokenCountEstimation(group)
  dropCount++
  if (acc >= tokenGap) break
}
```

### 图片/媒体处理

```typescript
// 图片不参与压缩——太大
// 替换为文本标记，保持结构完整
if (block.type === 'image') {
  return [{ type: 'text', text: '[image]' }]
}
```

### 文件恢复策略

压缩后**重新读取**最近访问的文件，而不是用摘要：

```typescript
// 1. 记录压缩前的文件状态
const preCompactReadFileState = cacheToObject(context.readFileState)

// 2. 压缩后优先恢复最近访问的文件
const recentFiles = Object.entries(readFileState)
  .sort((a, b) => b.timestamp - a.timestamp)
  .slice(0, maxFiles)  // 最多 5 个

// 3. 但跳过已经在"保留消息"里显示过的
.filter(file => !preservedReadPaths.has(file.filename))
```

### 技能截断策略

```typescript
// 技能文件可能很大（18KB+）
// 保留头部（setup/usage 在头部）而不是整体压缩
const SKILL_TRUNCATION_MARKER =
  '\n\n[... skill content truncated for compaction]'

function truncateToTokens(content, maxTokens) {
  if (roughTokenCountEstimation(content) <= maxTokens) {
    return content  // 不用截断
  }
  const charBudget = maxTokens * 4 - marker.length
  return content.slice(0, charBudget) + marker
}
```

### PTL Retry 机制

```typescript
// 压缩请求本身超长？截断重试，最多 3 次
if (summary?.startsWith(PROMPT_TOO_LONG_ERROR_MESSAGE)) {
  const truncated = truncateHeadForPTLRetry(messages)
  if (!truncated) throw new Error('无法压缩')
  // 重试...
}
```

---

## 核心策略五：Tokens-Per-Task 优化

### 错误的指标：Tokens-Per-Request

节省了 0.5% 的 token，但导致 20% 的重复获取？**实际浪费了更多。**

### 正确的指标：Tokens-Per-Task

完成一个任务**从开始到结束**的总消耗。

### 优化原则

| 原则 | 说明 |
|------|------|
| **先测量再压缩** | 确认压缩真的省了 |
| **保留关键信息** | 文件路径、错误信息、决策理由 |
| **增量优于全量** | 只压缩新增，不要重建 |
| **追踪重获取频率** | 重获取增加说明压缩有损 |

---

## 核心策略四：Artifact Trail（工件追踪）

上下文压缩的最大弱点：**文件追踪丢失**。

评估显示：工件追踪质量仅 2.2-3.0 分（满分5分）。

### 什么是 Artifact Trail？

记录每个文件的操作历史：
- 创建 / 修改 / 删除
- 读取但未修改
- 关键函数和变量名

### 文件状态追踪表

```markdown
## Artifact Trail

| 文件 | 状态 | 关键内容 |
|------|------|---------|
| auth/login.ts | modified | 新增 validateToken() |
| auth/jwt.ts | created | JWT 生成和验证 |
| config/redis.ts | read-only | 检查连接池配置 |
| middleware/cors.ts | read-only | 确认 CORS 配置 |
```

### 防止丢失的方法

1. **显式记录** — 每完成一个文件操作，立即更新追踪表
2. **嵌入 TODO** — TODO 列表中包含文件名
3. **System Reminder 提醒** — 定期问"哪些文件被修改了？"

---

## 压缩触发策略

| 策略 | 触发点 | 权衡 |
|------|--------|------|
| **固定阈值** | 上下文达 70-80% | 简单但可能过早压缩 |
| **滑动窗口** | 保留最近 N 轮 + 摘要 | 可预测大小 |
| **重要性** | 优先压缩低相关内容 | 复杂但保留信号 |
| **任务边界** | 逻辑任务完成时压缩 | 摘要干净但时机不定 |

**推荐**：滑动窗口 + 结构化摘要

---

## 三阶段压缩工作流

适用于超大代码库（5M+ token 系统）：

### Phase 1：研究阶段
- 产出：架构分析文档
- 输入：架构图、文档、关键接口
- 压缩后：单篇分析文档

### Phase 2：规划阶段
- 产出：实现规格说明
- 输入：研究文档
- 压缩后：约 2000 词的规格说明

### Phase 3：执行阶段
- 产出：实际代码
- 上下文：聚焦规格说明而非原始代码库探索

---

## Probe-Based 评估（压缩质量检测）

压缩后问自己这些问题：

| 问题 | 测试什么 | 正确示例 |
|------|---------|---------|
| "原来的错误是什么？" | Recall | "401 Unauthorized，JWT 验证失败" |
| "我们修改了哪些文件？" | Artifact Trail | "auth/login.ts, config/redis.ts" |
| "接下来该做什么？" | Continuation | "完成 JWT 验证然后写测试" |
| "为什么选这个方案？" | Decision | "Redis 连接池性能更好" |

如果答不上来或答错 → **压缩过度，需要调整**。

---

## System Reminders 实现模板

### 初始提醒（Session 开始）

```markdown
<system-reminder>
做用户要求的事，不多不少。
不要主动创建文档文件（*.md）或 README。
优先编辑现有文件，而非创建新文件。
如果任务需要多个步骤，使用 TodoWrite 创建 TODO 列表。
</system-reminder>
```

### 空 TODO 提醒

```markdown
<system-reminder>
你的 TODO 列表当前是空的。
如果任务需要多个步骤，请使用 TodoWrite 创建。
如果不需要多步骤，请忽略此提醒。
不要向用户提及此提醒。
</system-reminder>
```

### 定期进度提醒

```markdown
<system-reminder>
你的 TODO 列表已更新。
当前：[进行中] 任务描述
进度：X/Y 完成

继续推进当前任务。
完成后更新 TODO 列表并启动下一个。
不要向用户提及此提醒。
</system-reminder>
```

### 阻塞提醒

```markdown
<system-reminder>
你的 TODO 列表显示 [任务] 处于阻塞状态。
原因：[用户说明或自行判断的原因]
等待中请输出"阻塞: [简要原因]"，不要继续。
</system-reminder>
```

---

## 实用技巧

### 防止遗忘检查清单

每完成一次工具调用后，快速自问：

- [ ] 我知道最初的任务目标吗？
- [ ] 我知道当前在做什么吗？
- [ ] 我知道接下来该做什么吗？
- [ ] 我知道哪些文件被改过了吗？

如果任何一个答不上来 → **立即生成结构化摘要或 System Reminder**。

### 增量摘要优于全量重建

不要每次都重建整个摘要：

```
旧方式：读取全部历史 → 生成新摘要（丢失信息）
新方式：旧摘要 + 新增内容 → 合并更新（保留全部）
```

### 重获取检测

如果发现自己经常需要"刚才我们说到哪了"，说明：
1. System Reminder 频率不够
2. 结构化摘要没有及时更新
3. 上下文压缩过于激进

---

## 快速参考

| 场景 | 行动 |
|------|------|
| Session 开始 | 附初始 System Reminder |
| 空 TODO | 附空 TODO 提醒 |
| 工具调用后 | 附 TODO 进度提醒 |
| 上下文 > 50% | 检查是否需要压缩 |
| 完成阶段性任务 | 更新结构化摘要 |
| 感觉"忘了" | 立即生成结构化摘要 |

---

## 相关技能

| 技能 | 关系 |
|------|------|
| `delegate-task` | 子代理也用 System Reminders 机制 |
| `coding-master` | TODO 驱动是其中一部分 |
| `self-improving-agent` | 错误记录防止重复遗忘 |

---

_基于 Claude Code System Reminders 机制 × Context Engineering 研究构建_

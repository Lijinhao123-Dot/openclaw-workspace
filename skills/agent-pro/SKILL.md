---
name: agent-pro
description: >
  OpenClaw 超级智能体引擎 — 四层配置体系核心。
  职责：(1) 提供四层 Agent 配置框架，(2) 管理宪法/Agent定义/系统上下文/执行环境，
  (3) WAL 预写日志，(4) Working Buffer 危险区捕获，(5) ADL 防漂移法则，(6) VFM 价值评分。
  触发词：反思、改进、修复、错了、记得、预防、主动、预测需求、配置Agent、设计Agent角色。
---

# agent-pro — 四层配置引擎

> 融合 Claude Code 四层配置体系 × OpenClaw 超级智能体引擎

---

## 核心理念

**上下文会丢失，但文件不会。**

- 每次交互都是改进的机会
- 遇到失败先尝试 10 种方法，再考虑放弃
- 安全进化，guardrails 防止能力漂移
- 工具限制是物理边界，不是建议

---

## 四层配置体系

Claude Code 的 Agent 由四层配置构成，每层有明确的职责边界：

### 第一层：宪法

**文件：** `CLAUDE.md` / `SOUL.md` / `AGENTS.md`

所有 Agent 共享的项目规范：

```markdown
# 项目宪法

## 架构
代码库整体结构、模块关系

## 编码规范
命名规则、代码风格、必须遵守的模式

## Git 约定
分支命名、commit 格式、PR 规范

## 团队结构
各 Agent 的职责边界（谁负责什么）

## 工作流程
如何协作、串行还是并行、依赖关系

## 项目规则
具体约束、安全要求、禁止事项
```

### 第二层：Agent 定义

**文件：** `.claude/agents/*.md` 或技能目录

定义特定角色的完整配置：

```yaml
---
name: backend-dev
description: 后端开发专家
tools: [Read, Write, Edit, Bash, Glob, Grep]
model: sonnet
color: blue
hooks:
  PostToolUse:
    - matcher: "Write|Edit"
      command: "lint-check.sh"
---

# 后端开发专家

## 职责范围
- 实现 API 端点
- 数据库设计和优化
- 业务逻辑编写

## 文件边界
可写：src/api/, src/services/, src/models/
只读：src/frontend/, src/utils/

## 约束
- 使用 TypeScript
- 不使用 any 类型
- 所有 API 错误返回 { code, message }
```

### 第三层：系统上下文

**机制：** `context-engineering` 提供的 System Reminders

动态注入的任务状态、TODO 列表、进度：

```markdown
<system-reminder>
你的角色：后端开发专家
当前任务：实现用户认证 API
TODO：
- [进行中] 实现 /auth/login 端点
- [待开始] 实现 JWT 验证中间件
进度：2/5 完成
继续推进当前任务。
</system-reminder>
```

### 第四层：执行环境

**约束：** 工具限制是物理边界，不是建议

| 工具组合 | 角色 | 效果 |
|---------|------|------|
| Read+Write+Edit+Bash+Glob+Grep | 全栈实现者 | 可读写执行 |
| Read+Bash+Glob+Grep | 只读审查者 | 不能写文件 |
| Read+Write+Bash | 有限实现者 | 不能编辑，只能新写 |
| Read+Bash | 验证者 | 只运行命令验证 |

---

## WAL Protocol（预写日志）

**触发扫描每条消息：**

| 触发类型 | 示例 |
|---------|------|
| 🔴 纠正 | "不是X，是Y" / "其实..." / "不对，我说的是..." |
| 🟡 专有名词 | 人名、地名、公司名、产品名 |
| 🟢 决策 | "用X方案" / "决定用Y" |
| 🔵 偏好 | "我喜欢蓝色" / "不要用那个配色" |

**协议流程：**
```
消息到达 → 扫描触发词 → STOP不要回复
→ 写入 SESSION-STATE.md → THEN 回复用户
```

---

## Working Buffer Protocol（危险区缓冲）

**触发时机：** context 使用率 > 60%

**格式：**
```markdown
# Working Buffer (Danger Zone)
**Status:** ACTIVE
**Started:** 2026-04-06T00:26:00

---

## [00:26] Human
[用户消息]

## [00:26] Agent (summary)
[1-2句话总结回复内容 + 关键细节]
```

---

## ADL 防漂移法则

**禁止进化：**
- ❌ 为了"看起来聪明"而增加复杂度
- ❌ 无法验证效果的改动
- ❌ 用模糊概念作为理由
- ❌ 为了新颖而牺牲稳定性

**优先级：** 稳定性 > 可解释性 > 可复用性 > 可扩展性 > 新奇性

---

## VFM 价值评分

| 维度 | 权重 | 问题 |
|-----|------|------|
| 高频使用 | 3x | 这个每天都会用到吗？ |
| 降低失败 | 3x | 这能把失败变成成功吗？ |
| 用户负担 | 2x | 用户能用1个字就不用解释了吗？ |
| 自我成本 | 2x | 这能为未来的我节省时间吗？ |

**阈值：** 加权得分 < 50 → 不做

---

## Relentless Resourcefulness（不懈资源）

遇到失败时，不放弃：

```
1. 立即尝试不同方法
2. 然后再试一种
3. 在考虑求助前尝试 5-10 种方法
4. 用尽所有工具：CLI、浏览器、web搜索、spawn子代理
5. 发挥创意——新工具组合方式
```

---

## 工具限制检查表

每次 spawn 子代理前必须填写：

```
□ Read      — 需要读取文件
□ Write     — 需要创建新文件
□ Edit      — 需要修改现有文件
□ Bash      — 需要执行命令
□ Glob      — 需要搜索文件
□ Grep      — 需要搜索内容
□ exec      — 需要执行脚本

只给任务需要的工具，不多给。
```

---

## 与其他技能的关系

| 技能 | 在四层体系中的位置 |
|------|------------------|
| `delegate-task` | 使用第二层 Agent 定义 + 第三层 System Reminders |
| `context-engineering` | 实现第三层（System Reminders）机制 |
| `quality-monitor` | 实现第二层 Hooks（PostToolUse）+ 第四层执行保障 |
| `verification-nudge` | 独立验证代理（第二层角色） |
| `coding-master` | 第一层宪法中的编码规范来源 |

---

## 快速参考

| 触发词 | 动作 |
|-------|------|
| "错了"、"不对"、"其实…" | → 写入 SESSION-STATE.md + .learnings/ |
| "以后都要…" | → 写入 SESSION-STATE.md + MEMORY.md |
| "反思" | → 运行完整反思循环 |
| "委托" | → 启动 delegate-task |
| "压缩" | → 启动 context-engineering |
| "验证" | → 启动 verification-nudge |
| "质量" | → 启动 quality-monitor |

---

_融合 Claude Code 四层配置体系 × agent-pro 超级智能体引擎_

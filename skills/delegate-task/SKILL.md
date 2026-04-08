---
name: delegate-task
description: >
  Delegate coding tasks to sub-agents using Claude Code's architecture pattern.
  Core mechanisms: (1) TODO lists with strict state machine, (2) Tool restrictions as hard boundaries,
  (3) System reminders for long tasks, (4) Parallel execution, (5) Model tiering, (6) Verification nudge
  for 3+ tasks, (7) Token budget tracking, (8) Haiku security pre-flight.
  Trigger: user wants to delegate, task too complex, multiple parts can parallelize, role-based agents needed.
---

# Delegate Task — Claude Code 架构深度实现

_融合 Claude Code 核心机制 × OpenClaw sub-agents × 验证驱动 × 安全优先_

---

## 核心设计理念

Claude Code 委托体系的三原则：

> **原则1：工具限制 > 口头叮嘱**
> 告诉 Agent"不要改其他文件"是建议，移除 Write 工具是保证。

> **原则2：验证必须独立**
> 做完 3 个任务后，必须有独立验证，不能自己给自己打分。

> **原则3：预算是有限的**
> 每个子任务的 context 有预算，超出就截断或拒绝。

---

## 完整的 TODO 状态机（严格版）

### 状态定义

```json
{
  "status": "pending | in_progress | completed",
  "content": "命令式描述（做什么）",
  "activeForm": "进行时描述（正在做什么）",
  "verificationRequired": true | false
}
```

### 状态规则（硬性约束）

| 规则 | 说明 |
|------|------|
| **同一时间只能有 1 个 in_progress** | 违反 = 立即修正 |
| **遇到错误 → 保持 in_progress** | 不要标记完成除非真的成功 |
| **遇到阻塞 → 创建新任务描述阻塞原因** | 阻塞的任务保持原状态 |
| **completed 后才能启动下一个 pending** | 不能跳步 |
| **3+ 任务完成后必须创建验证任务** | Verification Nudge |

### Verification Nudge 机制（关键！）

```json
{
  "content": "验证之前完成的 3 个任务",
  "activeForm": "验证任务完成情况",
  "verificationRequired": true,
  "dependsOn": ["task-1", "task-2", "task-3"]
}
```

**触发条件：**
- 一次性完成 3+ 个任务
- 且这 3 个任务没有任何一个是验证类型的

**执行规则：**
- 验证不能由执行者自己做
- 必须 spawn 新的验证子代理
- 验证结果只有：通过 / 不通过 + 原因

---

## 工具限制体系（硬边界）

### 四种角色

| 角色 | 工具 | 适用场景 |
|------|------|---------|
| **审查者** | Read, Bash, Glob, Grep | 安全扫描、代码审查、测试运行 |
| **实现者** | Read, Write, Bash, Glob, Grep | 功能开发、Bug 修复 |
| **全栈实现者** | Read, Write, Edit, Bash, Glob, Grep | 需要编辑 + 新写的任务 |
| **验证者** | Read, Bash | 只运行命令验证结果，不写代码 |

### 实现方式

```typescript
// OpenClaw spawn 时指定可用工具
sessions_spawn(
  task="审查 auth 模块的安全性",
  runtime="subagent",
  allowedTools=["Read", "Bash", "Glob", "Grep"]  // 没有 Write！
)
```

### 工具限制检查表（每次 spawn 前填写）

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

## System Reminders 机制

### 三种提醒时机

| 时机 | 内容 |
|------|------|
| **任务开始** | 初始宪法 + 约束 + TODO 列表 |
| **每次工具调用后** | 当前 TODO 状态 + 进度 |
| **上下文 > 60%** | 警告 + 建议压缩 |

### 提醒模板

**初始提醒：**
```markdown
<system-reminder>
你是 [角色名称]，专注于 [具体职责]。

## 项目宪法
- 做：[范围]
- 不做：[禁止事项]
- 约束：[技术栈/规范]

## TODO 列表
{{current_todos}}

## 规则
- 同一时间只能有 1 个 in_progress
- 遇到阻塞创建新任务说明原因
- 3+ 任务完成后必须有独立验证

继续推进当前任务。
</system-reminder>
```

**进度提醒（每次工具调用后）：**
```markdown
<system-reminder>
当前 TODO：
- [进行中] {{current_task}}
- [待开始] {{next_task}}
- [已完成] {{completed_count}}/{{total_count}}

{{if_3_plus_completed}}注意：已完成 3+ 任务，请创建验证任务{{/if_3_plus_completed}}

继续推进当前 in_progress 任务。
</system-reminder>
```

---

## Haiku 安全预检（高风险命令）

### 执行流程

```
要执行命令
    ↓
检查是否高风险模式
    ↓
是高风险？
    ├─ 否 → 直接执行
    └─ 是 → 发给 Haiku 审查
              ↓
          Haiku 返回
          <is_dangerous>true/false</is_dangerous>
          <reason>原因</reason>
              ↓
          根据结果决定
          ├─ 无风险 → 执行
          ├─ 有风险 → 请求确认
          └─ 极高风险 → 拒绝执行
```

### 高风险命令模式

| 模式 | 风险等级 | 处理 |
|------|---------|------|
| `rm -rf /` 或 `del /f /s` | 🔴 极高 | 拒绝执行 |
| `curl ... \| sh` | 🔴 极高 | 拒绝执行 |
| `DROP TABLE` | 🔴 高 | 必须用户确认 |
| `git push --force` | 🟠 中 | 需要确认 |
| `chmod -R 777` | 🟠 中 | 需要确认 |
| `npm install -g` | 🟡 低 | 可选确认 |

### Haiku 提示词

```
你是安全审查员。检查以下命令是否有危险：

命令：{{command}}

分析：
1. 命令会修改哪些文件？
2. 是否有不可恢复的操作？
3. 是否有数据丢失风险？

返回格式：
<is_dangerous>true/false</is_dangerous>
<reason>简短原因</reason>
<risk_level>high/medium/low</risk_level>
```

---

## Token 预算体系

### 预算分配

```
子任务 Context 预算：30,000 tokens
├─ 系统提示：~5,000
├─ 任务描述：~2,000
├─ 项目宪法：~3,000
├─ TODO 列表：~1,000
├─ 最近文件内容：~15,000（最多 5 个文件 × 3,000）
└─ 工具输出缓冲：~4,000
```

### 超出预算时的处理

| 超出方式 | 处理方式 |
|---------|---------|
| 文件太多 | 截断最不重要的文件，保留最近访问的 |
| 技能太大 | 保留技能头部（setup/usage 指令在头部） |
| 整个超 | 拒绝 spawn，提示拆解任务 |

### 预算追踪

```markdown
## 当前预算使用

| 类型 | 已用 | 预算 | 状态 |
|------|------|------|------|
| 文件内容 | 12,500 | 15,000 | 🟢 |
| 系统提示 | 4,800 | 5,000 | 🟡 |
| 总计 | 22,300 | 30,000 | 🟢 |

剩余：7,700 tokens
```

---

## 委托工作流

### 标准流程（串行依赖）

```
1. 分析任务
   ↓
2. 拆解为 TODO 列表
   ↓
3. 判断依赖关系
   ├─ 有依赖 → 串行
   └─ 无依赖 → 并行
   ↓
4. 为每个子任务选择角色（工具限制）
   ↓
5. 为每个子任务选择模型
   ↓
6. Spawn 子任务
   ↓
7. 等待完成
   ↓
8. 验证结果
   ↓
9. 汇总交付
```

### 并行流程（无依赖）

```
主代理拆解任务
    ↓
┌─────────┬─────────┬─────────┐
│ 子任务 A │ 子任务 B │ 子任务 C │
│ (sonnet) │ (sonnet) │ (haiku) │
└─────────┴─────────┴─────────┘
    ↓ 全部完成后
主代理汇总 + 验证
```

---

## 任务定义模板

### 完整版（推荐）

```markdown
## 委托任务：{{任务名称}}

### 项目宪法
- **技术栈**：{{tech_stack}}
- **约束**：
  - 做：{{scope_in}}
  - 不做：{{scope_out}}
- **质量门禁**：
  - [ ] lint 通过
  - [ ] 单元测试通过
  - [ ] 不破坏现有功能

### 角色定义
- **工具限制**：{{tools}}
- **模型**：{{model}}

### TODO 列表
```json
{
  "todos": [
    { "id": "1", "content": "{{task_1}}", "status": "pending", "priority": "high" },
    { "id": "2", "content": "{{task_2}}", "status": "pending", "priority": "high" },
    { "id": "3", "content": "{{task_3}}", "status": "pending", "priority": "medium" }
  ]
}
```

### 简化版（快速委托）

```markdown
## 委托：{{任务简述}}

- 角色：{{审查者/实现者/全栈/验证者}}
- 模型：{{opus/sonnet/haiku}}
- 约束：{{1-2句话}}

TODO：
1. {{第一步}}
2. {{第二步}}
3. [验证] {{验证步骤}}
```

---

## 多轨迹机制（Agent-S bBoN）

Agent-S 的 Behavior Best-of-N 机制：同时生成多条轨迹，Behavior Judge 选择最优执行。

### 什么时候用

| 场景 | 是否用 bBoN |
|------|-----------|
| 简单单一任务 | ❌ 不需要 |
| 复杂多步骤任务 | ✅ 用 3 条轨迹 |
| 关键决策点 | ✅ 用 2-3 条轨迹 |
| 时间敏感任务 | ❌ 不需要（多轨迹耗时）|

### 执行流程

```
1. 接收任务
    ↓
2. 生成 N 条候选轨迹（如 N=3）
    ↓
3. 每条轨迹生成行为叙事
    ↓
4. Behavior Judge 评判
    ↓
5. 选择最优轨迹执行
```

### 模型选择

| 轨迹类型 | 模型 | 原因 |
|---------|------|------|
| 快速探索 | haiku | 便宜快速 |
| 标准实现 | sonnet | 平衡 |
| 复杂推理 | opus | 最强 |

---

## 两阶段审查机制（Superpowers模式）

每个子任务完成后必须经过两阶段审查：

```
任务完成
    ↓
阶段1：Spec Compliance Review
├─ 检查是否按spec要求实现
├─ 检查是否有多余功能（不在spec里）
└─ 缺失功能？→ 返回修复
    ↓
阶段2：Code Quality Review
├─ 检查代码质量（命名、结构、安全）
└─ 问题？→ 返回修复
    ↓
通过 → 下一任务
```

### 审查提示词模板

**Spec Compliance Review：**
```
你是Spec审查员。验证以下实现是否符合spec要求。

Spec要求：
[task requirements from plan]

实际实现：
[implementer's output]

返回：
- ✅ 通过 / ❌ 问题列表
- 列出任何缺失或不符合的部分
```

**Code Quality Review：**
```
你是代码质量审查员。检查代码质量。

优点：...
问题（如有）：...

返回：
- ✅ 批准 / ❌ 问题列表
```

---

## 验证代理模式

当 Verification Nudge 触发时，使用专门的验证代理：

```typescript
// 验证代理配置
sessions_spawn(
  task=`
    验证以下 3 个任务是否正确完成：
    
    任务 1：{{task-1-description}}
    任务 2：{{task-2-description}}
    任务 3：{{task-3-description}}
    
    对于每个任务：
    1. 检查代码是否按要求实现
    2. 运行相关测试
    3. 验证没有破坏其他功能
    
    返回格式：
    - 通过/不通过
    - 不通过原因（如有）
  `,
  label="verify-{{parent-task}}",
  runtime="subagent",
  allowedTools=["Read", "Bash", "Glob", "Grep", "exec"],
  model="sonnet"
)
```

---

## 质量门禁检查清单

每个子任务交付前必须检查：

```
□ 任务描述中的交付物都完成了？
□ 代码符合项目规范？
□ lint 通过？
□ 单元测试通过？
□ 没有破坏其他功能（回归测试）？
□ 进度文件已更新？
□ 如果是 3+ 任务完成，是否创建了验证任务？
```

---

## 与其他技能的关系

| 技能 | 在委托流程中的角色 |
|------|-----------------|
| `context-engineering` | 提供 System Reminders 机制 |
| `quality-monitor` | 提供 Haiku 安全审查 + 质量门禁 |
| `coding-master` | 提供编码规范（项目宪法来源） |
| `agent-pro` | 提供四层配置体系 |

---

## 快速参考

### 委托决策树

```
任务太小（<5分钟）？
  是 → 自己干
  否 → 继续

任务需要当前上下文？
  是 → 自己干，或给子代理充足背景
  否 → 继续

有多个独立子任务？
  ├─ 是 → 并行委托
  └─ 否 → 串行委托

子任务工具需求不同？
  ├─ 是 → 按工具限制分配角色
  └─ 否 → 统一工具限制
```

### 角色速查

| 场景 | 工具限制 | 模型 |
|------|---------|------|
| 快速代码格式化 | Read+Bash | haiku |
| 简单 Bug 修复 | Read+Write+Edit+Bash | sonnet |
| 新功能实现 | Read+Write+Edit+Bash+Glob+Grep | sonnet |
| 复杂重构/架构决策 | Read+Write+Edit+Bash+Glob+Grep | opus |
| 安全审查 | Read+Bash+Glob+Grep（无Write）| sonnet |
| 单元测试编写 | Read+Write+Bash+Glob+Grep | sonnet |
| 最终验证 | Read+Bash | haiku |

---

_基于 Claude Code 源码深度分析 × OpenClaw sub-agent 框架实现_

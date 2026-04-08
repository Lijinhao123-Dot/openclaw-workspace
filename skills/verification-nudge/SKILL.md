---
name: verification-nudge
description: >
  Claude Code's verification nudge mechanism — when 3+ tasks complete without a verification step,
  this skill automatically triggers an independent verification agent.
  Core pattern: completion ≠ correctness; only independent verification proves quality.
  Trigger: 3+ tasks completed, task completion, quality assurance, independent verification needed.
---

# Verification Nudge — 独立验证机制

_基于 Claude Code 源码的验证驱动质量保障体系_

---

## 核心问题

Claude Code 发现了一个关键问题：

> **Agent 做完任务后自己验证自己 = 无效验证**
> 自己写的代码自己测，自己打分，永远觉得对。

解决方案：**验证必须由独立的代理执行**。

---

## 验证 Nudge 触发规则

### 触发条件

```
条件 1：一次性完成 3+ 个任务
条件 2：这 3+ 个任务没有任何一个是"验证"类型的
条件 3：当前没有正在进行的验证任务
```

### 触发时机

```typescript
// 每次 TODO 状态更新后检查
function checkVerificationNeeded(todos) {
  const completedNonVerificationTasks = todos.filter(
    t => t.status === 'completed' &&
         !isVerificationTask(t) &&
         !t.verified
  )
  
  if (completedNonVerificationTasks.length >= 3) {
    // 检查是否已有验证任务
    const hasVerificationTask = todos.some(t => isVerificationTask(t))
    if (!hasVerificationTask) {
      triggerVerificationNudge(completedNonVerificationTasks)
    }
  }
}
```

### 验证任务模板

```json
{
  "id": "verify-{timestamp}",
  "content": "验证之前完成的 3 个任务",
  "activeForm": "正在验证任务完成情况",
  "status": "pending",
  "priority": "high",
  "verificationRequired": true,
  "dependsOn": ["task-1", "task-2", "task-3"]
}
```

---

## 验证代理配置

### 角色定义

```yaml
---
name: verification-agent
description: 独立验证代理，不参与执行，只验证结果
tools: [Read, Bash, Glob, Grep]  # 没有 Write！不能改代码
model: sonnet  # 足够做验证，不需要 Opus
---

# 验证代理

## 职责
- 检查代码是否符合要求
- 运行测试验证功能
- 检查是否破坏现有功能
- **不**修改任何代码

## 约束
- 只能读文件
- 只能运行命令
- 不能写/编辑/删除任何文件
```

### 验证提示词模板

```
你是独立验证代理，负责验证之前完成的任务是否正确。

## 要验证的任务

### 任务 1：{{task-1-description}}
验证要点：
- [具体检查项1]
- [具体检查项2]

### 任务 2：{{task-2-description}}
验证要点：
- [具体检查项1]
- [具体检查项2]

### 任务 3：{{task-3-description}}
验证要点：
- [具体检查项1]
- [具体检查项2]

## 验证流程

对每个任务：
1. 读取相关代码文件
2. 对照任务描述检查实现
3. 运行相关测试
4. 检查是否破坏其他功能

## 返回格式

```
## 验证结果

### 任务 1
- 状态：✅ 通过 / ❌ 不通过
- 原因：[详细说明]

### 任务 2
- 状态：✅ 通过 / ❌ 不通过
- 原因：[详细说明]

### 任务 3
- 状态：✅ 通过 / ❌ 不通过
- 原因：[详细说明]

## 总体结论
- 全部通过 → 标记所有任务为 verified
- 部分失败 → 列出失败原因，等待主代理决策
```
```

---

## 验证类型

### 1. 功能验证

```markdown
## 功能验证

验证内容：
1. 功能是否按描述实现？
2. 输入/输出是否符合预期？
3. 边界情况是否处理？

验证方法：
- 读取代码 → 检查逻辑
- 运行测试 → 验证行为
- 对比需求 → 确认覆盖
```

### 2. 安全验证

```markdown
## 安全验证

验证内容：
1. 是否有注入风险？
2. 权限控制是否正确？
3. 敏感数据是否泄露？

验证方法：
- 代码扫描 → 查找危险模式
- 权限测试 → 验证访问控制
- 依赖检查 → 确认无漏洞依赖
```

### 3. 回归验证

```markdown
## 回归验证

验证内容：
1. 修改是否破坏了现有功能？
2. 相关模块是否仍然正常？
3. 性能是否下降？

验证方法：
- 运行完整测试套件
- 手动测试关键流程
- 对比性能指标
```

### 4. 代码质量验证

```markdown
## 代码质量验证

验证内容：
1. 是否符合项目规范？
2. 是否有明显的代码异味？
3. 文档是否更新？

验证方法：
- lint 检查
- 人工审查关键部分
- 确认文档同步
```

---

## 验证结果处理

### 结果结构

```json
{
  "verificationId": "verify-{timestamp}",
  "timestamp": "2026-04-06T00:20:00Z",
  "tasks": [
    {
      "taskId": "task-1",
      "status": "passed | failed | partial",
      "details": "验证详情",
      "issues": ["问题1", "问题2"]
    }
  ],
  "overallStatus": "passed | failed | partial",
  "verifiedAt": "2026-04-06T00:25:00Z"
}
```

### 处理流程

```
验证完成
    ↓
结果 = 全部通过？
├─ 是 → 标记所有任务为 verified，通知主代理
└─ 否 → 列出失败项，等待主代理决策
          ├─ 主代理决定修复 → 创建修复任务
          ├─ 主代理决定忽略 → 记录原因，继续
          └─ 主代理决定回滚 → 执行回滚
```

### 主代理决策选项

| 决策 | 行动 |
|------|------|
| 修复 | 创建修复任务，分配给原执行者或新代理 |
| 忽略 | 记录忽略原因（必须有理由），继续 |
| 回滚 | 撤销变更，回到验证前状态 |
| 上报 | 用户需要介入决策 |

---

## 验证日志

### 日志格式

```markdown
# 验证日志 - {{date}}

## 验证记录

| ID | 时间 | 验证任务数 | 结果 | 失败项 | 处理 |
|----|------|-----------|------|--------|------|
| V001 | 14:00 | 3 | 全部通过 | - | - |
| V002 | 15:30 | 5 | 部分失败 | 任务2,3 | 修复中 |

## 失败模式分析

| 失败类型 | 出现次数 | 平均修复时间 |
|---------|---------|-------------|
| 边界条件未处理 | 3 | 15分钟 |
| 测试覆盖不足 | 2 | 30分钟 |
| 权限控制错误 | 1 | 45分钟 |

## 改进建议

1. 执行前增加边界条件检查清单
2. 复杂任务完成后自动触发安全验证
3. 建立回归测试基线，每次修改后对比
```

---

## 与其他技能的关系

| 技能 | 协作方式 |
|------|---------|
| `delegate-task` | 提供任务列表，接收验证触发 |
| `quality-monitor` | 提供质量门禁，协同验证结果 |
| `context-engineering` | 验证状态通过 System Reminders 同步 |

---

## 快速参考

### 触发检查表

```
TODO 状态更新后，立即检查：
□ 刚完成的任务数量 >= 3 ？
□ 这些任务中有验证类型任务吗？
□ 当前有正在进行的验证任务吗？

3个都满足 → 立即触发 Verification Nudge
```

### 验证代理启动模板

```
sessions_spawn(
  task="验证以下 {{count}} 个任务是否正确完成：[任务描述]",
  label="verify-{{parent-task-id}}",
  runtime="subagent",
  allowedTools=["Read", "Bash", "Glob", "Grep"],
  model="sonnet"
)
```

---

_基于 Claude Code 源码 verifcation nudge 机制实现_

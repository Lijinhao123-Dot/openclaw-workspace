---
name: super-workflow
description: >
  Superpowers 工作流核心 — 融合 brainstorming × writing-plans × subagent-driven-development × TDD × systematic-debugging。
  核心理念：(1) 不做设计不准写代码，(2) 任务2-5分钟粒度，(3) 两阶段审查，(4) 红绿重构，(5) 根因优先。
  触发词：帮我做、开始实现、写代码、实现功能、修复bug、调试、tdd、开发流程。
---

# Super Workflow — 完整开发工作流

> 融合 Superpowers × Claude Code × OpenClaw sub-agents

---

## 核心铁律（五条）

| # | 铁律 | 违反惩罚 |
|---|------|---------|
| 1 | **设计第一** — 不做设计不准写代码 | 停止，返回设计阶段 |
| 2 | **任务2-5分钟** — 粒度太粗必须拆解 | 停止，重新拆解 |
| 3 | **两阶段审查** — spec compliance → code quality | 跳过 = 质量事故 |
| 4 | **TDD** — 不写实现直到测试失败 | 删除实现重来 |
| 5 | **根因优先** — 不找根因不准fix | 停止，返回Phase 1 |

---

## Phase 1：Brainstorming（设计阶段）

### 硬性规则

```markdown
<HARD-GATE>
不完成设计文档并获得用户审批，不准调用任何实现技能，不准写任何代码。
这适用于所有项目，无论复杂度。
</HARD-GATE>
```

### 设计流程

```
1. 探索项目上下文 → 检查文件、文档、最近提交
2. 问一个问题 → 一次只问一个
3. 提出2-3个方案 → 包含trade-offs和推荐
4. 呈现分节设计 → 逐步审批
5. 写设计文档 → 保存到 docs/superpowers/specs/
6. 自我审查 → 检查占位符、矛盾、模糊
7. 用户审批 → 等待用户批准设计
8. 过渡到规划 → 调用 writing-plans
```

### 设计文档模板

```markdown
# [功能名称] 设计文档

> 日期：YYYY-MM-DD
> 状态：待审批

## 概述
[一句话描述要做什么]

## 背景
[为什么需要这个功能？解决了什么问题？]

## 用户故事
- 作为一个 [角色]，我想要 [功能]，以便 [收益]

## 设计方案

### 方案A：[名称]
**优点：**
- ...

**缺点：**
- ...

### 方案B：[名称]（推荐）
**优点：**
- ...

**缺点：**
- ...

## 架构
[2-3句话描述技术方案]

## 组件
| 组件 | 职责 | 文件 |
|------|------|------|
| ... | ... | ... |

## 数据流
[描述数据如何流动]

## 错误处理
[描述错误处理策略]

## 测试策略
[描述如何测试这个功能]

## 风险与缓解
| 风险 | 缓解措施 |
|------|---------|
| ... | ... |

## 审批

- [ ] 设计已审批
- [ ] 技术方案已确认
- [ ] 测试策略已同意
```

### 关键原则

- **一次问一个问题** — 不要用一堆问题轰炸用户
- **多选优于开放** — 尽量提供选项
- **YAGNI 原则** — 删掉所有不必要的功能
- **增量审批** — 每节设计后立即获取审批

---

## Phase 2：Writing Plans（任务规划）

### 铁律

```
每个步骤必须包含实际内容。
以下都是计划失败：
- "TBD"、"TODO"、"后续实现"
- "添加适当的错误处理"
- "为上述写测试"（没有实际测试代码）
- "类似任务N"（重复代码，不要省略）
```

### 规划流程

```
1. 确定文件结构 → 先规划文件，再拆任务
2. 拆解任务 → 每个任务2-5分钟
3. 写入计划文档 → 保存到 docs/superpowers/plans/
4. 自我审查 → 检查覆盖度、占位符、类型一致性
5. 用户选择执行方式
```

### 计划文档模板

```markdown
# [功能名称] 实施计划

> Agent要求：使用 subagent-driven-development 执行
> 目标：[一句话描述]

**架构：** [2-3句话]
**技术栈：** [关键技术和库]

---

## 文件结构

| 文件 | 职责 |
|------|------|
| src/... | ... |
| tests/... | ... |

---

## 任务列表

### Task 1: [组件名称]

**文件：**
- 创建：`src/path/file.py`
- 修改：`src/path/existing.py:123-145`
- 测试：`tests/path/test.py`

- [ ] **Step 1: 写失败的测试**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: 运行测试确认失败**

```bash
pytest tests/path/test.py::test_name -v
```
预期：FAIL

- [ ] **Step 3: 写最小实现**

```python
def function(input):
    return expected
```

- [ ] **Step 4: 运行测试确认通过**

```bash
pytest tests/path/test.py::test_name -v
```
预期：PASS

- [ ] **Step 5: 提交**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```

---

### Task 2: ...

## 执行选择

**1. 子代理驱动（推荐）** — 每个任务新鲜子代理，两阶段审查
**2. 串行执行** — 在当前session执行，有检查点

你选择哪个？
```

### 任务粒度检查

| 粒度 | 判定 | 行动 |
|------|------|------|
| 2-5分钟 | ✅ 合适 | 继续 |
| 5-15分钟 | ⚠️ 偏大 | 拆成更小步骤 |
| >15分钟 | ❌ 太粗 | 必须拆解 |

---

## Phase 3：Subagent-Driven Development（子代理执行）

### 两阶段审查流程

```
每个任务完成后：
    ↓
阶段1：Spec Compliance Review
    ↓
阶段2：Code Quality Review
    ↓
通过 → 下一任务
失败 → 修复后重审
```

### 模型分级策略

| 任务类型 | 模型 | 原因 |
|---------|------|------|
| 机械实现（1-2文件，清晰spec） | haiku | 快速、便宜 |
| 集成任务（多文件、需判断） | sonnet | 平衡 |
| 架构、审查、设计 | opus | 最强推理 |

### 子代理状态处理

| 状态 | 处理方式 |
|------|---------|
| `DONE` | 进入下一审查阶段 |
| `DONE_WITH_CONCERNS` | 审查关注的点 |
| `NEEDS_CONTEXT` | 提供缺失信息，重派 |
| `BLOCKED` | 评估阻塞原因，决定如何处理 |

### 执行流程图

```
[读取计划，创建TODO]
    ↓
[为Task N dispatch实现子代理]
    ↓
实现子代理有问题？→ 回答问题，继续
    ↓
实现子代理完成 → 自审查 → 提交
    ↓
[dispatch Spec审查子代理]
    ↓
Spec符合？→ 否 → 修复 → 重审
    ↓
是 → [dispatch Code质量审查子代理]
    ↓
质量通过？→ 否 → 修复 → 重审
    ↓
是 → [标记Task N完成]
    ↓
还有更多任务？→ 是 → 循环
    ↓
否 → [最终全量代码审查]
    ↓
[完成分支开发流程]
```

---

## Phase 4：Test-Driven Development（TDD）

### 铁律

```
NO IMPLEMENTATION CODE WITHOUT A FAILING TEST FIRST
```

### 红-绿-重构循环

```
RED（红）→ GREEN（绿）→ REFACTOR（重构）→ RED...
```

### RED — 写失败的测试

**好：**
```typescript
test('重试失败操作3次', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };
  const result = await retryOperation(operation);
  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```

**坏：**
```typescript
test('测试1', async () => {
  // 模糊的名称，测试mock而非真实行为
});
```

### GREEN — 最小实现

**好：**
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```

**坏：**
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI — 不要过度工程
}
```

### 测试质量标准

| 标准 | 好 | 坏 |
|------|----|----|
| **最小** | 一件事，名称清晰 | 名称含"and"，测试多件事 |
| **清晰** | 名称描述行为 | 名称模糊如"test1" |
| **展示意图** | 演示期望API | 隐藏代码该做什么 |

---

## Phase 5：Systematic Debugging（系统调试）

### 铁律

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

### 四阶段流程

```
Phase 1: 根因调查 → Phase 2: 模式分析 → Phase 3: 假设验证 → Phase 4: 实施修复
```

### Phase 1：根因调查（必须先完成）

1. **仔细阅读错误信息** — 不要跳过
2. **一致地复现** — 能可靠触发吗？步骤是什么？
3. **检查最近变更** — 什么改变了可能导致这个问题？
4. **多组件追踪** — 在每个组件边界加诊断instrumentation
5. **追踪数据流** — 坏值从哪里来的？

### Phase 2：模式分析

1. **找工作的例子** — 同一代码库中有哪些类似工作的代码？
2. **对比参考实现** — 完整阅读参考实现
3. **识别差异** — 工作的和坏的区别是什么？
4. **理解依赖** — 需要什么其他组件？什么配置？

### Phase 3：假设和测试

1. **形成单一假设** — "我认为X是根因因为Y"
2. **最小化测试** — 最小可能的改动
3. **验证后再继续** — 成功了？→ Phase 4；没成功？→ 新假设
4. **不知道就说** — "我不理解X"，不要假装知道

### Phase 4：实施修复

1. **创建失败的测试用例** — 自动化测试优先
2. **实施单一修复** — 解决根因，一次一个改动
3. **验证修复** — 测试通过了？其他测试还通过吗？
4. **3+修复失败** — 停止，质疑架构

### 红旗（停止并返回Phase 1）

- "快速修复，以后再调查"
- "试试改X看看行不行"
- "加多个改动，跑测试"
- "跳过测试，我手动验证"
- "可能是X，让我fix那个"
- "我不完全理解但这可能行"

---

## 与其他技能的关系

| 技能 | 在工作流中的位置 |
|------|----------------|
| `agent-pro` | 提供四层配置，子代理模板 |
| `delegate-task` | 子代理分发，TODO状态机 |
| `context-engineering` | System Reminders保持上下文 |
| `quality-monitor` | Haiku安全审查，质量门禁 |
| `verification-nudge` | 独立验证代理 |
| `coding-master` | TDD红绿重构，编程规范 |

---

## 快速参考

| 场景 | 行动 |
|------|------|
| 用户说"帮我实现X" | → 启动 brainstorming |
| 设计批准后 | → 调用 writing-plans |
| 有实施计划 | → 使用 subagent-driven development |
| 实现功能 | → 使用 TDD 红绿重构 |
| 遇到bug | → 使用 systematic debugging |
| 3+任务完成 | → 触发 verification-nudge |

---

_融合 Superpowers 工作流 × Claude Code 架构 × OpenClaw sub-agents_

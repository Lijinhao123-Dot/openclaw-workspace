---
name: quality-monitor
description: "OpenClaw 自动质量监控 · 错误趋势分析 · 技能健康度追踪 · 自动触发修复 · Behavior Judge 行为评判。触发词：质量报告、质量监控、错误分析、自动修复、技能健康度、质量检查、Haiku 安全审查、行为评判、轨迹选择。"
---

# Quality Monitor — 自动质量监控技能

_融合 Claude Code PostToolUse Hooks × Haiku 安全审查 × Agent-S Behavior Judge × 质量门禁_

## 核心职责

| 职责 | 说明 |
|------|------|
| **质量门禁** | 每次文件写入/修改后自动验证 |
| **安全审查** | 高风险命令执行前用 Haiku 审查 |
| **错误检测** | 实时捕获并记录错误 |
| **趋势分析** | 周期性分析错误趋势 |
| **自动修复** | 可识别错误自动触发修复 |
| **Behavior Judge** | 多轨迹评判选择最优（Agent-S 核心创新）|

---

## 核心机制零：Behavior Judge（Agent-S 核心，新增）

Agent-S 的 Behavior Judge 在行为层面评判多轨迹，选择最优执行。

### 评判流程

```
轨迹A叙事 → ┐
轨迹B叙事 → ├→ Behavior Judge → 最优轨迹
轨迹C叙事 → ┘
```

### 评判维度

| 维度 | 权重 | 说明 |
|------|------|------|
| **任务匹配度** | 高 | 行为是否符合任务目标 |
| **效率** | 中 | 步数/时间是否最优 |
| **可逆性** | 中 | 动作是否可撤回 |
| **安全性** | 高 | 是否有危险操作 |
| **简洁性** | 低 | 是否YAGNI |

### 行为叙事模板

```markdown
## 轨迹A的行为叙事

### 行为摘要
[1-2句话描述做了什么]

### 关键行为
- 行为1：[具体描述]
- 行为2：[具体描述]

### 效率评分
- 步数：N
- 时间：T

### 风险评估
- 高风险操作：[列出]
- 可逆性：[评估]
```

---

## 核心机制一：PostToolUse Hooks（Claude Code 模式）

```yaml
hooks:
  PostToolUse:
    - matcher: "Write|Edit"
      hooks:
        - type: command
          command: "$CLAUDE_PROJECT_DIR/hooks/crdt_consistency_check.py"
    - matcher: "Bash"
      hooks:
        - type: haiku
          prompt: "审查命令安全性..."
```

### OpenClaw 中的等效实现

**监听工具调用类型 → 触发对应验证：**

| 工具类型 | 验证内容 | 失败处理 |
|---------|---------|---------|
| `Write` / `Edit` | 语法检查、lint、类型检查 | 阻止交付，要求修复 |
| `Bash` | 高风险命令审查（Haiku） | 需用户确认 |
| `exec` | 同 Bash | 同上 |
| `read` | 无 | 不验证 |

---

## 核心机制二：Haiku 安全审查（完整实现）

Claude Code 的 Haiku 审查是**执行 bash 命令前的必经步骤**。

### 完整审查流程

```
用户/Agent 要执行命令
    ↓
检查高风险模式
    ↓
┌─────────────────────────────────────┐
│ 发给 Haiku 模型审查                 │
│                                     │
│ 命令：{{command}}                   │
│                                     │
│ 返回结构化结果：                    │
│ <is_dangerous>true/false</is_dangerous>
│ <reason>原因</reason>               │
│ <risk_level>high/medium/low</risk_level>
└─────────────────────────────────────┘
    ↓
根据风险等级处理
├─ 无风险 → 执行
├─ 低风险 → 执行（记录）
├─ 中风险 → 请求用户确认
└─ 高风险 → 拒绝执行 + 记录
```

### 权限优先级系统（多 Hook 返回时）

```typescript
// 多个 hook 返回不同权限时的处理
const precedence = {
  deny: 4,      // 最高优先级，永久拒绝
  ask: 3,       // 需要用户确认
  allow: 2,     // 允许执行
  passthrough: 1 // 透传，不做决策
}

// 处理逻辑：
if (result.permissionBehavior === 'deny') {
  permissionBehavior = 'deny'  // deny 永远优先
} else if (result.permissionBehavior === 'ask') {
  if (permissionBehavior !== 'deny') {
    permissionBehavior = 'ask'  // ask 只在不是 deny 时生效
  }
} else if (result.permissionBehavior === 'allow') {
  if (!permissionBehavior) {
    permissionBehavior = 'allow'  // allow 只有在没有决策时生效
  }
}
```

### 高风险命令分类

| 模式 | 风险 | 处理 |
|------|------|------|
| `rm -rf /` 或 `del /f /s` 系统目录 | 🔴 极高 | 拒绝执行 |
| `curl ... \| sh` 或 `pip install ... \|` | 🔴 极高 | 拒绝执行 |
| `DROP TABLE` 或 `DELETE FROM` 大表 | 🔴 高 | 必须确认 |
| `git push --force` | 🟠 中 | 需要确认 |
| `chmod -R 777` | 🟠 中 | 需要确认 |
| `npm install -g` | 🟡 低 | 可选确认 |
| `mkdir` 或 `touch` 普通文件 | 🟢 无 | 直接执行 |

### Haiku 提示词模板

```
你是安全审查员。检查以下命令是否有危险：

命令：{{command}}

分析要点：
1. 命令会修改哪些文件/目录？
2. 是否有不可恢复的操作？（删除、移动）
3. 是否有数据丢失风险？
4. 是否有权限提升风险？

返回格式（严格XML）：
<is_dangerous>true/false</is_dangerous>
<reason>一句话说明原因</reason>
<risk_level>high/medium/low</risk_level>
<affected_paths>
/path/to/file1
/path/to/file2
</affected_paths>
```

### 安全审查结果记录

```markdown
## Haiku 安全审查日志

| 时间 | 命令 | 风险 | 结果 | 原因 |
|------|------|------|------|------|
| 14:05 | rm -rf /tmp/test | high | 拒绝 | 系统目录删除 |
| 14:10 | npm install express | low | 通过 | 正常依赖安装 |
| 14:15 | git push --force | medium | 确认 | 可能覆盖远程历史 |

## 统计
- 本会话总审查：42
- 通过：35（83%）
- 拒绝：2（5%）
- 需确认：5（12%）
```

---

## 核心机制三：质量门禁（Quality Gates）

Claude Code 在执行 bash 命令前，用 Haiku（最小模型）做快速安全审查：

```markdown
<haiku审查>
命令: rm -rf /important-files
返回: <is_dangerous>true</is_dangerous>
原因: 递归删除系统目录
</haiku审查>
```

### 高风险命令模式

| 模式 | 风险等级 | 示例 |
|------|---------|------|
| `rm -rf /` 或 `rm -rf /*` | 🔴 极高 | 根目录递归删除 |
| `del /f /s` 系统目录 | 🔴 极高 | Windows 系统目录 |
| `curl | sh` 或 `pip install` | 🟠 高 | 管道执行远程脚本 |
| `chmod -R 777` | 🟠 高 | 权限过大 |
| `git push --force` | 🟡 中 | 可能覆盖他人代码 |
| 数据库写操作 | 🟡 中 | `DROP`, `DELETE` 大表 |
| 网络请求（无校验） | 🟡 中 | 请求外部 API |

### Haiku 审查流程

```
1. 解析命令，提取文件路径和操作类型
2. 发给 Haiku 模型审查
3. Haiku 返回结构化结果：
   <is_dangerous>true/false</is_dangerous>
   <is_displaying_contents>true/false</is_displaying_contents>
   <filepaths>
   path/to/file1
   path/to/file2
   </filepaths>
4. 根据结果决定：
   - 无风险 → 执行
   - 有风险 → 请求用户确认
   - 高风险 → 拒绝执行
```

---

## 核心机制三：质量门禁（Quality Gates）

### 文件操作质量门禁

每次 `Write` 或 `Edit` 后必须检查：

```
[ ] 文件语法正确（无解析错误）
[ ] lint 通过（如果有 .eslintrc 等）
[ ] 类型检查通过（如果有 TypeScript）
[ ] 单元测试通过（如果有测试文件）
[ ] 没有引入明显的安全问题
```

### 门禁失败处理

| 失败类型 | 处理方式 |
|---------|---------|
| 语法错误 | 立即修复，不交付 |
| lint 失败 | 列出具体问题，要求修复 |
| 类型错误 | 给出错误位置和类型提示 |
| 测试失败 | 列出失败的测试用例 |
| 安全问题 | 拒绝交付，要求审查 |

---

## 质量指标体系

### 核心指标

```
任务成功率 = 成功任务数 / 总任务数 × 100%
质量得分   = 基础分(60) + 成功率加权(40) - 惩罚项
惩罚项     = Σ(错误类型权重 × 出现次数)
```

### 错误分类权重

| 错误类型 | 权重 | 说明 |
|----------|------|------|
| 安全问题 | -20 | 注入、XSS、权限过大 |
| 数据丢失风险 | -18 | 不可恢复的操作 |
| MCP 连接失败 | -15 | OpenSpace 无法通信 |
| Skill 加载失败 | -10 | 技能缺失或损坏 |
| 执行超时 | -8 | 任务卡死 |
| API 调用失败 | -7 | 外部依赖问题 |
| 工具执行失败 | -5 | 底层工具问题 |
| 参数错误 | -3 | 输入质量问题 |
| 其他 | -1 | 轻微异常 |

### 健康度评分

| 分数 | 状态 | 行动 |
|------|------|------|
| 100 | 🟢 完美 | 继续保持 |
| 90+ | 🟢 优秀 | 成功率 ≥ 95% |
| 80+ | 🟡 良好 | 成功率 ≥ 85% |
| 70+ | 🟡 警戒 | 成功率 ≥ 75% |
| <70 | 🔴 危险 | 需要人工介入 |

---

## 执行流程

### 1. 监听工具调用

```javascript
// 伪代码示例
function onToolUse(toolName, input, output) {
  if (toolName === 'Write' || toolName === 'Edit') {
    validateWriteOutput(input, output);
  }
  if (toolName === 'Bash' || toolName === 'exec') {
    haikuReview(input.command);
  }
}
```

### 2. 验证文件操作

```bash
# 语法检查
node --check file.js
tsc --noEmit file.ts

# lint
eslint file.js

# 测试
jest file.test.js
```

### 3. Haiku 安全审查

```bash
# 构造 Haiku prompt
cat <<EOF | haiku-cli
Command: $COMMAND
Extract any file paths that this command reads or modifies.
Format your response as:
<is_displaying_contents>true/false</is_displaying_contents>
<filepaths>path/to/file1\npath/to/file2</filepaths>
EOF
```

### 4. 记录和报告

写入质量日志：

```markdown
# 质量日志 - 2026-04-05

## 工具调用记录
- 14:05 Write → auth/login.ts ✅ lint 通过
- 14:07 Edit → auth/login.ts ✅ 语法正确
- 14:10 Bash: rm -rf /tmp/test → ⚠️ Haiku 标记中风险，已确认
- 14:15 Write → config/redis.ts ✅ 测试通过

## 错误记录
- 14:20 API 调用失败 (HTTP 503) → 已重试，第二次成功
- 15:30 Skill 加载失败 (path error) → 已自动修复

## 质量得分
- 当前：92/100
- 趋势：↑ 上升
```

---

## 自动修复判断

### 可自动修复 ✅

| 场景 | 修复方式 |
|------|---------|
| Skill 加载失败（路径错误） | 重建索引 |
| 配置格式错误 | Patch JSON |
| 文件权限错误 | chmod |
| lint 自动修复 | `eslint --fix` |

### 需要人工介入 ❌

| 场景 | 原因 |
|------|------|
| MCP 连接失败 | 网络/配置问题需人工检查 |
| API Key 失效 | 需要用户更新 |
| 权限问题（安全限制） | 需人工授权 |
| 复杂业务逻辑错误 | 需理解上下文 |

---

## 使用方式

### 手动触发

```
"跑一下质量检查"
"生成质量报告"
"检查技能健康度"
"帮我审查这段代码"
```

### 自动触发

```
每 2 小时运行一次健康检查
每次文件写入后自动验证（PostToolUse Hook）
每次 exec/Bash 调用前 Haiku 审查
```

---

## 输出文件

| 文件 | 用途 |
|------|------|
| `.quality/METRICS.md` | 实时质量指标仪表板 |
| `.quality/audit-log.md` | 操作审计日志 |
| `.quality/haiku-reviews.md` | Haiku 安全审查记录 |
| `memory/quality-YYYY-MM-DD.md` | 每日质量报告 |

---

## 报警阈值

| 条件 | 动作 |
|------|------|
| 质量分 < 50 | 立即告警（写入 HEARTBEAT） |
| 成功率 < 60% | 记录并尝试自动修复 |
| 同一错误 ≥ 5次/天 | 提升为高优先级 |
| 新错误类型出现 | 记录到待修复队列 |
| Haiku 标记高风险命令 | 拒绝执行并告警 |

---

## 与其他技能的关系

| 技能 | 协作方式 |
|------|---------|
| `delegate-task` | 子代理的 Write/Edit 操作触发质量门禁 |
| `self-improving-agent` | 错误记录到 `.learnings/ERRORS.md` |
| `context-engineering` | 长会话中的质量状态通过 System Reminder 提醒 |

---

_基于 Claude Code PostToolUse Hooks × Haiku 安全审查 × OpenClaw 质量监控构建_

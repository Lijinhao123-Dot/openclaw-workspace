# Coding Master — 工程级编程技能体系

_融合 addyosmani/agent-skills × context-engineering-kit × Claude Code 精华_

## 触发时机
用户说：写代码、debug、代码审查、提交git、测试、安全加固、性能优化、自动化部署、文档

## 19大核心技能

---

### 1. 测试架构（test-architecture）
**核心原则：DAMP over DRY**
- Descriptive And Meaningful Phrases（描述性命名 > 干）
- 测试按规模分类：单元/集成/e2e
- 每个测试独立、可重复、不依赖顺序
- 测试夹具（fixture）复用但不抽象过度

**触发词**：写测试、加测试、单元测试、集成测试

---

### 2. Git 与 GitHub 工作流
**核心原则：commit-as-save-point**
- 每次物理操作（写/删/改）即commit，不等"完成"
- commit message：动词开头 + 简短描述
- Branch：feature/名字 或 fix/问题
- PR前 rebase 保持历史清晰

**触发词**：提交、commit、git、PR、branch、merge

---

### 3. 调试与错误恢复（debugging-and-error-recovery）
**五步法则**：
1. **Reproduce** — 精确重现错误
2. **Localize** — 定位源头（打印/断点/日志）
3. **Reduce** — 最小化复现用例
4. **Fix** — 修复，验证通过
5. **Guard** — 加防护，防止回归

**触发词**：debug、报错、崩溃、修复bug、错误

---

### 4. 代码简化（code-simplification）
**Chesterton's Fence（拆栅栏定律）**
- 看不懂一段代码？先理解它存在的原因，勿轻易删
- **Rule of 500**：超过500行的函数必须拆分
- 减少嵌套（else early return）
- 变量命名有意义

**触发词**：简化、重构、代码太乱

---

### 5. 安全与加固（security-and-hardening）
**OWASP Top 10 预防**：
- 注入、认证失效、敏感数据泄露、XSS
- 三层边界系统：输入校验 → 业务逻辑 → 数据存储
- Secrets 不硬编码，用环境变量
- 依赖包定期 audit

**触发词**：安全、漏洞、XSS、注入、认证、加密

---

### 6. 性能优化（performance-optimization）
**Measure First！（先测量再优化）**：
- 不优化未经测量的代码
- Core Web Vitals：LCP/FID/CLS
- 性能剖析工具：浏览器DevTools、node --prof
- 警惕：过早优化、万能药

**触发词**：卡、慢、性能、优化、加载

---

### 7. CI/CD 与自动化（ci-cd-and-automation）
**Shift Left（质量左移）**：
- 质量门禁在合并前，而非上线后
- Faster is Safer：快速反馈循环
- Feature Flag：灰度发布
- 失败反馈环：CI失败自动通知

**触发词**：部署、CI、CD、pipeline、自动化

---

### 8. 代码审查（review-best-practices）
**Quality Gates（质量门禁）**：
- 合并前必须：lint通过 + 测试通过 + 安全扫描
- 审查重点：逻辑错误 > 风格 > 格式
- 使用 severity 标签：Nit/Optional/FYI/Blocking
- 审查速度规范：24h内响应

**触发词**：审查、review、PR审查、merge

---

### 9. 弃用与迁移（deprecation-and-migration）
**Code-as-Liability（代码即负债）**：
- 废弃是义务，非选项
- 区分 Compulsory（必须）/ Advisory（建议）
- 迁移模式：并行运行 → 切换 → 下线
- 清除僵尸代码

**触发词**：迁移、废弃、legacy、升级

---

### 10. 文档与 ADRs（documentation-and-adrs）
**记录 Why，不仅仅是 What**：
- ADR（Architecture Decision Records）：记录重大技术决策
- API 文档：每个endpoint + 示例 + 错误码
- Inline注释：解释为什么，不解释是什么

**触发词**：文档、docs、说明文档

---

### 11. Prompt 工程（context-engineering）
**Few-shot Learning**：
- 提供输入→输出示例，让模型学会模式
- Chain-of-thought：让模型展示推理过程
- 示例：`例如：输入...输出...`

**高阶技巧**：
- 指令层级：系统级 → 任务级 → 验证级
- Progressive Disclosure：先给核心，不够再加细节
- Error Recovery：错误消息 → 分析 → 重试策略

**触发词**：提示词、prompt、上下文工程

---

### 12. 多步推理（chain-of-thought）
**复杂问题的拆解**：
```
问题 → 分解步骤 → 逐步验证 → 综合结论
```
- 数学/逻辑问题：展示推导过程
- 调试：列出可能原因 → 逐一排查 → 定位

**触发词**：推理、分析问题、逻辑

---

### 13. Prompt 模板系统（template-system）
**自由度分级**：
- 高自由度：开放任务，参数化
- 中自由度：伪代码+参数
- 低自由度：固定流程

**模板格式**：
```markdown
## 任务
[描述]

## 输入
[参数]

## 输出格式
[期望格式]

## 约束
[限制条件]
```

---

### 14. 架构决策记录（ADRs）
**模板**：
```markdown
# ADR-序号: 标题

## 状态：提议/接受/废弃

## 背景
[遇到什么问题]

## 决策
[我们决定做什么]

## 结果
[这个决策的后果]
```

---

### 15. 浏览器测试（browser-testing）
**Chrome DevTools 协议**：
- DOM 检查、Console日志、网络追踪
- 性能剖析（Performance面板）
- Console API：在代码里打结构化日志

---

### 16. 发布与上线（shipping-and-launch）
**Pre-launch Checklist**：
- [ ] Feature Flag 准备好了？
- [ ] Rollback 方案就绪？
- [ ] 监控/告警设置好了？
- [ ] 文档更新了？
- [ ] 利益相关者通知了？

---

### 17. 语音/文案风格（persuasion-principles）
**七大说服原则**（N=28,000测试）：
1. **Authority** — 引用权威来源
2. **Commitment** — 承诺一致
3. **Scarcity** — 限时/限量
4. **Social Proof** — 大家都在用
5. **Unity** — 共同身份认同
6. **Reciprocity** — 互惠
7. **Liking** — 喜好

**应用场景**：写commit message、技术文档、技术博客

---

### 18. 错误恢复模式（error-recovery-patterns）
**Safe Fallback 原则**：
- 网络请求：重试 + 超时 + 降级方案
- 用户输入：校验失败 → 明确提示，不崩溃
- 关键操作：原子性，失败即回滚

---

### 19. Token 效率（token-efficiency）
**上下文窗口珍贵**：
- 简洁表达，避免重复
- 无关细节删除
- 压缩格式（JSON > 自然语言描述）

---

### 21. TDD 红绿重构（test-driven-development）
**Superpowers 铁律**：NO IMPLEMENTATION CODE WITHOUT A FAILING TEST FIRST

**红-绿-重构循环：**
```
RED（红）→ GREEN（绿）→ REFACTOR（重构）→ RED...
```

**RED — 写失败的测试：**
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

**GREEN — 最小实现（不要YAGNI）：**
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

**测试质量标准：**
| 标准 | 好 | 坏 |
|------|----|----|
| 最小 | 一件事 | 名称含"and" |
| 清晰 | 名称描述行为 | 模糊如"test1" |
| 展示意图 | 演示期望API | 隐藏代码该做什么 |

**触发词**：tdd、红绿、重构、测试驱动、test first

---

### 22. 系统调试四阶段（systematic-debugging）
**Superpowers 铁律**：NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST

**四阶段流程：**
```
Phase 1: 根因调查 → Phase 2: 模式分析 → Phase 3: 假设验证 → Phase 4: 实施修复
```

**Phase 1 根因调查（必须先完成）：**
1. 仔细阅读错误信息
2. 一致地复现问题
3. 检查最近变更
4. 多组件系统：先加诊断instrumentation
5. 追踪数据流到源头

**Phase 2 模式分析：**
1. 找类似工作的代码
2. 对比参考实现
3. 识别差异

**Phase 3 假设验证：**
1. 形成单一假设
2. 最小化测试改动
3. 验证后再继续

**Phase 4 实施修复：**
1. 创建失败的测试用例
2. 实施单一修复（解决根因）
3. 验证（测试通过 + 无回归）
4. **3+修复失败 → 停止，质疑架构**

**触发词**：调试、debug、根因、修复bug、系统调试

---

### 20. Haiku 安全审查（haiku-security-check）
**Claude Code 核心机制**：执行 bash 命令前，用最小模型做结构化安全审查。

**审查流程**：
```
主模型要执行命令 → 发给 Haiku → 返回结构化结果 → 决定是否执行
```

**Haiku 返回格式**：
```xml
<is_displaying_contents>true/false</is_displaying_contents>
<filepaths>
path/to/file1
path/to/file2
</filepaths>
```

**高风险命令判断**：
| 模式 | 风险 |
|------|------|
| `rm -rf /` 或 `del /f /s` 系统目录 | 🔴 极高，拒绝执行 |
| `curl ... | sh` 或 `pip install ... |` | 🟠 高，需用户确认 |
| `chmod -R 777` | 🟠 高，权限过大 |
| `git push --force` | 🟡 中，可能覆盖代码 |
| `DROP TABLE` 或 `DELETE FROM` 大表 | 🟡 中，数据丢失风险 |

**触发词**：安全审查、Haiku、命令检查、高风险命令

**注意**：这个机制是 `quality-monitor` 技能的一部分，这里是编程场景的具体应用。

---

## 工作流程

```
用户请求
  ↓
意图识别（19技能中匹配）
  ↓
选择对应技能 + 调用模板
  ↓
执行 → 质量门禁检查
  ↓
输出 + 解释（如果需要）
```

## 质量门禁（任何代码变更前）

- [ ] 代码可以运行
- [ ] 有测试或测试已更新
- [ ] 没有明显的 bug 或 edge case
- [ ] 命名有意义
- [ ] 安全敏感操作有防护
- [ ] 文档已更新（如需要）

---

_基于 addyosmani/agent-skills + context-engineering-kit + Claude Code 源码分析构建_

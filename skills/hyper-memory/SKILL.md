---
name: hyper-memory
description: >
  超级记忆引擎——融合9种记忆技能精华。4层记忆架构（情景/语义/程序/金库）+ 向量语义搜索 + 衰减遗忘模型 + FSRS间隔重复 + 触发词自动分类 + 反思内省 + 睡眠整合 + 知识图谱 + 多智能体共享 + Git审计。
  当用户说"记住这个"、"查一下"、"忘了"、"反思"、"做梦整合"时使用。
  适用：超长对话不丢失上下文、怕忘记重要情节/设定、跨session记忆、多智能体协作。
---

# hyper-memory：超级记忆引擎

> 融合 cognitive-memory × cortex-engine × memory-qdrant × memory-manager × memory-curator × memory-dream × fluid-memory × elite-longterm-memory × cortex-engine 精华

---

## 核心理念

**记忆不是为了存储，是为了理解。**

- 有衰减、有遗忘、有整理——像人脑一样工作
- 分层存储：热的在上（快取），冷的在下（归档）
- 每次记忆操作都触发一次迷你"理解"
- 触发词驱动：说"记住"就存储，说"忘了"就衰减

---

## 四层记忆架构

```
┌─────────────────────────────────────────┐
│         CONTEXT WINDOW (185K tokens)     │
│  ┌─────────────────────────────────────┐ │
│  │  MEMORY.md（核心记忆，永远在context）│ │  ← 3K tokens
│  └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘

MEMORY STORES（按需检索）
├── episodic/     情景记忆——日记流水（按时间戳）
├── semantic/     语义记忆——知识图谱（实体+关系）
├── procedural/   程序记忆——工作流程（how-to）
└── vault/        金库——永不遗忘（PIN级别）
```

---

## 触发词系统

### 🔵 记住（自动分类存储）

触发：`"记住"`、`"别忘"`、`"重要"`、`"note that"`、`"save this"`、`"这是我的人"`、`"以后都要"`

**路由逻辑**：
```
if "偏好" in 内容 → semantic/preferences/
if "决策" in 内容 → semantic/decisions/
if "人物" in 内容 → semantic/characters/
if "事件" in 内容 → episodic/
if "工作流" in 内容 → procedural/
if "绝对不能忘" in 内容 → vault/
else → semantic/misc/
```

### 🟢 搜索（语义检索）

触发：`"查一下"`、`"记得吗"`、`"以前说过"`、`"有没有"`
→ 同时搜索 semantic/ + episodic/ + MEMORY.md

### 🟡 反思（内省循环）

触发：`"反思"`、`"reflect"`、`"想想"`
→ 运行迷你反思循环，更新理解和判断

### 🔴 遗忘（软删除）

触发：`"忘了"`、`"不用记"`、`"忘掉"`
→ 设置 decay=0，隐藏但不删除

### 🌙 做梦整合（睡眠合并）

触发：`"做梦"`、`"整合记忆"`、`"整理记忆"`
→ 运行 Phase 1-5 记忆合并流程

---

## 衰减模型

```
衰减系数(t) = 基础分 × e^(-0.03 × 天数) × log2(访问次数+1) × 类型权重
```

| 分值 | 状态 | 行为 |
|-----|------|------|
| 1.0–0.5 | 🟢 活跃 | 完全可搜索 |
| 0.5–0.2 | 🟡 衰减中 | 降权检索 |
| 0.2–0.05 | ⚠️ 休眠 | 显式搜索才出现 |
| < 0.05 | 🔴 已归档 | 隐藏，不可搜索 |

**类型权重**：core=1.5、episodic=0.8、semantic=1.2、procedural=1.0、vault=∞

---

## FSRS 间隔重复（可选模块）

基于 Free Spaced Repetition Scheduler 算法，对"重要记忆"自动安排复习：

```
第1次：1天后复习
第2次：3天后复习
第3次：7天后复习
第4次：14天后复习
第5次：30天后复习
→ 稳定记忆永久移入 vault/
```

---

## 记忆操作命令

### 记住
```
hyper-memory store "将军喜欢用中文交流" --type preference
hyper-memory store "Q13F6B2是我的QQ号" --type identity --pin
hyper-memory store "项目用SQLite不用PostgreSQL" --type decision
```

### 搜索
```
hyper-memory search "将军的交流偏好"
hyper-memory recall "QQ号"
```

### 状态
```
hyper-memory status          # 记忆统计
hyper-memory decay           # 运行衰减计算
hyper-memory fsrs-review     # FSRS复习检查
```

### 做梦整合
```
hyper-memory dream           # 整合最近7天
hyper-memory dream --days 14  # 整合最近14天
```

### 反思
```
hyper-memory reflect         # 迷你反思循环
```

### 管理
```
hyper-memory list            # 列出所有记忆
hyper-memory forget "xxx"   # 软删除
hyper-memory audit          # 查看操作日志
```

---

## 文件结构

```
workspace/
├── MEMORY.md                    # 核心记忆（3K tokens常驻）
├── memory/
│   ├── episodic/                # 情景记忆
│   │   ├── YYYY-MM-DD.md       # 每日日记
│   │   └── ...
│   ├── semantic/                # 语义记忆（知识图谱）
│   │   ├── preferences/         # 用户偏好
│   │   ├── decisions/           # 重要决策
│   │   ├── characters/          # 人物档案
│   │   ├── projects/            # 项目知识
│   │   └── misc/                # 杂项
│   ├── procedures/              # 程序记忆（how-to）
│   ├── vault/                   # 金库（永不遗忘）
│   └── meta/
│       ├── decay-scores.json    # 衰减分
│       ├── fsrs-schedule.json   # FSRS复习表
│       ├── audit.log            # 操作审计
│       └── dream-log.md         # 做梦记录
└── .git/                        # 审计ground truth
```

---

## 存储示例

**hyper-memory store "将军是个小说家，擅长写悬疑" --type character**

→ 写入 `memory/semantic/characters/将军.md`：
```markdown
# 将军

## 基本信息
- 身份：小说家
- 擅长：悬疑题材
- 创建时间：2026-04-03

## 记忆历史
- 2026-04-03：首次记录（将军自称）

## 相关记忆
- linked_to: ["创作", "悬疑"]
```

---

## 向量语义搜索

集成 memory-qdrant 的本地向量搜索（Transformers.js，25MB本地模型，无需API Key）：

- **冷启动**：首次运行自动下载 embeddings 模型
- **检索模式**：语义相似度 > 0.3 即匹配
- **存储**：`memory/vectors/`（JSON格式，本地持久化）
- **去重**：新记忆入库前检查相似记忆，避免重复

---

## 反思流程（精简版）

当用户说"反思"时，执行：

1. **读取**：最近 7 天 episodic/ + 重要 semantic/
2. **问自己**：
   - 这段时间将军最关心什么？
   - 有什么判断可能被新的信息推翻了？
   - 有没有反复出现的模式？
3. **输出**：一段内省独白（100-200字）
4. **存档**：独白存入 `memory/meta/reflection-log.md`
5. **更新**：如有新认知，更新对应 semantic/ 文件

---

## 做梦整合流程

当用户说"做梦整合"时，执行：

### Phase 1 — 扫描
1. 列出 `memory/episodic/` 下最近 N 天的文件
2. 统计总行数，预算 token

### Phase 2 — 合并
3. 读取每日 episodic，提取：
   - 🆕 新事实 → 加入对应 semantic/
   - 🔄 矛盾信息 → 标记并纠正
   - 🔁 反复出现 → 判断是否升入 vault/

### Phase 3 — 整理 MEMORY.md
4. surgical edit（精确编辑，非覆盖）
5. 添加：新增知识
6. 纠正：过时信息
7. 去重：合并重复内容
8. 修剪：删除明显过时信息

### Phase 4 — 报告
```
🌙 做梦整合完成
- 扫描了 7 天的记忆（12,000字）
- MEMORY.md：+3 新增 / ~2 纠正 / -1 修剪
- 建议：将军最近对视频剪辑感兴趣，可以深挖
```

---

## 多智能体支持

**模型：共享读、写入审批**

- 所有智能体 → 读取所有 store
- 主智能体 → 直接写入
- 子智能体 → 写入 `memory/meta/pending-memories.md`
- 主智能体定期 review pending，确认后 commit

---

## 审计机制

**两层审计**：
1. **Git** — 每次写入 = 一个原子 commit
2. **audit.log** — 一行摘要，可查询

格式：`timestamp | actor | action | target | result`

---

## 与 MEMORY.md 的关系

- **MEMORY.md**：必须永远在 context 里，是"热认知"的极限
- **hyper-memory stores**：是 MEMORY.md 的扩展，在 context 不足时按需检索
- **金律**：所有重要的 hyper-memory store 内容，最终都应该有机会进入 MEMORY.md
- **反向**：MEMORY.md 内容如有更新 → 同步进 hyper-memory 对应 store

---

## 参考文件

- `references/trigger-routing.md` — 触发词路由逻辑
- `references/decay-model.md` — 衰减模型详解
- `references/fsrs-algorithm.md` — FSRS间隔重复算法
- `references/dream-process.md` — 做梦整合详细流程
- `references/reflection-format.md` — 反思独白格式

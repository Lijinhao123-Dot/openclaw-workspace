# Skill Intent Router — 技能按需加载引擎

## 触发时机
每次用户消息进来，先经过这里做意图识别，再决定调用哪个技能。

## 路由表

| 意图关键词 | 路由到 | 说明 |
|-----------|--------|------|
| 写小说、创作、小说、章节 | novel-master | 长篇创作引擎 |
| 反思、改进、修复、错了、预防、主动 | agent-pro | 主动预判 |
| 记住、别忘、重要、存下来 | hyper-memory | 记忆存储 |
| 搜索、查一下、记得吗 | hyper-memory | 语义检索 |
| 做梦、整合记忆、整理记忆 | hyper-memory.dream | 睡眠整合 |
| 天气、冷、热、下雨 | weather | 天气查询 |
| github、git、pr、issue | github | GitHub操作 |
| 自动化、工作流、省时 | workflow-master | 自动化 |
| 设计、UI、排版、图片 | superdesign / openclaw-visual | 设计 |
| 视频、生成视频、剪视频 | cli-anything-jianying | 视频工具 |
| 音乐、听歌、播歌 | cli-anything-kugou | 酷狗音乐 |
| 搜索网页、搜一下 | tavily / web | 搜索 |
| 提醒、定时、闹钟 | qqbot-remind | 提醒 |
| 语音、说话、朗读 | voice-stt-tts | 语音合成 |
| 总结、摘要、归纳 | summarize | 内容总结 |
| 代码、编程、debug | agent-pro | 编程辅助 |
| 陌生人、你是谁、你叫什么 | soulcraft | 人格塑造 |
| 文件管理、磁盘、C盘、D盘 | desktop-control-win | 桌面控制 |
| 邮件、收件箱 | himalaya | 邮件 |

## 路由决策流程

```
用户输入
  ↓
NLP关键词匹配（100+关键词覆盖90%场景）
  ↓
意图分类 → 技能映射
  ↓
技能加载（动态import或subagent spawn）
  ↓
执行 → 结果注入context
```

## 意图分类优先级

1. **精确匹配** — 关键词完全对应（如"写小说"→ novel-master）
2. **模糊匹配** — 多关键词组合（如"帮我写个"→ novel-master + agent-pro）
3. **fallback** — 无匹配 → agent-pro 默认处理

## 动态加载

技能不在启动时全部加载，而是在路由决策后按需引入：
- 技能代码 → 按需 eval 或 spawn subagent
- 大型技能 → 后台预加载（用户操作间隙）
- 状态技能 → 常驻（如 hyper-memory）

## 使用方式

在主session里，路由是透明的。用户说"帮我写小说第三章"，自动路由到 novel-master。用户说"查一下天气"，自动路由到 weather。

无需显式调用，融入主session流程。

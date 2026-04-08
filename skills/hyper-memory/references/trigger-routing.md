# 触发词路由逻辑

## 触发词 → 记忆存储位置

### 🔵 Remember 触发词
```
"记住"、"别忘"、"重要"、"note that"、"save this"、
"这是我的人"、"以后都要"、"以后记得"、"千万别忘"、
"keep in mind"、"for future reference"
```

### 🟢 Search 触发词
```
"查一下"、"记得吗"、"以前说过"、"有没有"、"想起来了吗"、
"你还记得"、"之前说过"、"我的"、"将军的"
```

### 🟡 Reflect 触发词
```
"反思"、"reflect"、"想想看"、"内省"、"自己评价一下"
```

### 🔴 Forget 触发词
```
"忘了"、"不用记"、"忘掉"、"别记这个"、"忽略"
```

### 🌙 Dream 触发词
```
"做梦"、"整合记忆"、"整理记忆"、"consolidate"、
"memory consolidation"、"sleep"
```

---

## 内容类型路由

| 关键词 | 存储位置 |
|-------|---------|
| 偏好、喜欢、爱用、不喜欢 | `semantic/preferences/` |
| 决策、决定、选了、用的是 | `semantic/decisions/` |
| 人物、角色、将军的朋友 | `semantic/characters/` |
| 项目、工作流、任务、进度 | `semantic/projects/` |
| 技能、本事、会什么、工具 | `semantic/skills/` |
| 生日、纪念日、重要日期 | `semantic/dates/` |
| 事实、概念、知识、科普 | `semantic/facts/` |
| 事件、发生了什么、当天 | `episodic/YYYY-MM-DD.md` |
| 怎么做、流程、步骤、教程 | `procedural/` |
| 绝对不能忘、密码、密钥、身份 | `vault/` |
| 其他 | `semantic/misc/` |

---

## 路由决策伪代码

```python
def route_memory(content: str, implicit_type: str = None) -> str:
    content_lower = content.lower()
    
    # 1. PIN检查（绝对不能忘）
    if any(kw in content_lower for kw in ["密码", "密钥", "token", "secret", "账号", "QQ号"]):
        return "vault/"
    
    # 2. 显式类型指定
    if implicit_type:
        return f"semantic/{implicit_type}/"
    
    # 3. 关键词匹配
    if any(kw in content_lower for kw in ["喜欢", "偏好", "爱用", " prefer"]):
        return "semantic/preferences/"
    if any(kw in content_lower for kw in ["决定", "决策", "选了", " chose"]):
        return "semantic/decisions/"
    if any(kw in content_lower for kw in ["人物", "角色", " character"]):
        return "semantic/characters/"
    if any(kw in content_lower for kw in ["项目", " project", "任务", "task"]):
        return "semantic/projects/"
    if any(kw in content_lower for kw in ["怎么做", "流程", "步骤", " how to"]):
        return "procedural/"
    
    # 4. 事件性内容 → episodic
    if any(kw in content_lower for kw in ["今天", "昨天", "刚才", "发生"]):
        return "episodic/"
    
    # 5. 默认 → semantic misc
    return "semantic/misc/"
```

---

## 衰减权重

| 存储位置 | 衰减权重 | 说明 |
|---------|---------|------|
| vault/ | ∞ | 永不衰减 |
| semantic/decisions/ | 1.5 | 重要决策不易变 |
| semantic/preferences/ | 1.3 | 偏好相对稳定 |
| semantic/characters/ | 1.2 | 人物印象稳定 |
| semantic/projects/ | 1.0 | 项目进展变化 |
| semantic/misc/ | 0.9 | 杂项衰减较快 |
| episodic/ | 0.8 | 事件记忆衰减快 |
| procedural/ | 1.0 | 流程相对稳定 |

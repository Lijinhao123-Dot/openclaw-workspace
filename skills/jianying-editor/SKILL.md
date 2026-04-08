---
name: jianying-editor
description: >
  剪映 (JianYing) AI自动化剪辑 + 百炼 AI 生成。
  功能：(1) 版本自适应导出，(2) FFmpeg备用导出，(3) 智能弹窗处理，(4) AI图片生成，(5) AI图生视频。
  支持：剪映5.9+ / 6.x / 7.x，百炼通义万相。
  触发词：剪视频、剪辑视频、自动剪辑、字幕、配乐、导出视频、AI生图、AI视频。
---

# JianYing Editor Skill — 优化增强版

> 剪映自动化 + 百炼 AI 生成

---

## 核心功能

| 功能 | 说明 |
|------|------|
| **剪映自动化** | 版本自适应导出、FFmpeg备用、智能弹窗处理 |
| **AI 图片生成** | 百炼通义万相 · Qwen-Image-2.0-Pro |
| **AI 图生视频** | 百炼 Wan2.6-I2V-flash |
| **字幕配音** | TTS 语音生成、SRT 字幕对齐 |
| **素材导入** | 视频/音频/图片自动排列 |

---

## AI 生成示例

```python
from jianying_editor import init_ai

# 初始化 AI 生成器
ai = init_ai("sk-55308e99908c48e390782844734adcaf")

# 生成图片
result = ai.generate_image(
    prompt="一只可爱的橘猫在阳光下打盹",
    size="1024*1024",
    save_path="output/cat.png"
)

# 图生视频
video_result = ai.generate_video(
    image_url="output/cat.png",
    prompt="猫咪伸懒腰 walking in sunshine",
    duration=5
)
```

---

## 百炼模型

| 类型 | 模型 | 说明 |
|------|------|------|
| 图片 | qwen-vl-plus | 高质量图片生成 |
| 图片 | qwen-vl-max | 极速图片生成 |
| 图生视频 | wan2.6-i2v-flash | 5秒快速生成 |

---

## 导出策略

| 策略 | 适用版本 | 成功率 |
|------|---------|--------|
| UI自动化 | 5.9及以下 | ~95% |
| 智能弹窗处理 | 6.x / 7.x | ~85% |
| FFmpeg备用 | 所有版本 | ~99% |

---

## 安装依赖

```bash
pip install -r requirements.txt
```

百炼 API Key: `sk-55308e99908c48e390782844734adcaf`

---

_优化版：剪映自动化 + 百炼 AI 生成_

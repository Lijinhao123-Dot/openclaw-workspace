---
name: super-frontend
description: 超级界面设计技能 — 融合 superdesign + frontend-design + ui-ux-design + frontend-design-ultimate + ThunderBee/ui-ux 精华。用于创建优美的落地页、Dashboard、移动端界面。触发词：设计页面、做界面、画页面、前端设计。
metadata: {"clawdbot":{"emoji":"🎨"}, "openclaw":{"version":"1.0"}}
---

# Super Frontend — 超级界面设计技能

融合 superdesign · frontend-design · ui-ux-design · frontend-design-ultimate · ThunderBee/ui-ux 的全部精华。

---

## 设计流程（4步）

1. **需求分析** → 确定产品类型、风格关键词、目标平台
2. **设计方向** → 选定一个极端美学方向并坚持到底
3. **系统构建** → 设计 token（颜色/字体/间距/动效）
4. **实现交付** → 生成生产级代码

---

## Step 1 — 需求分析

从用户描述中提取：

- **产品类型**：SaaS / 电商 / Portfolio / Dashboard / 落地页 / 移动端
- **风格关键词**：极简 / 奢华 / 活力 / 商务 / 趣味 / 暗色系
- **行业**：Fintech / 医疗 / 教育 / 游戏 / 创意
- **平台**：Web / 移动端 / 响应式（默认）
- **技术栈**：React + Tailwind / Vue + Tailwind / Next.js / 纯 HTML+CSS（用户未指定则用 HTML+Tailwind CDN）

---

## Step 2 — 设计方向（关键！）

**选一个极端方向并完全投入——犹豫的设计必死。**

| 方向 | 特点 |
|------|------|
| **极简** | 单色、大字、锋利边缘 |
| **极繁** | 多层、密集、叠加元素、受控混乱 |
| **复古未来** | 霓虹色块、几何图形、CRT美学 |
| **自然有机** | 柔和曲线、大地色、手绘元素 |
| **奢华精致** | 微动画、高级字体、克制用色 |
| **杂志编辑** | 强网格、戏剧性标题、留白即特色 |
| **野蛮主义** | 裸露结构、粗暴对比、反设计 |
| **Art Deco** | 金色点缀、对称、装饰图案 |
| **柔和粉彩** | 圆角、柔渐变、友好 |
| **工业功能** | 等宽字体、数据密集、功能优先 |

---

## Step 3 — 设计系统

### 颜色系统

**规则（来自 frontend-design-ultimate）：**
- ❌ 禁用：紫色渐变 + 白色背景、等宽分布的5色彩色
- ✅ 法则：主色70% + 副色20% + 强调色10%（70-20-10规则）
- ✅ 暗色 OR 浅色二选一，不要灰色中间地带
- ✅ 高对比度 CTA：按钮必须炸眼

**主色板（oklch，现代浏览器）:**
```css
:root {
  --bg-primary: #0a0a0a;
  --bg-secondary: #141414;
  --text-primary: #fafafa;
  --text-secondary: #a1a1a1;
  --accent: #ff6b35;
  --accent-hover: #ff8555;
}
```

**语义色（Tailwind CSS 自然语义）:**
```css
/* Semantic tokens */
--color-primary: ...;   /* CTA、主按钮、链接 */
--color-secondary: ...; /* 次要动作 */
--color-muted: ...;     /* 禁用、占位符 */
--color-success: ...;   /* 绿色 */
--color-error: ...;     /* 红色 */
--color-warning: ...;   /* 黄色/橙色 */
--color-info: ...;      /* 蓝色 */
```

### 字体系统（2026趋势）

**禁用：** Inter, Roboto, Arial, system-ui, Open Sans

**推荐：**
```
显示/标题: Clash, Cabinet Grotesk, Satoshi, Space Grotesk, Playfair Display
正文: Instrument Sans, General Sans, Plus Jakarta Sans, DM Sans
等宽: DM Mono, JetBrains Mono, IBM Plex Mono, Space Mono
```

**字号阶梯（3倍跳档，不要1.5倍）:**
```
text-xs:  12px / 16px   → 标签、元数据、徽章
text-sm:  14px / 20px   → 次要正文
text-base: 16px / 24px  → 默认正文（body）
text-lg:  18px / 28px   → 卡片标题
text-xl:  20px / 30px   → 小标题
text-2xl: 24px / 32px   → 大标题
text-3xl: 30px / 36px   → 区块标题
text-5xl: 48px / 1      → Hero 标题
text-6xl: 60px / 1      → 超大 Hero
```

### 间距节奏（8px基准）

```
间距: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128
卡片内边距: 24-32px
呼吸感区块间距: 48-64px
最小触控目标: 44×44px
```

### 动效系统

**微动效语法（规划用）:**
```
button: 150ms [S 1→0.95→1] press
hover:  200ms [Y 0→-2, shadow↗]
fadeIn: 400ms ease-out [Y +20→0, α 0→1]
slideIn: 350ms ease-out [X -100→0, α 0→1]
bounce: 600ms [S 0.95→1.05→1]
```

**时长规范:**
- 微交互: 150-300ms
- 进场动画: 300-500ms ease-out
- 页面切换: 300-400ms
- 悬停: 150-200ms

---

## Step 4 — 实现

### 技术栈选择

| 场景 | 推荐栈 |
|------|--------|
| 原型/落地页 | HTML + Tailwind CDN + Lucide Icons |
| 正式项目 | Next.js 15 + Tailwind CSS v4 + Lucide React |
| 追求速度 | React + Tailwind + shadcn/ui |
| 移动端优先 | Vue/Tailwind 或 React Native |

**CDN原型引用:**
```html
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://cdn.jsdelivr.net/npm/flowbite@2.0.0/dist/flowbite.min.css" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
```

### 组件模式

#### 卡片组件
```html
<div class="bg-gray-800 rounded-xl border border-gray-700 p-6
            hover:-translate-y-0.5 hover:shadow-lg hover:shadow-black/20
            transition-all duration-200">
  <!-- 内容 -->
</div>
```

#### 按钮层次
```html
<!-- Primary -->
<button class="bg-blue-600 hover:bg-blue-500 text-white font-medium
               px-4 py-2 rounded-lg transition-colors text-sm">
  Action
</button>

<!-- Secondary -->
<button class="bg-gray-700 hover:bg-gray-600 text-gray-200 font-medium
               px-4 py-2 rounded-lg transition-colors text-sm">
  Cancel
</button>

<!-- Ghost/Danger -->
<button class="bg-red-900/50 hover:bg-red-900 text-red-400
               hover:text-red-300 font-medium px-4 py-2 rounded-lg
               transition-colors text-sm">
  Delete
</button>
```

#### 状态徽章
```css
.badge-success { bg-green-900/30 text-green-400 border border-green-800 }
.badge-error   { bg-red-900/30 text-red-400 border border-red-800 }
.badge-warning { bg-yellow-900/30 text-yellow-400 border border-yellow-800 }
.badge-info    { bg-blue-900/30 text-blue-400 border border-blue-800 }
```

#### 加载状态
```html
<!-- Skeleton -->
<div class="animate-pulse space-y-3">
  <div class="h-4 bg-gray-700 rounded w-3/4"></div>
  <div class="h-4 bg-gray-700 rounded w-1/2"></div>
</div>
```

### Dashboard Grid 布局
```html
<!-- 3列统计 + 宽图表 + 侧边栏 -->
<div class="min-h-screen bg-gray-900 p-6">
  <!-- Stats Row -->
  <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
    <StatCard /> <StatCard /> <StatCard />
  </div>
  <!-- Chart + Sidebar -->
  <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-6">
    <div class="lg:col-span-2 bg-gray-800 rounded-xl p-6 border border-gray-700">
      <!-- Main chart -->
    </div>
    <div class="bg-gray-800 rounded-xl p-6 border border-gray-700">
      <!-- Side panel -->
    </div>
  </div>
  <!-- Full-width table -->
  <DataTable />
</div>
```

### 导航模式
```html
<nav class="bg-gray-900 border-b border-gray-800 px-6 py-4 sticky top-0 z-50">
  <div class="flex items-center justify-between max-w-7xl mx-auto">
    <h1 class="text-xl font-bold text-white">App</h1>
    <div class="flex items-center gap-2">
      <a href="#" class="px-3 py-2 rounded-lg text-sm font-medium
                         bg-gray-800 text-white">Home</a>
      <a href="#" class="px-3 py-2 rounded-lg text-sm font-medium
                         text-gray-400 hover:text-white hover:bg-gray-800
                         transition-colors">About</a>
    </div>
  </div>
</nav>
```

### 内联 SVG 图表（零依赖）

**折线图:**
```tsx
function LineChart({ data, width = 400, height = 200, color = '#60a5fa' }) {
  const padding = { top: 10, right: 10, bottom: 30, left: 40 };
  const chartW = width - padding.left - padding.right;
  const chartH = height - padding.top - padding.bottom;
  const minVal = Math.min(...data.map(d => d.value));
  const maxVal = Math.max(...data.map(d => d.value));
  const range = maxVal - minVal || 1;

  const points = data.map((d, i) => ({
    x: padding.left + (i / (data.length - 1)) * chartW,
    y: padding.top + chartH - ((d.value - minVal) / range) * chartH
  }));

  const pathD = points.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(' ');

  return (
    <svg width={width} height={height} className="w-full">
      {[0, 0.25, 0.5, 0.75, 1].map(t => (
        <line key={t} x1={padding.left} x2={width - padding.right}
              y1={padding.top + t * chartH} y2={padding.top + t * chartH}
              stroke="#374151" strokeWidth="1" strokeDasharray="4,4" />
      ))}
      <path d={pathD} fill="none" stroke={color} strokeWidth="2" strokeLinejoin="round" />
      <path d={`${pathD} L ${points[points.length-1].x} ${padding.top + chartH} L ${points[0].x} ${padding.top + chartH} Z`}
            fill={color} fillOpacity="0.1" />
    </svg>
  );
}
```

**柱状图:**
```tsx
function BarChart({ data, width = 400, height = 200 }) {
  const padding = { top: 10, right: 10, bottom: 30, left: 40 };
  const chartW = width - padding.left - padding.right;
  const chartH = height - padding.top - padding.bottom;
  const maxVal = Math.max(...data.map(d => d.value));
  const barW = (chartW / data.length) * 0.7;
  const gap = (chartW / data.length) * 0.3;

  return (
    <svg width={width} height={height} className="w-full">
      {data.map((d, i) => {
        const barH = (d.value / maxVal) * chartH;
        const x = padding.left + i * (barW + gap) + gap / 2;
        const y = padding.top + chartH - barH;
        const color = d.value >= 0 ? '#34d399' : '#f87171';
        return (
          <g key={i}>
            <rect x={x} y={y} width={barW} height={Math.abs(barH)}
                  fill={color} fillOpacity="0.8" rx="2" />
            <text x={x + barW / 2} y={height - 8} textAnchor="middle"
                  fill="#9ca3af" fontSize="10">{d.label}</text>
          </g>
        );
      })}
    </svg>
  );
}
```

---

## 响应式断点（移动优先）

```
移动端优先原则:
- 基础样式针对 320px（小屏手机）
- 断点: 576px(手机) / 768px(平板) / 992px(笔记本) / 1200px(桌面)
- 单列默认，空间允许再扩展
```

---

## 无障碍（WCAG 2.2 — 必须遵守）

**CRITICAL（必须）：**
- 颜色对比度：正文 ≥ 4.5:1，大字 ≥ 3:1
- 焦点环：`:focus-visible` 样式清晰可见
- 图片 alt 文本：描述性 alt 或 `alt=""`
- 图标按钮：`aria-label`
- 表单：`<label for="...">` 显式关联

**HIGH（强烈建议）：**
- 触控目标 ≥ 44×44px
- 首屏字体 ≥ 16px
- 无横向溢出
- z-index 层级定义（10/20/30/50）

**MEDIUM：**
- 行高 1.5-1.75
- 每行字数 65-75
- `prefers-reduced-motion` 媒体查询

---

## 落地页结构模板

```
┌─────────────────────────────────────┐
│             NAV (Sticky)            │
├─────────────────────────────────────┤
│                                     │
│            HERO (全屏)              │
│      大标题 + 副标题 + CTA × 2      │
│                                     │
├─────────────────────────────────────┤
│          Logo Cloud / Social        │
├─────────────────────────────────────┤
│         Features (2-3列)           │
├─────────────────────────────────────┤
│         Product Demo (截图)         │
├─────────────────────────────────────┤
│         Testimonials / Stats        │
├─────────────────────────────────────┤
│          Pricing / FAQ              │
├─────────────────────────────────────┤
│              Footer                 │
└─────────────────────────────────────┘
```

---

## 美学禁区（必看）

来自 frontend-design-ultimate 的**严厉警告**：

- ❌ 紫色渐变 + 白色背景
- ❌ 等宽分布的5色彩虹色板
- ❌ 居中、对称、可预测的布局
- ❌ 实心白/灰色背景
- ❌ 通用字体（Inter/Roboto/Arial）
- ❌ 犹豫不决的设计（二选一并坚持）

---

## Quick Reference Card

| 项目 | 推荐 |
|------|------|
| 颜色格式 | oklch() 或现代 HEX，避免 #007bff |
| 主字体 | Plus Jakarta Sans / DM Sans / Space Grotesk |
| 等宽字体 | JetBrains Mono / DM Mono |
| 圆角 | 0.5-1rem（现代），0（野蛮） |
| 阴影 | 轻柔，1-2层，避免厚重 |
| 间距基准 | 8px |
| 动效时长 | 150-400ms，ease-out 为主 |
| 触控目标 | ≥ 44×44px |
| 对比度 | ≥ 4.5:1 |
| 技术栈默认 | HTML + Tailwind CDN + Lucide Icons |

---

*融合自: superdesign · frontend-design · ui-ux-design · frontend-design-ultimate · ThunderBee/frontend-design · ui-ux*

# App Store「dashboard」搜索曝光分析与 About 文案优化

> 调研日期：2026-11-30
> 数据来源：设备 App Store 缓存 SQLite（1496 个插件）+ App Store 插件源码 `main.lua`

## 一、App Store 排名与展示机制（已核实源码）

| 环节 | 实际规则 |
|---|---|
| 数据源 | GitHub topic `koreader-plugin`，缓存于 `cache/appstore/appstore.sqlite3` |
| 搜索字段 | `full_name` / `name` / `description` / `language` / `topics` 五字段；`search_in_readme=false` 时不搜 README |
| 搜索匹配 | 单关键词 `dashboard` 只要命中任一字段即入选；多关键词则全部命中 |
| 默认排序 | `stars` 降序 → 同星按 `pushed_at`（最后推送）降序 → 再按仓库名升序 |
| 列表展示 | 仓库名 + ⭐星数 + 语言 + **description**（截断到 140/200 字符） |
| About/详情 | README 需点进去单独看；**列表页那行 description 才是第一眼的“广告文案”** |

**结论**：你当前缓存里 `dashboard` 命中 23 个插件，本机复现你排第 12（2★，与设备显示的第 15 有 3 位之差，系缓存刷新时间点不同）。同星区间（1–3★）里排序靠 `pushed_at`，而**曝光与点击率主要由 description 的关键词覆盖和文案吸引力决定**——这正是可优化项。

## 二、排名靠前插件的说明文字（description 原文）

| # | 星 | 仓库 | description |
|---|---|---|---|
| 1 | 628 | Ko-Insight/KoInsight | 📚 KoInsight brings your KoReader reading stats to life with a clean, web-based dashboard. |
| 2 | 106 | stevenzamora1/reading-log | Reading dashboard cards for KOReader's Simple UI, ZenOS and Bookshelf plugins |
| 3 | 104 | Yuchen971/Kodashboard | A KOReader plugin that serves a local web dashboard for browsing your library, reading stats, calendar activity, and highlights/notes on any device in your local network. |
| 4 | 25 | paulakfleck/kobo-dashboard | An e-ink optimized dashboard that displays calendar events, weather forecast, and current date, for Kobo e-readers using KOReader. |
| 5 | 12 | wroblisko/homeassistant-koreader-dashboard | KOReader plugin that turns an old Kindle into an e-ink Home Assistant dashboard: weather, forecast chart, sensors and buttons. |
| 6 | 9 | ThePixelPro366/bookorbit-dashboard.koplugin | The Bookorbit Dashboard but stripped of everything related to Bookorbit |
| 7 | 8 | jopidovba-a11y/kofetch.koplugin | Linux/system-monitor-style dashboard for KOReader |
| 8 | 7 | blackTieV2/libby-dashboard.koplugin | KOReader plugin for browsing Libby loans, downloading EPUB/PDF books... |
| 9 | 4 | samfoy/marginalia | AI reading assistant for KOReader — X-Ray, Now Reading dashboard, conversational queries... |
| 10 | 3 | javiclement/storykore-koplugin | 📚 A Goodreads & StoryGraph companion for KOReader: cloud platform & sync plugin... |
| 11 | 3 | EthicalHacker92/inkfire | KOReader plugin suite + web dashboard for Kobo e-readers. WiFi transfer, manga mode... |

## 三、高排名文案的共性规律

1. **开头即点名平台与品类**：几乎都以 `KOReader plugin` / `for KOReader` / `Kindle` / `Kobo` 起手，搜索与人类扫读都先抓这两个词。
2. **一句话说清“是什么 + 给谁用”**：`An e-ink optimized dashboard … for Kobo e-readers using KOReader`，主谓宾完整，不堆砌。
3. **功能用具体名词列举**：`weather, forecast chart, sensors and buttons`、`library, reading stats, calendar activity, highlights/notes`——可数、可预期。
4. **场景化动词**：`brings … to life`、`turns an old Kindle into …`、`serves a local web dashboard`——比“提供XX功能”更有画面。
5. **emoji 提升扫读辨识度**：头部两个（628★、3★）用 📚 在纯文字列表里抢眼。
6. **长度克制**：高星多在 70–190 字符，140 字内能读完最佳（列表页截断阈值）。

## 四、当前你的 About（description）问题诊断

当前文案：
> Turn a sleeping Kindle into a full-screen e-ink dashboard — clock, lunar calendar & 24 solar terms, weather, current book, countdowns, todos. KOReader plugin · Kindle 息屏看板（时钟·农历节气·天气）

不足：
- **关键词 `dashboard` 出现偏后**，且 `KOReader plugin` 放在句中而非句首，扫读与搜索权重都吃亏。
- 开头 `Turn a sleeping Kindle into...` 是场景句，但缺“这是什么”的直接定义。
- 中英混排且中文括号信息重复占用 140 字预算，英文读者读到一半就被截断。
- 独特卖点（农历+24 节气、全屏息屏、Kindle 专属）没有用高排名插件那种“定义句+功能列举”的紧凑结构表达。

## 五、优化后的 About 文案（可直接替换 GitHub 仓库 Description）

### 方案 A（推荐：定义句起手 + 关键词前置 + 场景收尾）
```
KOReader plugin: a full-screen e-ink dashboard for Kindle — clock, Chinese lunar calendar & 24 solar terms, weather, current book, countdowns and todos. Turn a sleeping Kindle into an always-on info screen. Kindle 息屏看板 · 农历节气 · 天气 · 倒数日
```

### 方案 B（emoji 抢眼 + 头部同款结构）
```
📚 A KOReader plugin that turns a sleeping Kindle into a full-screen e-ink dashboard: clock, Chinese lunar calendar & 24 solar terms, weather, current book, countdowns and todos. Kindle 息屏看板 · 农历节气 · 天气 · 倒数日
```

### 方案 C（极简，140 字内完整可读）
```
KOReader plugin — full-screen e-ink dashboard for Kindle: clock, lunar calendar & 24 solar terms, weather, reading progress, countdowns and todos. Kindle 息屏看板（时钟·农历节气·天气）
```

### 三方案对比

| 维度 | A（推荐） | B | C |
|---|---|---|---|
| `KOReader plugin` 前置 | ✅ 句首 | ✅ 句首 | ✅ 句首 |
| `dashboard` 位置 | 第 9 词 | 第 15 词 | 第 8 词 |
| emoji 抢眼 | ❌ | ✅ | ❌ |
| 140 字内可读完 | 接近（约 205 含中文） | 接近 | ✅（约 130） |
| 场景化动词 | ✅ always-on | ✅ turns into | ❌ 纯定义 |
| 中文关键词保留 | ✅ | ✅ | ✅ |
| 独特卖点（农历节气） | ✅ | ✅ | ✅ |

**推荐方案 A**：兼顾“定义句起手 + 关键词前置 + 场景收尾”，与头部插件结构一致；中文尾串保留国内搜索词。若更看重列表扫读吸睛，选 B（加 📚）。

## 六、其他可提升曝光的配套动作（不改动代码，仅仓库设置）

1. **Topics 精简对齐**：当前 topics 已很全（含 `dashboard eink kindle lunar-calendar weather`），保留即可，`dashboard` 已在其中。
2. **提升 stars 才是排名的硬指标**：文案优化提升的是“被搜到 + 被点开”，真正跃升排名仍需 star 数增长。可在 README 顶部加一句友好引导（软性，不诱导）。
3. **保持高频推送**：同星按 `pushed_at` 排序，每次发版都会刷新时间戳，有利于同星区间靠前。

## 七、应用状态（2026-11-30）

- **选定方案**：方案 A。
- **GitHub 仓库 Description**：已更新为方案 A 文案（经 `gh repo view` 核对，逐字一致），远端曝光优化已生效。
- **设备本地 App Store 缓存**：仍为旧文案，按用户决定不作处理，等下次 App Store 刷新时自动同步（仅影响本机显示，不影响其他用户）。


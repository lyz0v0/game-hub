<p align="center">
  <img src="docs/poster.png" alt="Game Hub 游戏志 — 开源海报" width="100%">
</p>

<h1 align="center">Game Hub 游戏志</h1>

<p align="center">
  <b>九款原创单机小游戏，一个开箱即玩的离线游戏大厅。</b><br>
  纯原生 HTML / CSS / Canvas 手写 · 零第三方依赖 · 单文件游戏 · 100% 离线 · MIT 开源
</p>

<p align="center">
  <a href="#-快速开始">快速开始</a> ·
  <a href="#-九款游戏">九款游戏</a> ·
  <a href="#-桌面版windows">桌面版</a> ·
  <a href="#-项目结构">项目结构</a> ·
  <a href="#-新增一款自己的游戏">新增游戏</a> ·
  <a href="#-从源码构建桌面版">构建</a>
</p>

---

## 这是什么

**Game Hub 游戏志** 是一个报纸 / 杂志排版风格的离线小游戏大厅，收录了 9 款从零手写的小游戏：
贪吃蛇、2048、俄罗斯方块、记忆翻牌、合成大西瓜、打飞机、祖玛、恐龙跳、王国防线。

- **真的零依赖**：没有框架、没有打包器、没有 CDN、没有联网请求；每一款游戏都是一个可直接双击打开的单文件 `index.html`。
- **手写的手感**：队列与蛇形走位、2048 滑动弹跳、方块的踢墙旋转与锁定延迟、自研零依赖物理引擎的合成大西瓜、样条轨道的祖玛、可换装双 Boss 弹幕的打飞机、会昼夜循环的像素恐龙，以及一座完整塔防「王国防线」（御三家 + 六位英雄 + 技能系统 + 无尽波次）。
- **杂志式大厅**：头版、本期目录、快讯滚动条、封面评语、单局时长与标签，全部由 `assets/games.js` 注册表驱动。
- **真的离线**：无账号、无广告、无统计、无埋点；最高分与存档只写入浏览器 / 本机 `localStorage`。
- **可安装**：另附 Windows 10 / 11 桌面版（Tauri v2 + NSIS），安装包约 4.1 MB。

<p align="center">
  <img src="docs/lobby.png" alt="Game Hub 游戏志 大厅截图" width="92%">
</p>

> English: **Game Hub** is a magazine-style offline mini-game hub with 9 hand-written HTML5 Canvas games and an optional Windows desktop wrapper built with Tauri v2. Zero dependencies, single-file games, fully offline, MIT licensed.

## ✨ 九款游戏

| # | 游戏 | 类型 | 一句话亮点 | 源码 |
|:-:|------|------|------------|------|
| 01 | 🐍 贪吃蛇 | 街机 | 平滑走位的招牌贪吃蛇，金苹果限时 6 秒加料，撞墙撞己出局 | [`games/snake`](game-hub/games/snake/index.html) · 18 KB |
| 02 | 🔢 2048 | 益智 | 滑动合并相同数字，方块真实滑动弹跳，走错一步还能撤销 | [`games/2048`](game-hub/games/2048/index.html) · 24 KB |
| 03 | 🧱 俄罗斯方块 | 街机 | 七种骨牌轮流落下，幽灵落点 + 暂存一手 + 硬降抢时间，踢墙旋转、锁定延迟 | [`games/tetris`](game-hub/games/tetris/index.html) · 28 KB |
| 04 | 🃏 记忆翻牌 | 益智 | 翻开两张找相同图案，三档难度 + 连击加倍 + 一次偷看续命 | [`games/memory`](game-hub/games/memory/index.html) · 28 KB |
| 05 | 🍉 合成大西瓜 | 休闲 | 自研零依赖物理引擎，同类相撞即升级，十一级果盘滚出大西瓜 | [`games/watermelon`](game-hub/games/watermelon/index.html) · 42 KB |
| 06 | ✈️ 打飞机 | 街机 | 四种武器换装，双 Boss 十五套弹幕，护航 / 激光封锁 / 王牌小队 / 补给空投穿插其间 | [`games/plane`](game-hub/games/plane/index.html) · 156 KB |
| 07 | 🔮 祖玛 | 消除 | 石蛙弹珠沿样条轨道滚动，三连消除 + 连锁 Combo，十五关手工轨道 + 无尽轮回 | [`games/zuma`](game-hub/games/zuma/index.html) · 44 KB |
| 08 | 🦖 恐龙跳 | 街机 | 断网小恐龙像素重生：可变高度跳跃、滑铲过翼龙、昼夜循环，每 100 分一声哔 | [`games/dino`](game-hub/games/dino/index.html) · 391 KB |
| 09 | 🏰 王国防线 | 塔防 | 御三家守关 + 六位英雄（骑士王 / 精灵王 / 工程师 / 狙击手 / 狂战士 / 血武士），蛇形战场，重甲骑士与深渊魔王层层加码，无尽波次 | [`games/td`](game-hub/games/td/index.html) · 1.0 MB |

全部 9 款游戏源码合计约 **1.7 MB**，没有一张外部图片依赖（像素图、图标、音效全部内联或程序绘制）。

## 🎮 快速开始

### 网页版（零安装）

1. 直接双击打开 `game-hub/index.html`（或把 `game-hub/` 目录扔进任意静态服务器）。
2. 点任意卡片即玩；游戏左上角有「返回大厅」。

也可以把仓库发布到 GitHub Pages / Gitee Pages，或直接 `npx serve game-hub` 起一个本地静态服务。

### 桌面版（Windows）

- 安装包见 [`release/`](release/) 目录，或到 Releases 页面下载 `Game Hub 游戏志_1.0.0_x64-setup.exe`（约 4.1 MB）。
- 适用系统：Windows 10 / 11（64 位）；按用户安装，不弹管理员权限；界面基于系统自带的 WebView2 运行时。
- 快捷键：`F11` 切换全屏；`Alt + ←` 从任意游戏返回大厅。
- 安装细节与卸载方式见 [`release/安装说明.txt`](release/安装说明.txt)。

> 安装包未做代码签名，首次运行若出现「已保护你的电脑」，点「更多信息 → 仍要运行」即可。

## 🧱 项目结构

```text
game-hub/
├─ game-hub/                  # 网页版本体（也是桌面版的内容源）
│  ├─ index.html              # 杂志式大厅（单文件，无外部资源）
│  ├─ assets/games.js         # 游戏注册表：新增游戏只改这一个文件
│  └─ games/<id>/index.html   # 每款游戏一个单文件，可独立打开
├─ desktop/                   # Windows 桌面版（Tauri v2）
│  ├─ prepare_dist.py         # 从注册表自动汇总「大厅 + 9 款游戏」到 dist/
│  ├─ package.json
│  └─ src-tauri/              # Rust 壳、权限、图标与 NSIS 打包配置
├─ design/icon/               # 应用图标：SVG 源 + 多尺寸 PNG + ICO
├─ docs/                      # 海报与大厅截图
├─ release/                   # 已构建的 Windows 安装包与安装说明
└─ LICENSE                    # MIT
```

## ➕ 新增一款自己的游戏

1. 在 `game-hub/games/<你的 id>/index.html` 放一个单文件游戏，页面里记得留一个返回大厅的入口：
   ```html
   <a href="../../index.html">← 返回大厅</a>
   ```
2. 在 `game-hub/assets/games.js` 的 `GAMES` 数组里加一条记录：
   ```js
   {
     name: "你的游戏",
     icon: "🎲",
     cat: "街机",                       // 分类：街机 / 益智 / 休闲 / 消除 / 塔防
     pic: "linear-gradient(135deg,#2a241c,#7a6242)", // 卡片头图
     desc: "一句话介绍玩法。",
     review: "封面评语（大厅头版会引用）。",
     read: "5 分钟",                    // 单局时长
     tags: ["休闲", "高分挑战"],
     accent: "#e0a84d",                 // 悬停主题色
     glow: "rgba(224,168,77,.22)",      // 悬停光晕
     fresh: true,                       // 是否显示 NEW
     path: "your-id"                    // 对应 games/your-id/index.html
   }
   ```
3. 刷新大厅即可看到新卡片；桌面版运行 `python desktop/prepare_dist.py` 也会自动收录。

## 📦 从源码构建桌面版

环境要求：Windows 10 / 11 x64、[Node.js](https://nodejs.org) 20+、[Rust](https://rustup.rs)（stable，MSVC 工具链）、Python 3、WebView2 Runtime（系统一般已自带）。

```bash
cd desktop
npm install
python prepare_dist.py      # 汇总大厅 + 正式收录的 9 款游戏到 desktop/dist
npx tauri build             # 产出 NSIS 安装包
```

构建产物位于 `desktop/src-tauri/target/release/bundle/nsis/`。开发调试可用 `npx tauri dev`；桌面版专属的 `F11` 全屏与 `Alt + ←` 返回脚本只在 `prepare_dist.py` 生成的 `dist/` 副本中注入，不影响网页版源码。

## 🛠 技术说明

- **渲染**：全部游戏用 Canvas 2D 手绘，无图片资源依赖；大厅为纯 HTML + CSS 的排版设计（宋体 / Georgia 衬线 + 米白纸底 + 朱红点缀）。
- **物理 / 手感**：合成大西瓜为自研零依赖物理引擎；王国防线包含蛇形寻路、兵种克制、六英雄招募与等级成长、血怒 / 旋风斩 / 嗜血狂怒 / 血海漩涡等技能与大量内置数值断言。
- **存档**：`localStorage`，按游戏各自命名空间保存最高分 / 进度，卸载桌面版时可选保留。
- **桌面壳**：Tauri v2（`withGlobalTauri`，无额外 Rust 依赖），NSIS 安装器，WebView2 采用 `embedBootstrapper` 兜底。
- **隐私**：没有网络请求、没有第三方脚本、没有字体 / 统计 / 广告。

## 📄 开源协议

[MIT](LICENSE) © 2026 lyz0v0

如果这个项目让你玩得开心，欢迎 **Star**、**Fork**、提 **Issue / PR**，或者直接把它分享给朋友。

- GitHub：<https://github.com/lyz0v0/game-hub>
- Gitee：<https://gitee.com/lyz0v0/game-hub>

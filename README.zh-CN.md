# `claude-code-vscode-backdrop`

[![已验证版本](https://img.shields.io/badge/Claude%20Code%20VS%20Code-2.1.358-d97757)](#版本适配与升级恢复)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)](#环境要求)
[![依赖](https://img.shields.io/badge/依赖-仅标准库-1baf7a)](#快速开始)
[![协议](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[English](README.md) | **简体中文**

为 **VS Code Claude Code 扩展面板（`newLook`）** 打造的自定义壁纸与零灰雾磨砂玻璃皮肤：分层玻璃材质、高可读代码块、窄/宽屏拉伸构图适配、深浅主题自动切换，以及一键还原。

---

## 效果预览

> 当前发布模板中预览图目录已留空。
> 建议新开一个**空白测试对话**拍摄干净截图放入 `assets/preview/`，再取消下方注释即可显示。

<!--
| 暗色窄侧栏 | 宽屏 / 编辑器标签页 | 浅色主题 |
| :---: | :---: | :---: |
| ![暗色窄屏](assets/preview/dark-narrow.png) | ![暗色宽屏](assets/preview/dark-wide.png) | ![浅色模式](assets/preview/light-mode.png) |
-->

---

## 核心特性

- **纯深黑零灰雾遮罩**：使用纯深黑分区渐变（`rgba(12, 13, 15, ...)`）替代偏灰的 `sideBar-background`，彻底消除整屏朦胧感，文字干脆利落。
- **分层磨砂玻璃秩序**：内联用户气泡轻透、置顶悬浮气泡（后代选择器，明度接近不吸顶发黑）加高模糊隔绝底字、长消息 `Show more` / `Show less` 磨砂胶囊、代码块清脆暗透、输入框稳重不透历史底字。
- **修复 `newLook.css` 多处实色边坑**：清除顶部 6px 黑线（`.topSpacer_S9APUw`）、输入框实色背板（`.inputContainer_S9APUw::before/after`）、宽屏底部渐隐复现（`.messageGradient_S9APUw`）、时间戳黑块、长气泡展开/折叠底部黑边与按钮左侧扩散黑影。
- **保留 `:focus-within` 聚焦环**：`.inputContainer_cKsPxg` 边框与阴影不加 `!important`，完整保留 Claude 橙色及不同权限模式的聚焦环。
- **三层语义配色（可选）**：文件/网页链接改为柔和浅天蓝无底纹，行内代码/路径改为低饱和陶土橙无底纹（自动排除 `pre > code` 与 `a > code`）。
- **宽/窄屏拉伸构图适配**：在 `@media (min-aspect-ratio: 3/4)` 自动调整垂直锚点，拉宽到编辑器标签页也能保住人物面部。
- **零依赖、幂等、可回滚**：纯 Python 标准库实现，按图片 MD5 前 8 位生成 `?v=<hash>` 破缓存，写入前自动备份至 `backups/`，支持 `--dry-run` 预检与 `--restore` 一键还原。

---

## 环境要求

- 已安装 VS Code 与 **Claude Code 扩展**（`anthropic.claude-code-*`）
- VS Code 用户 `settings.json` 中已启用：
  ```json
  "claudeCode.newLook": true
  ```
- **Python 3.10+**（支持 Windows / macOS / Linux）
- 一张壁纸图片（`.jpg` / `.png` / `.webp`）

---

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/soler7777771/claude-code-vscode-backdrop.git
cd claude-code-vscode-backdrop

# 2. （可选）预检，只检查扩展目录、newLook 设置和类名，不写文件
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg --dry-run

# 3. 应用默认预设（clear-dark）
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg
```

Windows PowerShell 示例：
```powershell
python -X utf8 claude_bg.py --image "C:\path\to\wallpaper.jpg"
```

4. 在 VS Code 里按 **`Ctrl+Shift+P`**（macOS 为 `Cmd+Shift+P`）→ 执行 **`Developer: Reload Window`** 即可生效。

---

## 预设与参数说明

运行 `python -X utf8 claude_bg.py --list-presets` 可随时查看所有预设。

| 预设 | 暗色遮罩中段 | 背景模糊 | 适用场景 |
| --- | :---: | :---: | --- |
| `clear-dark` *（默认）* | `74%–75%`（左叠 `24%`） | `0px` | 纯深黑零灰雾，锐利通透，适合暗调插画 |
| `soft-veil` | `80%–81%`（左叠 `24%`） | `0.6px` | 护眼柔光，适合偏亮或线条较密的壁纸 |
| `minimal-glass` | `67%–68%`（左叠 `20%`） | `0px` | 遮罩更轻，更突出壁纸画面氛围 |

| 参数 | 说明 |
| --- | --- |
| `--image <path>` | 壁纸图片路径（应用时必填；`--restore` / `--list-presets` 可省略） |
| `--preset <name>` | 指定 `presets/` 下的预设名（默认：`clear-dark`） |
| `--list-presets` | 列出所有可用预设 |
| `--mask-mid <0.0–1.0>` | 覆盖暗色遮罩中段不透明度（上下段同步按比例偏移） |
| `--bg-blur <px>` | 覆盖背景模糊像素（`0` = 零模糊锐利） |
| `--wide-pos-y <val>` | 覆盖宽屏模式下垂直构图锚点（默认：`42%`） |
| `--no-link-colors` | 关闭浅天蓝链接与陶土橙行内代码配色，保留原厂样式 |
| `--extension-dir <dir>` | 手动指定 `anthropic.claude-code-*` 扩展目录 |
| `--backup-dir <dir>` | 自定义备份目录（默认：`./backups`） |
| `--dry-run` | 仅预检目标与类名，不写文件 |
| `--restore` | 移除 `newLook.css` 中的自定义 CSS 标记块 |
| `--remove-image` | 配合 `--restore` 一并删除 `webview/custom-bg.jpg` |

---

## 壁纸尺寸建议

Claude Code 面板可从窄侧栏（约 `450×990`，`1:2.2`）左右拖拽到宽屏标签页（`1200+×990`，`>1.2:1`）：

- **推荐比例**：**`1:1`（`2048×2048`）** 或 **`4:5`（`1800×2250`）**
- **避免**：超长竖图（`1:2.7`）或横图（`16:9`），拉宽/缩窄时 `cover` 会裁切过多
- **构图安全区**：核心主体放在画面中央 `55%` 区域；左侧偏暗更有利于左对齐文字阅读

更多构图规范与中英 AI 生图提示词见 [docs/wallpaper-prompts.md](docs/wallpaper-prompts.md)。

---

## 进阶文档

- [docs/architecture.md](docs/architecture.md) — `newLook.css` 双类名机制与 10 个核心排坑记录
- [docs/manual-css.md](docs/manual-css.md) — 不跑脚本时的完整手动 CSS 块
- [docs/wallpaper-prompts.md](docs/wallpaper-prompts.md) — 适配左右拉伸的壁纸提示词库

---

## 版本适配与升级恢复

### 已验证版本
- **`anthropic.claude-code-2.1.358-win32-x64`**
- 构建哈希类名（`S9APUw`、`yLzcZQ`、`07S1Yg` 等）在扩展升级后可能变化；脚本会在缺失时给出 `[WARN]`。欢迎提交 Issue 或 PR 同步新版本选择器。

### 扩展自动更新后
VS Code 升级扩展会直接替换扩展目录，壁纸与补丁会丢失。重跑一次安装命令并 Reload Window 即可恢复：
```bash
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg
```

### 一键还原
```bash
python -X utf8 claude_bg.py --restore --remove-image
```
每次写入前都会自动备份原 `newLook.css` 至 `backups/`。

---

## 免责声明与许可

- **非官方社区视觉美化工具**，与 Anthropic 无关。
- 仅修改本地 `webview/newLook.css` 样式并复制本地图片，**不触碰认证、API 请求、配额或遥测逻辑**。
- 壁纸版权归原作者所有；公开分发前请确保拥有对应图片使用许可。
- **开源协议**：[MIT](LICENSE)

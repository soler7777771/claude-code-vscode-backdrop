# `claude-code-vscode-backdrop`

[![Tested Version](https://img.shields.io/badge/Claude%20Code%20VS%20Code-2.1.358-d97757)](#version-compatibility)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?logo=python&logoColor=white)](#requirements)
[![Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-1baf7a)](#quick-start)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**English** | [简体中文](README.zh-CN.md)

Custom wallpaper & zero-haze glassmorphism skin for the **VS Code Claude Code (`newLook`) sidebar** — featuring layered frosted bubbles, crisp readable code blocks, responsive wide/narrow framing, automatic dark/light adaptation, and one-command restore.

---

## Preview

> Preview screenshots are intentionally left empty in this release template.
> Capture clean screenshots from a blank test chat into `assets/preview/` and uncomment the table below.

<!--
| Dark Sidebar (Narrow) | Wide / Editor Tab | Light Theme |
| :---: | :---: | :---: |
| ![Dark narrow](assets/preview/dark-narrow.png) | ![Dark wide](assets/preview/dark-wide.png) | ![Light mode](assets/preview/light-mode.png) |
-->

---

## Features

- **Zero-Haze Pure Deep Scrim**: Uses pure deep-black directional gradients (`rgba(12, 13, 15, ...)`) instead of grayish `sideBar-background` overlays, keeping artwork crisp and text punchy.
- **Layered Glass Material Hierarchy**: Distinct translucent layers for inline user bubbles, pinned sticky bubbles (descendant selector, matched brightness so they don't turn black), long-message `Show more` / `Show less` pill buttons, code blocks, and the bottom composer.
- **Fixes `newLook.css` Edge Bugs**: Clears the top 6px black bar (`.topSpacer_S9APUw`), composer solid backplate (`.inputContainer_S9APUw::before/after`), wide-mode bottom fade (`.messageGradient_S9APUw`), solid timestamp boxes, and long-bubble expand/collapse dark bars.
- **Preserves `:focus-within` Rings**: Leaves `border-color` / `box-shadow` non-`!important` on `.inputContainer_cKsPxg` so Claude orange and permission-mode focus rings continue to work.
- **Semantic Link & Inline-Code Colors**: Optional muted sky-blue links and terracotta inline code (excluding `pre > code` and `a > code`).
- **Aspect-Ratio Responsive Framing**: Switches vertical focal alignment at `@media (min-aspect-ratio: 3/4)` so dragging the panel wider keeps faces/subjects framed.
- **Safe, Idempotent, Zero-Dependency**: Pure Python stdlib, MD5 `?v=<hash>` cache busting, automatic backups to `backups/`, `--dry-run` preview, and `--restore` rollback.

---

## Requirements

- VS Code with the **Claude Code** extension (`anthropic.claude-code-*`)
- VS Code setting enabled:
  ```json
  "claudeCode.newLook": true
  ```
- **Python 3.10+** (Windows, macOS, and Linux supported)
- A wallpaper image (`.jpg`, `.png`, or `.webp`)

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/soler7777771/claude-code-vscode-backdrop.git
cd claude-code-vscode-backdrop

# 2. (Optional) Preview checks without modifying any files
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg --dry-run

# 3. Apply the default preset (clear-dark)
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg
```

PowerShell (Windows):
```powershell
python -X utf8 claude_bg.py --image "C:\path\to\wallpaper.jpg"
```

4. In VS Code, press **`Ctrl+Shift+P`** (`Cmd+Shift+P` on macOS) → run **`Developer: Reload Window`**.

---

## Presets & CLI Options

List presets at any time with `python -X utf8 claude_bg.py --list-presets`.

| Preset | Dark Mask (Mid) | Blur | Best For |
| --- | :---: | :---: | --- |
| `clear-dark` *(default)* | `74%–75%` (+ `24%` left) | `0px` | Crisp zero-haze dark look for moody artwork |
| `soft-veil` | `80%–81%` (+ `24%` left) | `0.6px` | Brighter or high-detail wallpapers |
| `minimal-glass` | `67%–68%` (+ `20%` left) | `0px` | Showing more artwork while staying legible |

| Option | Description |
| --- | --- |
| `--image <path>` | Path to wallpaper image (required unless using `--restore` or `--list-presets`) |
| `--preset <name>` | Preset JSON from `presets/` (default: `clear-dark`) |
| `--list-presets` | Print available presets and exit |
| `--mask-mid <0.0–1.0>` | Override dark scrim middle opacity (shifts top/bottom proportionally) |
| `--bg-blur <px>` | Override background blur radius in px (`0` = crisp) |
| `--wide-pos-y <val>` | Override wide-panel vertical anchor (default: `42%`) |
| `--no-link-colors` | Keep original link and inline-code colors |
| `--extension-dir <dir>` | Manually specify `anthropic.claude-code-*` directory |
| `--backup-dir <dir>` | Custom backup directory (default: `./backups`) |
| `--dry-run` | Check targets and tokens without writing files |
| `--restore` | Remove injected CSS block from `newLook.css` |
| `--remove-image` | Combined with `--restore`, also delete `webview/custom-bg.jpg` |

---

## Wallpaper Guidelines

Because the Claude Code panel can be dragged from a narrow sidebar (`~450×990`, `1:2.2`) to a wide editor tab (`1200+×990`, `>1.2:1`):

- **Recommended ratio:** **`1:1` (`2048×2048`)** or **`4:5` (`1800×2250`)**
- **Avoid:** ultra-tall (`1:2.7`) or wide (`16:9`) images — `cover` will crop away too much on one extreme
- **Safe zone:** keep the subject inside the central `55%` box; darker left edge works best for left-aligned text

See [docs/wallpaper-prompts.md](docs/wallpaper-prompts.md) for framing guidance and ready-to-use AI prompts.

---

## Documentation

- [docs/architecture.md](docs/architecture.md) — `newLook.css` dual-class internals & 10 troubleshooting notes
- [docs/manual-css.md](docs/manual-css.md) — standalone CSS block if you prefer manual editing
- [docs/wallpaper-prompts.md](docs/wallpaper-prompts.md) — aspect-ratio-safe wallpaper prompt library

---

## Version Compatibility, Updates & Restore

### Version Compatibility
- Verified on: **`anthropic.claude-code-2.1.358-win32-x64`**
- Build-hashed class names (`S9APUw`, `yLzcZQ`, `07S1Yg`, etc.) may change on future updates; the script warns if any token in `REQUIRED_TOKENS` is missing. Feel free to open an issue or PR with updated selectors!

### After Extension Auto-Update
VS Code replaces the extension directory on update, which clears both `custom-bg.jpg` and the CSS block. Simply re-run:
```bash
python -X utf8 claude_bg.py --image /path/to/wallpaper.jpg
```
and reload the VS Code window.

### One-Command Restore
```bash
python -X utf8 claude_bg.py --restore --remove-image
```
Backups of `newLook.css` are automatically saved under `backups/` before every write.

---

## Disclaimer & Credits

- **Unofficial community styling tool.** Not affiliated with, endorsed by, or sponsored by Anthropic.
- Only modifies local `webview/newLook.css` styling and copies a local wallpaper image; does **not** touch authentication, API requests, quotas, or telemetry.
- Original artwork belongs to its respective creators — do not bundle third-party images without permission.
- **License:** [MIT](LICENSE)

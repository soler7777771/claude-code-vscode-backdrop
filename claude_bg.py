#!/usr/bin/env python3
"""Custom wallpaper & zero-haze glassmorphism backdrop for VS Code Claude Code (newLook.css).

Zero third-party dependencies (Python 3.10+ stdlib only).

Usage:
    python -X utf8 claude_bg.py --image <path/to/wallpaper.jpg>
    python -X utf8 claude_bg.py --image <path/to/wallpaper.jpg> --preset soft-veil
    python -X utf8 claude_bg.py --image <path/to/wallpaper.jpg> --mask-mid 0.72 --bg-blur 0.5
    python -X utf8 claude_bg.py --image <path/to/wallpaper.jpg> --no-link-colors --dry-run
    python -X utf8 claude_bg.py --list-presets
    python -X utf8 claude_bg.py --restore [--remove-image]

Tested with: anthropic.claude-code-2.1.358-win32-x64 (requires "claudeCode.newLook": true).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

START = "/* ===== Claude Code custom background (start) ===== */"
END = "/* ===== Claude Code custom background (end) ===== */"

SCRIPT_DIR = Path(__file__).resolve().parent
PRESETS_DIR = SCRIPT_DIR / "presets"

# Class tokens from Claude Code 2.1.358 newLook.css (warn if missing on other versions).
REQUIRED_TOKENS = [
    "root_aqhumA",
    "messagesContainer_07S1Yg",
    "header_aqhumA",
    "turnHeader_yLzcZQ",
    "userMessageContainer_yLzcZQ",
    "inputContainer_cKsPxg",
    "inputFooter_gGYT1w",
    "topSpacer_S9APUw",
    "inputContainer_S9APUw",
    "chatContainer_S9APUw",
    "messageGradient_S9APUw",
    "codeBlockWrapper_5tKhew",
    "root_5tKhew",
    "message_yLzcZQ",
    "timelineMessage_yLzcZQ",
    "stamp_yLzcZQ",
    "buttonContainer_yLzcZQ",
    "collapseButton_yLzcZQ",
    "expandButton_yLzcZQ",
    "truncationGradient_xGDvVg",
]


def load_preset(name: str) -> dict:
    path = PRESETS_DIR / f"{name}.json"
    if not path.exists():
        available = sorted(p.stem for p in PRESETS_DIR.glob("*.json")) if PRESETS_DIR.exists() else []
        sys.exit(f"[ERROR] Preset '{name}' not found at {path}. Available: {', '.join(available) or 'none'}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        sys.exit(f"[ERROR] Failed to parse preset {path}: {exc}")


def list_presets() -> None:
    if not PRESETS_DIR.exists():
        print("No presets directory found.")
        return
    files = sorted(PRESETS_DIR.glob("*.json"))
    if not files:
        print("No presets found.")
        return
    print("Available presets:")
    for f in files:
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            desc = data.get("description", "")
        except Exception:  # noqa: BLE001
            desc = "(invalid JSON)"
        print(f"  - {f.stem:<15} {desc}")


def clamp01(val: float) -> float:
    return max(0.0, min(1.0, val))


def build_css(
    img_hash: str,
    preset: dict,
    mask_mid_override: float | None,
    bg_blur_override: float | None,
    wide_pos_y_override: str | None,
    no_link_colors: bool,
) -> str:
    mask = dict(preset.get("mask", {}))
    m_top = float(mask.get("top", 0.82))
    m_mid_top = float(mask.get("midTop", 0.75))
    m_mid_bot = float(mask.get("midBottom", 0.74))
    m_bot = float(mask.get("bottom", 0.84))
    m_left = float(mask.get("leftOverlay", 0.24))

    if mask_mid_override is not None:
        base_mid = (m_mid_top + m_mid_bot) / 2.0
        delta = mask_mid_override - base_mid
        m_top = clamp01(m_top + delta)
        m_mid_top = clamp01(m_mid_top + delta)
        m_mid_bot = clamp01(m_mid_bot + delta)
        m_bot = clamp01(m_bot + delta)

    light_mask = dict(preset.get("lightMask", {}))
    l_edge = float(light_mask.get("edge", 0.92))
    l_mid = float(light_mask.get("mid", 0.88))

    blur_px = float(preset.get("bgBlurPx", 0.0)) if bg_blur_override is None else float(bg_blur_override)
    saturate = float(preset.get("bgSaturate", 1.0))
    wide_pos_y = wide_pos_y_override if wide_pos_y_override is not None else str(preset.get("widePosY", "42%"))
    use_link_colors = bool(preset.get("linkColors", True)) and not no_link_colors

    inline_fg_pct = preset.get("inlineBubbleFgPct", 9)
    pinned_base = preset.get("pinnedBubbleDarkBase", "#181a20")
    pinned_base_pct = preset.get("pinnedBubbleBasePct", 46)
    pinned_fg_pct = preset.get("pinnedBubbleFgPct", 13)
    code_alpha = float(preset.get("codeBlockAlpha", 0.55))
    input_base = preset.get("inputDarkBase", "#101216")
    input_base_pct = preset.get("inputBasePct", 42)
    input_fg_pct = preset.get("inputFgPct", 9)

    inset = "-4px" if blur_px > 0 else "0"
    filters = []
    if blur_px > 0:
        filters.append(f"blur({blur_px:g}px)")
    if abs(saturate - 1.0) > 1e-6:
        filters.append(f"saturate({saturate:g})")
    filter_line = f"\n  filter: {' '.join(filters)};" if filters else ""

    link_block = ""
    if use_link_colors:
        link_block = """
/* File & web links: muted sky blue, no background box */
body:not(.vscode-light):not(.vscode-high-contrast-light):where([data-look=new]) .root_5tKhew a {
  color: #7ab3e6 !important;
  background: transparent !important;
  padding: 0;
  text-decoration: none;
}
body:not(.vscode-light):not(.vscode-high-contrast-light):where([data-look=new]) .root_5tKhew a:hover {
  color: #9ec8f0 !important;
  background: transparent !important;
  text-decoration: underline;
}
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .root_5tKhew a {
  color: #1a62c6 !important;
  background: transparent !important;
  padding: 0;
}
:where([data-look=new]) .root_5tKhew a > code {
  color: inherit !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 !important;
}

/* Inline code / paths / commands: muted terracotta, no background box (excludes pre>code and a>code) */
body:not(.vscode-light):not(.vscode-high-contrast-light):where([data-look=new]) .root_5tKhew :not(pre):not(a) > code {
  color: #d6886a !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 2px;
}
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .root_5tKhew :not(pre):not(a) > code {
  color: #b55433 !important;
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 2px;
}
"""

    return f"""{START}
.root_aqhumA {{
  position: relative !important;
  isolation: isolate !important;
  background-image: none !important;
  background-color: #0c0d0f !important;
}}
body.vscode-light .root_aqhumA,
body.vscode-high-contrast-light .root_aqhumA {{
  background-color: var(--vscode-sideBar-background) !important;
}}
/* Dedicated wallpaper layer */
.root_aqhumA::before {{
  content: "";
  position: absolute;
  inset: {inset};
  z-index: -2;
  pointer-events: none;
  background-image: url("./custom-bg.jpg?v={img_hash}");
  background-position: center center;
  background-size: cover;
  background-repeat: no-repeat;{filter_line}
}}
/* Wide panel / editor tab aspect-ratio framing */
@media (min-aspect-ratio: 3/4) {{
  .root_aqhumA::before {{
    background-position: center {wide_pos_y};
  }}
}}
/* Pure deep-black directional scrim (avoids grayish sideBar haze) */
.root_aqhumA::after {{
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background:
    linear-gradient(to bottom,
      rgba(12, 13, 15, {m_top:.2f}) 0%,
      rgba(12, 13, 15, {m_mid_top:.2f}) 14%,
      rgba(12, 13, 15, {m_mid_bot:.2f}) 84%,
      rgba(12, 13, 15, {m_bot:.2f}) 100%),
    linear-gradient(to right,
      rgba(12, 13, 15, {m_left:.2f}) 0%,
      transparent 68%);
}}
/* Light theme scrim: follows sideBar background */
body.vscode-light .root_aqhumA::after,
body.vscode-high-contrast-light .root_aqhumA::after {{
  background: linear-gradient(to bottom,
    color-mix(in srgb, var(--vscode-sideBar-background) {l_edge * 100:g}%, transparent) 0%,
    color-mix(in srgb, var(--vscode-sideBar-background) {l_mid * 100:g}%, transparent) 50%,
    color-mix(in srgb, var(--vscode-sideBar-background) {l_edge * 100:g}%, transparent) 100%);
}}

/* Transparent scroll area + soft top/bottom fade mask */
.messagesContainer_07S1Yg {{
  background: transparent !important;
  -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 12px, #000 calc(100% - 14px), transparent 100%);
  mask-image: linear-gradient(to bottom, transparent 0, #000 12px, #000 calc(100% - 14px), transparent 100%);
}}
.header_aqhumA {{
  background-color: transparent !important;
  border-bottom-color: transparent !important;
}}

/* Clear opaque sticky bars, composer backplate, and wide-mode bottom fade */
.turnHeader_yLzcZQ[data-pins]::before,
.turnHeader_yLzcZQ[data-pins]::after {{
  background: transparent !important;
}}
.message_07S1Yg.stickyHeader_07S1Yg {{
  background-image: none !important;
}}
body:where([data-look=new]) .chatContainer_S9APUw > .stickyMode_S9APUw > .topSpacer_S9APUw {{
  background: none !important;
}}
body:where([data-look=new]) .chatContainer_S9APUw > .inputContainer_S9APUw::before,
body:where([data-look=new]) .chatContainer_S9APUw > .inputContainer_S9APUw::after {{
  background: none !important;
  box-shadow: none !important;
}}
body:where([data-look=new]) .stickyMode_S9APUw + .messageGradient_S9APUw {{
  background: none !important;
}}

/* Timestamps: remove solid root-background blocks */
body:where([data-look=new]) .message_yLzcZQ.userMessageContainer_yLzcZQ > [data-message-stamp][data-message-stamp][data-message-stamp] {{
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 4px !important;
  inset: auto 4px -7px auto;
}}
body:where([data-look=new]) .message_yLzcZQ.userMessageContainer_yLzcZQ[data-pinned] > [data-message-stamp] {{
  box-shadow: none !important;
}}
body:where([data-look=new]) .timelineMessage_yLzcZQ > [data-reply-stamp] .stamp_yLzcZQ {{
  background: transparent !important;
}}
body:where([data-look=new]) .stamp_yLzcZQ {{
  color: color-mix(in srgb, var(--vscode-foreground) 58%, transparent) !important;
}}
body:not(.vscode-light):not(.vscode-high-contrast-light):where([data-look=new]) .stamp_yLzcZQ {{
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.72);
}}

/* Inline user message bubble: light frosted glass */
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div:has(> .expandableContainer_yLzcZQ),
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div:has(> .userMessageAttachments_yLzcZQ:only-child),
.bubble_Ju-UIQ {{
  background: color-mix(in srgb, var(--vscode-foreground) {inline_fg_pct}%, transparent) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 15%, transparent) !important;
  -webkit-backdrop-filter: blur(10px) saturate(1.15);
  backdrop-filter: blur(10px) saturate(1.15);
}}

/* Pinned user message bubble: descendant selector, matched brightness + stronger blur */
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] div:has(> .expandableContainer_yLzcZQ),
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] div:has(> .userMessageAttachments_yLzcZQ:only-child),
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] [data-pinned-line],
body:where([data-look=new]) .userMessageContainer_yLzcZQ > [data-pinned-line] {{
  background: color-mix(in srgb, {pinned_base} {pinned_base_pct}%, var(--vscode-foreground) {pinned_fg_pct}%) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 18%, transparent) !important;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.22);
  -webkit-backdrop-filter: blur(18px) saturate(1.15);
  backdrop-filter: blur(18px) saturate(1.15);
}}
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] div:has(> .expandableContainer_yLzcZQ),
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] div:has(> .userMessageAttachments_yLzcZQ:only-child),
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] [data-pinned-line],
body:where(.vscode-light, .vscode-high-contrast-light) .userMessageContainer_yLzcZQ > [data-pinned-line] {{
  background: color-mix(in srgb, var(--vscode-sideBar-background) 78%, var(--vscode-foreground) 5%) !important;
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.10);
}}

/* Long user bubble expand/collapse fade bars & Show more / Show less pill buttons */
body:where([data-look=new]) .expandableContainer_yLzcZQ > .buttonContainer_yLzcZQ,
.truncationGradient_xGDvVg,
body:where([data-look=new]) .truncationGradient_yLzcZQ,
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div > [data-sender] {{
  background: transparent !important;
}}
body:where([data-look=new]) .expandButton_yLzcZQ,
body:where([data-look=new]) .collapseButton_yLzcZQ {{
  background-color: color-mix(in srgb, {pinned_base} {pinned_base_pct}%, var(--vscode-foreground) {pinned_fg_pct}%) !important;
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--vscode-foreground) 18%, transparent) !important;
  -webkit-backdrop-filter: blur(12px) saturate(1.15);
  backdrop-filter: blur(12px) saturate(1.15);
}}
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .expandButton_yLzcZQ,
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .collapseButton_yLzcZQ {{
  background-color: color-mix(in srgb, var(--vscode-sideBar-background) 82%, var(--vscode-foreground) 6%) !important;
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--vscode-foreground) 16%, transparent) !important;
}}

/* Code blocks: crisp dark translucent glass */
:where([data-look=new]) .codeBlockWrapper_5tKhew {{
  background: rgba(12, 13, 15, {code_alpha:.2f}) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 14%, transparent) !important;
  -webkit-backdrop-filter: blur(8px);
  backdrop-filter: blur(8px);
}}
:where(body.vscode-light, body.vscode-high-contrast-light) .codeBlockWrapper_5tKhew {{
  background: color-mix(in srgb, var(--vscode-sideBar-background) 66%, transparent) !important;
}}

/* Composer input box (border-color/box-shadow intentionally omit !important to preserve :focus-within ring) */
.inputContainer_cKsPxg {{
  background: color-mix(in srgb, {input_base} {input_base_pct}%, var(--vscode-foreground) {input_fg_pct}%) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 16%, transparent);
  box-shadow: inset 0 1px 0 color-mix(in srgb, var(--vscode-foreground) 10%, transparent), 0 4px 16px rgba(0, 0, 0, 0.22);
  -webkit-backdrop-filter: blur(14px) saturate(1.15);
  backdrop-filter: blur(14px) saturate(1.15);
}}
:where(body.vscode-light, body.vscode-high-contrast-light) .inputContainer_cKsPxg {{
  background: color-mix(in srgb, var(--vscode-sideBar-background) 64%, var(--vscode-foreground) 5%) !important;
  box-shadow: inset 0 1px 0 color-mix(in srgb, var(--vscode-foreground) 6%, transparent), 0 4px 14px rgba(0, 0, 0, 0.08);
}}
.inputContainerBackground_cKsPxg {{
  background: transparent !important;
}}
.inputFooter_gGYT1w {{
  border-top-color: color-mix(in srgb, var(--vscode-foreground) 10%, transparent);
}}
{link_block}{END}"""


def find_extension_dir(explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit).expanduser()
        if not (p / "webview" / "newLook.css").exists():
            sys.exit(f"[ERROR] webview/newLook.css not found under {p}")
        return p
    base = Path.home() / ".vscode" / "extensions"
    cands = [
        p for p in base.glob("anthropic.claude-code-*")
        if (p / "webview" / "newLook.css").exists()
    ]
    if not cands:
        sys.exit(f"[ERROR] No anthropic.claude-code-* extension found under {base}. Use --extension-dir to specify one.")

    def ver(p: Path):
        m = re.search(r"claude-code-(\d+(?:\.\d+)*)", p.name)
        return tuple(int(x) for x in m.group(1).split(".")) if m else (0,)

    return max(cands, key=ver)


def check_settings() -> None:
    if sys.platform.startswith("win"):
        p = Path.home() / "AppData" / "Roaming" / "Code" / "User" / "settings.json"
    elif sys.platform == "darwin":
        p = Path.home() / "Library" / "Application Support" / "Code" / "User" / "settings.json"
    else:
        p = Path.home() / ".config" / "Code" / "User" / "settings.json"
    if not p.exists():
        print(f"[WARN] VS Code settings.json not found at {p}. Make sure claudeCode.newLook is set to true.")
        return
    try:
        raw = re.sub(r"//.*", "", p.read_text(encoding="utf-8"))
        settings = json.loads(raw)
    except Exception as exc:  # noqa: BLE001
        print(f"[WARN] Failed to parse settings.json ({exc}); skipping newLook check.")
        return
    if settings.get("claudeCode.newLook") is not True:
        print('[WARN] "claudeCode.newLook" is not true in settings.json; '
              'legacy look does not load webview/newLook.css.')


def make_backup(css_path: Path, backup_dir: Path) -> Path:
    backup_dir.mkdir(parents=True, exist_ok=True)
    backup = backup_dir / f"newLook.{datetime.now():%Y%m%d-%H%M%S-%f}.css.bak"
    shutil.copyfile(css_path, backup)
    return backup


def strip_block(css: str) -> tuple[str, bool]:
    if START not in css or END not in css:
        return css, False
    a = css.index(START)
    b = css.index(END) + len(END)
    before = css[:a].rstrip()
    after = css[b:].lstrip()
    if after:
        cleaned = before + "\n\n" + after
    else:
        cleaned = before + ("\n" if before else "")
    return cleaned, True


def main() -> None:
    ap = argparse.ArgumentParser(description="Custom wallpaper & glassmorphism backdrop for VS Code Claude Code.")
    ap.add_argument("--image", help="Path to wallpaper image (jpg/png/webp; recommended 2048x2048 1:1 or 1800x2250 4:5)")
    ap.add_argument("--preset", default="clear-dark", help="Preset name from presets/ (default: clear-dark)")
    ap.add_argument("--list-presets", action="store_true", help="List available presets and exit")
    ap.add_argument("--mask-mid", type=float, help="Override dark scrim middle opacity [0.0, 1.0]")
    ap.add_argument("--bg-blur", type=float, help="Override wallpaper blur radius in px (0 = crisp)")
    ap.add_argument("--wide-pos-y", help="Override vertical focal position on wide panels (e.g. 42%%)")
    ap.add_argument("--no-link-colors", action="store_true", help="Keep original link and inline-code colors")
    ap.add_argument("--extension-dir", help="Manually specify anthropic.claude-code-* extension directory")
    ap.add_argument("--backup-dir", help="Directory for CSS backups (default: ./backups)")
    ap.add_argument("--dry-run", action="store_true", help="Inspect targets without writing any files")
    ap.add_argument("--restore", action="store_true", help="Remove the custom CSS block from newLook.css")
    ap.add_argument("--remove-image", action="store_true", help="When used with --restore, also delete webview/custom-bg.jpg")
    args = ap.parse_args()

    if args.list_presets:
        list_presets()
        return

    if not args.restore and not args.image:
        ap.error("--image <path> is required when applying (or pass --restore / --list-presets)")
    if args.mask_mid is not None and not (0.0 <= args.mask_mid <= 1.0):
        sys.exit(f"[ERROR] --mask-mid must be in [0.0, 1.0], got {args.mask_mid}")
    if args.bg_blur is not None and args.bg_blur < 0.0:
        sys.exit(f"[ERROR] --bg-blur must be >= 0, got {args.bg_blur}")

    ext = find_extension_dir(args.extension_dir)
    webview = ext / "webview"
    css_path = webview / "newLook.css"
    dst_img = webview / "custom-bg.jpg"
    backup_dir = Path(args.backup_dir).expanduser() if args.backup_dir else (SCRIPT_DIR / "backups")

    print(f"Extension dir: {ext}")
    css = css_path.read_text(encoding="utf-8")

    if args.restore:
        new_css, removed = strip_block(css)
        img_exists = dst_img.exists()
        if not removed and not (args.remove_image and img_exists):
            print("No custom background block found in newLook.css; nothing to restore.")
            return
        if args.dry_run:
            print(f"[dry-run] Would remove CSS block: {removed}")
            if args.remove_image:
                print(f"[dry-run] Would remove image: {dst_img} (exists={img_exists})")
            return
        if removed:
            backup = make_backup(css_path, backup_dir)
            css_path.write_text(new_css, encoding="utf-8")
            print(f"Restored -> {css_path}")
            print(f"Backup   -> {backup}")
        if args.remove_image and img_exists:
            dst_img.unlink()
            print(f"Removed  -> {dst_img}")
        print("Done. Run Ctrl+Shift+P -> 'Developer: Reload Window' in VS Code.")
        return

    preset = load_preset(args.preset)
    img = Path(args.image).expanduser()
    if not img.exists():
        sys.exit(f"[ERROR] Image not found: {img}")
    img_hash = hashlib.md5(img.read_bytes()).hexdigest()[:8]
    css_block = build_css(
        img_hash=img_hash,
        preset=preset,
        mask_mid_override=args.mask_mid,
        bg_blur_override=args.bg_blur,
        wide_pos_y_override=args.wide_pos_y,
        no_link_colors=args.no_link_colors,
    )

    print(f"Image:  {img} ({img.stat().st_size / 1024:.0f} KB, ?v={img_hash})")
    print(f"Preset: {args.preset} (link_colors={'off' if args.no_link_colors or not preset.get('linkColors', True) else 'on'})")

    check_settings()

    missing = [t for t in REQUIRED_TOKENS if t not in css]
    if missing:
        print(f"[WARN] newLook.css is missing expected tokens: {', '.join(missing)}")
        print("       Your extension version may differ; affected rules may not apply.")

    has_block = START in css and END in css
    if args.dry_run:
        print(f"[dry-run] Would copy image -> {dst_img}")
        print(f"[dry-run] Cache-bust tag   -> ?v={img_hash}")
        print(f"[dry-run] CSS block action -> {'replace existing' if has_block else 'append'}")
        return

    if img.resolve() != dst_img.resolve():
        shutil.copyfile(img, dst_img)
    print(f"Copied image -> {dst_img}")

    backup = make_backup(css_path, backup_dir)
    if has_block:
        a = css.index(START)
        b = css.index(END) + len(END)
        new_css = css[:a] + css_block + css[b:]
        action = "Replaced existing CSS block"
    else:
        new_css = css.rstrip() + "\n\n" + css_block + "\n"
        action = "Appended CSS block"
    css_path.write_text(new_css, encoding="utf-8")
    print(f"{action} -> {css_path}")
    print(f"Backup -> {backup}")
    print("Done. Run Ctrl+Shift+P -> 'Developer: Reload Window' in VS Code.")


if __name__ == "__main__":
    main()

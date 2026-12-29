# Manual CSS Block (`clear-dark` Preset)

If you prefer not to run `claude_bg.py`:

1. Locate your extension directory:
   - Windows: `%USERPROFILE%\.vscode\extensions\anthropic.claude-code-<version>-*`
   - macOS / Linux: `~/.vscode/extensions/anthropic.claude-code-<version>-*`
2. Copy your wallpaper to `<extension-dir>/webview/custom-bg.jpg`.
3. Append the block below to `<extension-dir>/webview/newLook.css` (bump `?v=1` whenever you swap the image).
4. Ensure `"claudeCode.newLook": true` in VS Code settings, then run **`Developer: Reload Window`**.

```css
/* ===== Claude Code custom background (start) ===== */
.root_aqhumA {
  position: relative !important;
  isolation: isolate !important;
  background-image: none !important;
  background-color: #0c0d0f !important;
}
body.vscode-light .root_aqhumA,
body.vscode-high-contrast-light .root_aqhumA {
  background-color: var(--vscode-sideBar-background) !important;
}
.root_aqhumA::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: -2;
  pointer-events: none;
  background-image: url("./custom-bg.jpg?v=1");
  background-position: center center;
  background-size: cover;
  background-repeat: no-repeat;
}
@media (min-aspect-ratio: 3/4) {
  .root_aqhumA::before {
    background-position: center 42%;
  }
}
.root_aqhumA::after {
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background:
    linear-gradient(to bottom,
      rgba(12, 13, 15, 0.82) 0%,
      rgba(12, 13, 15, 0.75) 14%,
      rgba(12, 13, 15, 0.74) 84%,
      rgba(12, 13, 15, 0.84) 100%),
    linear-gradient(to right,
      rgba(12, 13, 15, 0.24) 0%,
      transparent 68%);
}
body.vscode-light .root_aqhumA::after,
body.vscode-high-contrast-light .root_aqhumA::after {
  background: linear-gradient(to bottom,
    color-mix(in srgb, var(--vscode-sideBar-background) 92%, transparent) 0%,
    color-mix(in srgb, var(--vscode-sideBar-background) 88%, transparent) 50%,
    color-mix(in srgb, var(--vscode-sideBar-background) 92%, transparent) 100%);
}
.messagesContainer_07S1Yg {
  background: transparent !important;
  -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 12px, #000 calc(100% - 14px), transparent 100%);
  mask-image: linear-gradient(to bottom, transparent 0, #000 12px, #000 calc(100% - 14px), transparent 100%);
}
.header_aqhumA {
  background-color: transparent !important;
  border-bottom-color: transparent !important;
}
.turnHeader_yLzcZQ[data-pins]::before,
.turnHeader_yLzcZQ[data-pins]::after {
  background: transparent !important;
}
.message_07S1Yg.stickyHeader_07S1Yg {
  background-image: none !important;
}
body:where([data-look=new]) .chatContainer_S9APUw > .stickyMode_S9APUw > .topSpacer_S9APUw {
  background: none !important;
}
body:where([data-look=new]) .chatContainer_S9APUw > .inputContainer_S9APUw::before,
body:where([data-look=new]) .chatContainer_S9APUw > .inputContainer_S9APUw::after {
  background: none !important;
  box-shadow: none !important;
}
body:where([data-look=new]) .stickyMode_S9APUw + .messageGradient_S9APUw {
  background: none !important;
}
body:where([data-look=new]) .message_yLzcZQ.userMessageContainer_yLzcZQ > [data-message-stamp][data-message-stamp][data-message-stamp] {
  background: transparent !important;
  box-shadow: none !important;
  padding: 0 4px !important;
  inset: auto 4px -7px auto;
}
body:where([data-look=new]) .message_yLzcZQ.userMessageContainer_yLzcZQ[data-pinned] > [data-message-stamp] {
  box-shadow: none !important;
}
body:where([data-look=new]) .timelineMessage_yLzcZQ > [data-reply-stamp] .stamp_yLzcZQ {
  background: transparent !important;
}
body:where([data-look=new]) .stamp_yLzcZQ {
  color: color-mix(in srgb, var(--vscode-foreground) 58%, transparent) !important;
}
body:not(.vscode-light):not(.vscode-high-contrast-light):where([data-look=new]) .stamp_yLzcZQ {
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.72);
}
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div:has(> .expandableContainer_yLzcZQ),
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div:has(> .userMessageAttachments_yLzcZQ:only-child),
.bubble_Ju-UIQ {
  background: color-mix(in srgb, var(--vscode-foreground) 9%, transparent) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 15%, transparent) !important;
  -webkit-backdrop-filter: blur(10px) saturate(1.15);
  backdrop-filter: blur(10px) saturate(1.15);
}
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] div:has(> .expandableContainer_yLzcZQ),
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] div:has(> .userMessageAttachments_yLzcZQ:only-child),
body:where([data-look=new]) .turnHeader_yLzcZQ[data-pinned] [data-pinned-line],
body:where([data-look=new]) .userMessageContainer_yLzcZQ > [data-pinned-line] {
  background: color-mix(in srgb, #181a20 46%, var(--vscode-foreground) 13%) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 18%, transparent) !important;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.22);
  -webkit-backdrop-filter: blur(18px) saturate(1.15);
  backdrop-filter: blur(18px) saturate(1.15);
}
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] div:has(> .expandableContainer_yLzcZQ),
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] div:has(> .userMessageAttachments_yLzcZQ:only-child),
body:where(.vscode-light, .vscode-high-contrast-light) .turnHeader_yLzcZQ[data-pinned] [data-pinned-line],
body:where(.vscode-light, .vscode-high-contrast-light) .userMessageContainer_yLzcZQ > [data-pinned-line] {
  background: color-mix(in srgb, var(--vscode-sideBar-background) 78%, var(--vscode-foreground) 5%) !important;
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.10);
}
body:where([data-look=new]) .expandableContainer_yLzcZQ > .buttonContainer_yLzcZQ,
.truncationGradient_xGDvVg,
body:where([data-look=new]) .truncationGradient_yLzcZQ,
body:where([data-look=new]) .userMessageContainer_yLzcZQ > div > [data-sender] {
  background: transparent !important;
}
body:where([data-look=new]) .expandButton_yLzcZQ,
body:where([data-look=new]) .collapseButton_yLzcZQ {
  background-color: color-mix(in srgb, #181a20 46%, var(--vscode-foreground) 13%) !important;
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--vscode-foreground) 18%, transparent) !important;
  -webkit-backdrop-filter: blur(12px) saturate(1.15);
  backdrop-filter: blur(12px) saturate(1.15);
}
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .expandButton_yLzcZQ,
body:where(.vscode-light, .vscode-high-contrast-light):where([data-look=new]) .collapseButton_yLzcZQ {
  background-color: color-mix(in srgb, var(--vscode-sideBar-background) 82%, var(--vscode-foreground) 6%) !important;
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--vscode-foreground) 16%, transparent) !important;
}
:where([data-look=new]) .codeBlockWrapper_5tKhew {
  background: rgba(12, 13, 15, 0.55) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 14%, transparent) !important;
  -webkit-backdrop-filter: blur(8px);
  backdrop-filter: blur(8px);
}
:where(body.vscode-light, body.vscode-high-contrast-light) .codeBlockWrapper_5tKhew {
  background: color-mix(in srgb, var(--vscode-sideBar-background) 66%, transparent) !important;
}
.inputContainer_cKsPxg {
  background: color-mix(in srgb, #101216 42%, var(--vscode-foreground) 9%) !important;
  border-color: color-mix(in srgb, var(--vscode-foreground) 16%, transparent);
  box-shadow: inset 0 1px 0 color-mix(in srgb, var(--vscode-foreground) 10%, transparent), 0 4px 16px rgba(0, 0, 0, 0.22);
  -webkit-backdrop-filter: blur(14px) saturate(1.15);
  backdrop-filter: blur(14px) saturate(1.15);
}
:where(body.vscode-light, body.vscode-high-contrast-light) .inputContainer_cKsPxg {
  background: color-mix(in srgb, var(--vscode-sideBar-background) 64%, var(--vscode-foreground) 5%) !important;
  box-shadow: inset 0 1px 0 color-mix(in srgb, var(--vscode-foreground) 6%, transparent), 0 4px 14px rgba(0, 0, 0, 0.08);
}
.inputContainerBackground_cKsPxg {
  background: transparent !important;
}
.inputFooter_gGYT1w {
  border-top-color: color-mix(in srgb, var(--vscode-foreground) 10%, transparent);
}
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
/* ===== Claude Code custom background (end) ===== */
```

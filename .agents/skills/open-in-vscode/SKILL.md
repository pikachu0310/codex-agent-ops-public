---
name: open-in-vscode
description: Open local files in VS Code without Computer Use only when the user explicitly asks to open them in VS Code or explicitly invokes $open-in-vscode. Routes Windows and WSL paths and supports line and column selection. Never invoke merely because a document was created, updated, shown, or reviewed.
---

# Open in VS Code

Use VS Code only as an explicitly requested external reading or editing surface.

## Invocation boundary

- Run this skill only when the current request, or an unambiguously still-active request, explicitly says to open the file or workspace in VS Code.
- Do not invoke it after creating or updating a document, or because the user asks to see, read, review, or inspect a file without naming VS Code.
- Otherwise keep the user in Codex App and return clickable local-file links. Do not launch or foreground an editor.
- Open the editor tab at the relevant line. Do not automatically open Markdown preview, activate a window, create a new window, or change layout.
- A brief foreground change during initial VS Code or Remote - WSL connection is acceptable. Keep later operations light by reusing a window.
- Never use Computer Use merely to open a known path or line. Use application UI control only when the user explicitly needs an interactive UI action that the CLI cannot perform.

## Run the helper

Run `scripts/open-in-vscode.ps1` in a one-off Windows PowerShell process. `-ExecutionPolicy Bypass` applies only to that process and avoids changing the user's persistent execution policy. Pass an absolute file path and, when known, the owning repository or workspace root.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '<skill-directory>\scripts\open-in-vscode.ps1' -Path 'C:\path\to\document.md' -Workspace 'C:\path\to\project' -Line 12 -Column 1
```

WSL paths may be Linux paths or `\\wsl.localhost\<distro>\...` UNC paths. The helper routes them through the official Remote - WSL CLI instead of opening them as local UNC files.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '<skill-directory>\scripts\open-in-vscode.ps1' -Path '/home/user/project/document.md' -Workspace '/home/user/project' -Distro 'Ubuntu-24.04' -Line 12
```

Use the current project root as `-Workspace` when it is known. Otherwise let the helper use the file's parent directory.

## Failure handling

- Treat a nonzero exit code or a helper error as failure and report its message.
- The helper checks that the file, workspace, VS Code CLI, WSL distribution, and Remote - WSL extension exist before opening.
- If VS Code accepts the request but the expected WSL window does not appear, inspect `code --status` and the Remote - WSL log. Do not fall back to Computer Use just to retry the same path.
- Do not install extensions, change settings, or create services unless the current user request authorizes that change.

# Portability notes

完全検証対象は、Windows 11のCodex AppとUbuntu-24.04 WSL2です。

## macOS

移植しやすいもの：

- `AGENTS.md`
- contextの分離
- Codex Intentのtask運用
- repository-local Skill
- Python validator

変更が必要なもの：

- `open-in-vscode.ps1`はWindows／WSL用なので、macOSでは`code --reuse-window --goto`を直接使うSkillへ置き換える
- `bootstrap.ps1`ではなく`bootstrap.sh`を使う
- `install-plugin.ps1`の代わりに現在のCodex CLIでmarketplaceを登録する
- Windows App固有のagent environment説明を読み替える

## native Linux

`bootstrap.sh`と`check_public.py`は利用できます。

Codexのdesktop surface、Plugin browser、task pinningが利用できるかは、配布時点の公式対応状況を確認してください。Codex CLIだけでは、この記事と同じApp上の一覧・pin・Handoff体験を完全には再現できません。

## Windows filesystemだけで使う

OpenAI公式資料がWindows-native agent向けに推奨する構成です。

repositoryをWindows driveへ置き、`AGENTS.md`のWSL経由command規則を自分のprojectに合わせて変更します。Linux専用toolが不要なら、この方がpath変換とRemote - WSLへの依存を減らせます。

## WSL agentへ切り替える

Codex AppのSettingsでagent environmentをWSLへ切り替えると、Linux commandを直接実行できます。

ただし、Windows application操作、PowerShell helper、既存projectのpath、global Skillの配置が変わります。切り替え後は新しいtaskで`AGENTS.md`、Plugin、VS Code表示を再検証してください。

## portabilityの原則

fileを同じ場所へcopyすることより、次のcontractを保つことを優先します。

- 一成果・一task
- contextのon-demand routing
- safeなpermission既定値
- 自動検証とhuman reviewの分離
- 外部action直前の確認
- 結果を人間が回収できる表示面

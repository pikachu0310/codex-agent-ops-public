# Troubleshooting

## `codex plugin`が見つからない

PATHの先頭に古いCodex CLIがある可能性があります。

```powershell
Get-Command codex -All
codex --version
codex plugin --help
```

Plugin commandがなければ、Codex AppとCLIを更新するか、Codex AppのPlugins画面からrepo marketplaceを追加します。scriptから`config.toml`を直接編集しないでください。

## PluginをinstallしたのにSkillが見えない

PluginやSkillは新しいtaskで読み直されます。

1. PluginのInstalled状態を確認する
2. Codex Appを必要に応じて再起動する
3. 新しいtaskを開始する
4. `$codex-intent`を明示する

古いtaskへ再installを繰り返しても、そのtaskの初期contextは更新されない場合があります。

## WSL repositoryでcommandがWindows側へ流れる

Windows-native agentはPowerShellで動きます。repositoryの`AGENTS.md`へ、Linux toolingを次の形式で実行する規則を置きます。

```powershell
wsl.exe -d Ubuntu-24.04 -- /bin/bash -lc "<command>"
```

Windows版NodeやnpmをWSL checkoutへ実行しないでください。

## `open-in-vscode`がVS Codeを開けない

確認項目：

- `code.cmd`がPATHにある
- VS CodeのRemote - WSL extensionが入っている
- 指定したdistribution名が`wsl -l -v`と一致する
- fileとworkspaceが同じWSL distributionにある

SkillはComputer Useへ自動fallbackしません。helperのerrorを直してから再試行します。

## context fileがcommit対象に見える

```bash
git check-ignore -v context/ME.md context/PROJECTS.md context/CANDIDATES.md
git status --short --ignored context
```

追跡済みの場合、単に`.gitignore`へ追加しても追跡は止まりません。公開前にfileの内容とGit historyを監査してください。公開済みhistoryからの削除は別の不可逆操作なので、backupと影響を確認してから行います。

## validatorがUUIDを検出する

public treeには実task IDを置かない方針です。documentationで形式を説明する場合も、UUIDの実例ではなく`<THREAD_ID>`のようなplaceholderを使います。

## model名や画面が記事と違う

model、plan、pricing、Codex App UIはsnapshot後に変わりえます。記事の固有名より、task、context、permission、validationのcontractを再現してください。

現在の仕様は次を確認します。

- [Windows App](https://learn.chatgpt.com/docs/windows/windows-app)
- [Plugins](https://learn.chatgpt.com/docs/plugins)
- [Skills & Plugins](https://learn.chatgpt.com/docs/skills-and-plugins)
- [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)

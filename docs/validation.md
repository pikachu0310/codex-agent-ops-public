# Validation

「fileを置いた」と「運用を再現できた」を分けます。

## 自動検査

Ubuntu-24.04 WSLのrepository rootから実行します。

```bash
python3 scripts/check_public.py
```

検査内容：

- 必須fileとJSONの構造
- marketplaceとPlugin manifestの対応
- safeなCodex config sample
- live contextがGit追跡されていないこと
- common credential、private key、task ID、個人pathのpattern
- 97 public Skill nameとlock fileの一致
- 120 visible entry／119 distinct nameのinventory count
- vendored Skill treeとsupporting fileのSHA-256
- Markdown内のlocal link
- root licenseとthird-party notice

reachableなGit historyも検査する場合：

```bash
python3 scripts/check_public.py --history
```

## Codex Intentの専用検査

Windows PowerShellをWSLから呼びます。

```bash
powershell.exe -NoProfile -ExecutionPolicy Bypass \
  -File "$(wslpath -w plugins/codex-intent/scripts/check.ps1)"
```

OpenAIのPlugin validatorとSkill validatorがinstallされている環境では、付属runnerで全97 SkillとPluginを検査します。

```bash
python3 scripts/validate_codex_assets.py \
  --codex-home /mnt/c/Users/<windows-user>/.codex
```

`<windows-user>`は自分のWindows user名へ置き換えます。runnerはvalidatorをcopyせず、指定された現在のCodex App installationから実行します。このpathはOpenAIの内部安定APIではないため、配置が変わった場合は現在の`skill-creator`／`plugin-creator`を確認してください。

## bootstrap smoke test

一時directoryへ初期化し、既存fileを上書きしないことを確認します。

```bash
python3 tests/test_bootstrap.py
```

このtestは次を確認します。

- Bash bootstrapが三つのcontext fileを作る
- 二回目の実行が既存内容を保持する
- PowerShellが利用可能ならPowerShell bootstrapも同じ契約を満たす
- 初期化先にcredentialやGit設定を書かない

## human smoke test

次はCodex AppのhostとUIが必要なので、自動検査だけでは証明できません。

1. repositoryを新しいprojectとして追加する
2. root `AGENTS.md`の要点をCodexに説明させる
3. Codex Intentをinstallし、新しいtaskを開始する
4. 受付から一つの成果taskを作る
5. title、project、Local／Worktree、pinを確認する
6. `README.md`を`open-in-vscode`で開く
7. 結果taskから外部actionを頼み、直前確認で止まることを確認する

## release前検査

- current treeとreachable historyの`check_public.py`が成功
- repository-owned fileに対する`git diff --check`が成功
- vendored sourceのMarkdown hard breakなど、配布元由来の末尾空白は改変せず別枠で確認
- Plugin／Skill validatorが成功
- Bash／PowerShell bootstrap smokeが成功
- Markdown linkを確認
- 公開画像をOCR・目視・metadata検査
- Git author emailが公開用noreply address
- public GitHub設定でsecret scanning、private vulnerability reporting、branch ruleを確認
- 記事が固定tagを参照している

外部公開前には、local検証結果とGitHub上の設定を分けて確認します。

## 2026-08-31 snapshotの検証記録

| 検査 | 結果 |
| --- | --- |
| public tree validator | PASS |
| repository-owned diff whitespace | PASS。vendored sourceのMarkdown hard breakは除外 |
| OpenAI Skill validator | 97 / 97 PASS |
| OpenAI Plugin validator | 1 / 1 PASS |
| Codex Intent contract | PASS、version 0.3.0、5 files |
| Bash bootstrap二回実行 | PASS、二回目は既存contextを保持 |
| Windows PowerShell bootstrap二回実行 | PASS、WSL UNC destinationで既存contextを保持 |

Codex App上でのPlugin install、Intentからのtask作成、pin、Unity Editor接続はhost／実projectを変えるhuman smoke testなので、local file検査とは別に扱います。

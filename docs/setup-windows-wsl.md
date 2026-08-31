# Setup: Windows 11 + Codex App + Ubuntu-24.04 WSL2

この手順は、2026年8月31日時点のreference environmentを再現します。

Codex AppのUIやPlugin commandは変わる可能性があります。画面と手順が一致しない場合は、先に[OpenAI公式のWindows App](https://learn.chatgpt.com/docs/windows/windows-app)と[Plugins](https://learn.chatgpt.com/docs/plugins)を確認してください。

## 1. 必要なもの

- Windows 11
- Codex App
- WSL2のUbuntu-24.04
- Git
- Python 3.10以上
- PowerShell 7またはWindows PowerShell 5.1
- 任意: GitHub CLI
- 任意: VS CodeとRemote - WSL extension

coreのIntent／Context運用には、NodeやUnityは要りません。追加Skillのhelperまで使う場合は、用途に応じて次が必要です。

- `natural-japanese`のPython lint: `uv`と、初回dependency取得のnetwork access
- `unity-skills`: Unity 2022.3以降、UnitySkills package、localhostのREST server、Python 3
- `open-in-vscode`: Windows版VS Code CLIとRemote - WSL extension

Codex AppはMicrosoft Storeまたは次のcommandから導入できます。

```powershell
winget install --id 9PLM9XGG6VKS -s msstore
```

WSLが未導入なら、管理者PowerShellで次を実行し、必要に応じて再起動します。

```powershell
wsl --install -d Ubuntu-24.04
```

確認します。

```powershell
wsl --status
wsl -l -v
git --version
python --version
```

Ubuntu側も確認します。

```powershell
wsl.exe -d Ubuntu-24.04 -- bash -lc "git --version && python3 --version"
```

## 2. 自分用repositoryを作る

推奨は、GitHubの`Use this template`から新しい**private repository**を作る方法です。

このsnapshotを直接cloneする場合は、Ubuntu側で次を実行します。

```bash
mkdir -p ~/github
cd ~/github
git clone https://github.com/pikachu0310/codex-agent-ops-public.git
cd codex-agent-ops-public
```

記事公開前やGitHub repository作成前は、配布archiveを展開したdirectoryでも同じfile構造を試せます。

`.agents/skills`はrepository-local scopeです。clone後にCodex Appへprojectを追加し、新しいtaskを開始すると、96個のSkillが別installなしで候補になります。既存taskはSkill一覧を読み直さないため、新規taskで確認してください。

## 3. contextを初期化する

Ubuntu側で実行します。

```bash
bash scripts/bootstrap.sh
```

次の三fileが、存在しない場合だけ作られます。

```text
context/ME.md
context/PROJECTS.md
context/CANDIDATES.md
```

これらは`.gitignore`されています。sampleをそのまま使わず、自分の作業判断を変える情報だけへ書き換えてください。

`PERSONAL.md`は自動作成しません。生活や健康を含む詳しいcontextが本当に必要な場合だけ、自分で役割と読み取り条件を決めてください。

## 4. 公開前validatorを実行する

```bash
python3 scripts/check_public.py
```

この時点では、sample以外の個人contextはGitへ追跡されていないことを確認します。

```bash
git status --short --ignored context
git check-ignore context/ME.md context/PROJECTS.md context/CANDIDATES.md
```

## 5. Codex Appの環境を選ぶ

このsnapshotで検証した構成は次です。

- Agent environment: `Windows native`
- Integrated terminal: `PowerShell`
- repository: Ubuntu-24.04 WSL filesystem
- Linux command: `wsl.exe -d Ubuntu-24.04 -- /bin/bash -lc ...`

Codex Appで`Add new project`を選び、File Explorerのaddress欄へ`\\wsl$\`と入力してUbuntuのrepositoryを開きます。

OpenAI公式資料では、Windows-native agentを使い続ける場合はWindows filesystemへprojectを置く方が信頼性が高いと説明されています。このsnapshotは、Linux toolingをWSLへ揃える本人の実運用を再現するため、repository側の`AGENTS.md`で明示的にWSL経由を要求しています。

より単純にしたい場合は、Codex AppのSettingsでAgent environmentを`WSL`へ切り替えて再起動できます。その場合、PowerShell helperやWindows application操作の経路は異なるため、このreleaseの完全検証結果とは分けて扱ってください。

## 6. permissionを安全側から始める

最初のtaskではcomposerのpermissionを`Ask for approval`にします。

`.codex/config.example.toml`は、次の安全側の値だけを示します。

```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```

既存の`~/.codex/config.toml`を上書きしないでください。model名、service、device、project pathを含む個人設定を丸ごと共有しないでください。

## 7. repo marketplaceを登録する

まず、実行予定だけを表示します。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1
```

表示されたrepository rootとmarketplace名が正しい場合だけ、`-Apply`を付けます。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1 -Apply
```

scriptは概念上、次の正式なCodex commandを実行します。

```text
codex plugin marketplace add <repository-root>
codex plugin add codex-intent@codex-agent-ops-public
```

Plugin commandを持たない古いCodex CLIがPATHの先頭にある場合、scriptは何も変更せず停止します。Codex Appを更新するか、AppのPlugins画面からrepo marketplaceを追加してください。

Plugin導入後は、既存taskではなく新しいtaskを開始します。SkillとPluginは新しいtaskで読み直されます。

## 8. Intent受付を作る

新しいtaskで次を依頼します。

```text
$codex-intent 受付をT001–T015で初期化してください。
```

作られた受付をpinします。受付へ小さな成果を一つ渡し、次を人間が確認します。

- 一つの成果taskだけが作られた
- `T001 · 成果名`の形式になった
- 適切なprojectとLocalが選ばれた
- 成果taskがpinされた
- 受付自身が実装を始めていない

taskの作成とpinはCodex Appのhost機能へ依存するため、static validatorだけでは完了にできません。

## 9. VS Code表示を試す

VS CodeとRemote - WSLが入っている場合、新しいCodex taskで次を依頼します。

```text
README.mdをVS Codeで開いてください。
```

`open-in-vscode` Skillは既知のpathをCLI経由で開き、Computer Useを使いません。

このSkillは、本人が現在の依頼でVS Codeを明示した場合だけ動きます。文書を作った、見たい、reviewしたい、という依頼だけではeditorを起動しません。

## 10. optional Skillを確認する

全Skill名と配布元を確認します。

```bash
python3 -m json.tool config/skills.lock.json >/dev/null
python3 scripts/check_public.py
```

Unityを使う場合は、[Unity Skillsのroot protocol](../.agents/skills/unity-skills/SKILL.md)にある`GET /health`から始めます。Skill文書の収録だけではUnity packageやserverをinstallしません。

Google Drive、Browser、DocumentsなどOpenAI配布の23 Skillは、Codex AppのPlugins画面で必要なものだけ導入・接続します。connector authenticationはこのrepositoryから再現・copyしません。

## 初回成功の条件

- `check_public.py`が成功する
- public treeの97 Skill nameと、参照環境の120 visible entry／119 distinct nameの台帳が一致する
- Codex Appがroot `AGENTS.md`を説明できる
- `$codex-intent`から一つの成果taskを作れる
- project、Local／Worktree、pinが意図どおりになる
- 人間向け文書をVS Codeで開ける
- 実contextがGitの追跡対象になっていない

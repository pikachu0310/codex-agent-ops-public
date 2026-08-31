# Codex Agent Ops Public

Codex Agent Ops Publicは、Codex Appへ仕事を渡し、必要な文脈を選び、検証結果を人間が回収するまでの運用を再現する公開用snapshotです。

個人用のprivate repositoryをそのまま公開したものではありません。仕組みを残し、個人情報・実project・task ID・credentialを架空のsampleへ置き換えています。

> [!IMPORTANT]
> これはOpenAI公式templateでも、継続保守を約束するdistributionでもありません。2026年8月31日時点の個人運用を、公開可能な形で固定した参照実装です。

## 何が変わるのか

AIへ依頼できる仕事が増えると、次に詰まるのは人間の確認です。このrepositoryでは、次の境界を明示します。

- 一つの成果を一つのCodex taskで扱う
- 思いつきを薄いIntent受付へ預ける
- `AGENTS.md`、Skill、必要時だけ読むcontextを分ける
- 通常は`Local`、編集競合を避けたいときだけ`Worktree`を使う
- 調査、実装、自動検証、実機確認、外部反映、本人確認を分ける
- taskをpinしたまま結果一覧として残し、人間が確認してから整理する
- 公開、送信、削除、購入、deployなどは実行直前に人間が確認する

```mermaid
flowchart LR
    I[思いつき] --> Q[Codex Intent受付]
    Q --> T[一成果・一task]
    T --> R[projectと環境を選ぶ]
    R --> C[AGENTS / Skill / 必要なcontext]
    C --> V[調査・実装・自動検証]
    V --> P[pinされた結果]
    P --> H[人間の実機確認・判断]
```

## 収録物

| 場所 | 役割 |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | repository固有の権限、context、検証規則 |
| [`plugins/codex-intent`](plugins/codex-intent) | Intentを成果ごとのCodex taskへ振り分けるPlugin |
| [`.agents/skills`](.agents/skills) | 再配布可能な現行Skillと公開用互換版。Unity suiteも階層ごと収録 |
| [`context/examples`](context/examples) | 個人情報を含まないcontext sample |
| [`config/skills.lock.json`](config/skills.lock.json) | このtaskで見えていた全120 entry／119 distinct nameのinventory、来歴、hash |
| [`config/plugins.snapshot.json`](config/plugins.snapshot.json) | 利用していたPluginの公開可能な名前一覧 |
| [`docs`](docs) | setup、architecture、運用、検証、制限 |
| [`scripts`](scripts) | context初期化、Plugin導入、公開前validator |
| [`article/trap.md`](article/trap.md) | このsnapshotを説明するtraP記事の公開直前原稿 |

## Skillをどこまで含めたか

cloneすると、repository-localな`.agents/skills`から96個のSkillが新しいCodex taskへ読み込まれます。Codex Intentを導入すると、公開repo内のSkillは合計97個です。このうちUnityは、root、index、80 moduleを`unity-skills/`の元の階層のまま収録しています。

参照環境で見えていた残り23個は、OpenAIのsystem Skill、bundled／primary-runtime Plugin、Google Drive Pluginです。配布cacheやconnector認証をcopyせず、Codex Appから正規に導入する対象として全名称をlock fileへ残しました。

第三者版の再配布条件を確認できなかった`git-commit-style-gitmoji`と、mutableな外部命令を毎回読む`web-design-guidelines`は、元fileのcopyではありません。同じ役割を持つ新規の公開用互換版と、MITで固定できる参照データを収録しています。詳しくは[`docs/skills-and-plugins.md`](docs/skills-and-plugins.md)と[`docs/skill-provenance.md`](docs/skill-provenance.md)を参照してください。

## 5分で構造を試す

### 1. 自分用のprivate repositoryを作る

GitHubの`Use this template`からrepositoryを作り、visibilityは`Private`を選ぶことを推奨します。

または、このrepositoryをcloneします。

```bash
git clone https://github.com/pikachu0310/codex-agent-ops-public.git
cd codex-agent-ops-public
```

public cloneへ実contextを入れても`.gitignore`の対象になりますが、誤操作を一段減らすため、自分用repositoryはprivateにしてください。

### 2. sampleからcontextを初期化する

Ubuntu-24.04 WSLで実行する場合：

```bash
bash scripts/bootstrap.sh
```

Windows PowerShellで実行する場合：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/bootstrap.ps1
```

既存の`context/ME.md`、`PROJECTS.md`、`CANDIDATES.md`は上書きしません。

### 3. public-safeか検査する

```bash
python3 scripts/check_public.py
```

成功すると、検査したfile数と`ok: true`がJSONで表示されます。

### 4. Codex Appへprojectを追加する

WindowsのCodex Appで`Add new project`を選び、cloneしたfolderを開きます。WSL上のfolderはFile Explorerで`\\wsl$\`から辿れます。

初回はcomposerのpermissionを`Ask for approval`にしてください。full accessは、このsnapshotの再現に必要ありません。

`.agents/skills`はrepository-local Skillなので、別のcopy commandは不要です。clone前から開いていたtaskには追加分が反映されないため、projectを追加した後に新しいtaskを開始してください。

### 5. Codex Intentを導入する

導入計画だけを表示します。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1
```

内容を確認し、Codexのglobal設定を変更してよい場合だけ実行します。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1 -Apply
```

このscriptは`marketplace.json`や`config.toml`を直接編集せず、Codexの正式なPlugin CLIを呼びます。CLIがPlugin commandに未対応なら何も変更せず停止します。

導入後は新しいCodex taskを開始し、`$codex-intent`で受付を初期化します。詳しい流れは[`docs/setup-windows-wsl.md`](docs/setup-windows-wsl.md)を参照してください。

## このsnapshotの基準環境

- Windows 11
- Codex AppのWindows-native agent
- PowerShell terminal
- Ubuntu-24.04 on WSL2
- WSL filesystem上のGit repository
- Git、Python 3、GitHub CLI
- VS Code＋Remote - WSL（`open-in-vscode`を使う場合）

Codex AppはWindows-native agentからWSL repositoryも扱えますが、OpenAI公式資料ではWindows-native agentを使う場合、Windows filesystemの方が信頼性が高いと案内されています。このsnapshotは本人の実運用を優先し、WSL所有repositoryのLinux toolingを必ず`wsl.exe`経由で実行する規則を置いています。

macOSとnative Linuxは概念とfile構造を移植できますが、このreleaseの完全検証対象ではありません。[`docs/portability.md`](docs/portability.md)に差分をまとめています。

## 安全上の既定値

公開sampleは次を採用します。

```toml
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```

本人の実環境がより強い権限を使っていても、それは公開templateの必要条件ではありません。既存の`config.toml`をsampleで置き換えないでください。

## 読む順番

1. [`docs/architecture.md`](docs/architecture.md) — 何を分けたか
2. [`docs/operations.md`](docs/operations.md) — 日常でどう回すか
3. [`docs/setup-windows-wsl.md`](docs/setup-windows-wsl.md) — 導入と初回確認
4. [`docs/skills-and-plugins.md`](docs/skills-and-plugins.md) — SkillとPluginの内訳
5. [`docs/skill-provenance.md`](docs/skill-provenance.md) — 自作、依頼生成、適応、第三者導入の区別
6. [`docs/validation.md`](docs/validation.md) — 何をもって再現できたとするか
7. [`docs/public-private-boundary.md`](docs/public-private-boundary.md) — 公開しなかったもの

## できないこと

- 良いtask分割を自動的に保証すること
- AIが返した画面や体験の品質を、人間の代わりに判断すること
- Codex Appの将来のUIやPlugin仕様との互換性を保証すること
- private contextを安全に公開できる形へ自動変換すること
- Issueへの回答やsnapshotの継続更新を保証すること

このrepositoryが提供するのは、AIへすべてを任せる方法ではありません。AIが調査・実装できる範囲と、人間が確認・決定する範囲を見失わないための置き場所です。

## License

この公開repo向けに作成した文書、script、Plugin、互換Skill、本人依頼で生成したSkillは[MIT License](LICENSE)です。third-party componentには個別のlicenseが適用されます。[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)と[`config/skills.lock.json`](config/skills.lock.json)を確認してください。

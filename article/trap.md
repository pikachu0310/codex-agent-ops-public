# イマドキのADHDドパガキ大学生は、Codex Appをこう酷使している――Intent・Skill・Contextをrepoで管理する

こんにちは、22Bのpikachuです。

2026年8月時点の自己申告では、僕は毎日8時間以上、Codexを中心にAIと開発しています。
Codex Appのタスクを開き、思いつきを投げ、別のタスクの結果を読み、実機で触り、また修正を返す。
この繰り返しが、かなりの割合で日常になりました。

それだけ使った末にたどり着いたのは、ものすごいプロンプトではありません。
**仕事の入口、AIへ見せるContext、繰り返す手順、完了の境界をrepoで管理する**という運用でした。

この運用を個人情報の入ったprivate repoから切り離し、今回公開する[`codex-agent-ops-public`](https://github.com/pikachu0310/codex-agent-ops-public)へまとめました。
Windows 11、Codex App、Ubuntu-24.04 WSL2で試せる形です。
GitHub上ではTemplateとして使えますが、巨大なフレームワークではなく、cloneして三つのContextファイルを作るところから始められるstarter repoです。

タイトルの「ADHDドパガキ」は、ADHD当事者である僕が自分に向けて使っている言い方です。
ADHDの人全般のAI活用法や医療的な助言を示すものではありません。
僕の場合、面白いことへ勢いよく着手できる一方、中断した作業へ戻ることや、増えた結果を回収することに困ってきました。
Codexはその勢いをさらに強くしたので、止め方と戻り方も必要になりました。

<!-- 公開前画像1：Codex Appのタスク一覧と、ピン留めされたIntent受付・成果タスクが同時に見える実画面。privateのプロジェクト名、第三者名、タスクID、通知、アカウント情報はcropまたは不透明maskで除去する。 -->

## 4年弱の試行錯誤で、AIへ渡す仕事が大きくなった

手元で確認できた最古のAI利用記録は、2022年10月のNovelAI画像生成でした。
この記事の基準日である2026年8月31日まで、約3年10か月です。
AIのべりすとの方が先だった記憶もありますが、時期と用途を裏付ける記録がないため、年表の開始点にはしていません。

道具を一つずつ乗り換えたわけではありません。
ChatGPTを使いながらCopilot Chatを試しました。
AIと外部の情報源や操作をつなぐMCPを調べた時期には、CursorとClaude Codeを併用し、Discord経由の運用を挟んでCodex Appへ移りました。
変わったのは、モデル名よりも、AIへ渡せる仕事の範囲でした。

| 時期 | 主な道具 | AIへ渡せた範囲 | 詰まった場所 | 現在へ残ったもの |
| --- | --- | --- | --- | --- |
| 2022年 | NovelAI | 画像を生成して比較する | 出力を楽しむところから先は人間が組み立てる | 生成物と完成品を分ける |
| 2023年 | ChatGPT、GPT-3.5、GPT-4、DALL·E 3 | 質問、短い実装、ゲーム内の画像や文章生成 | 僕がコードとエラーを往復させる | 実行結果まで返す |
| 2024年 | Copilot Chat、GPT-4o | 開いているファイル、呼び出し元、実行結果を含む開発支援 | AIが見えているコンテキストの範囲 | 必要な資料を作業場所へ置く |
| 2025年 | MCP、Cursor、Claude Code、Discord Bot | リポジトリの調査、編集、コマンド実行、commit | 最大7件を並列化すると、僕が結果を追えない | 並列数を確認能力で決める |
| 2026年 | Codex、Codex App、Codex Intent | 調査、実装、検証、文書化を一つの成果として進める | 権限、実機確認、外部反映、本人確認 | Intent、Skill、Context、完了状態を分ける |

AIが担当できる範囲は、順当に広がりました。
同時に、できることが増えるたび、別の場所が詰まりました。

### 200体以上を生成しても、遊ぶケモノがいなくなった

2023年末、冬ハッカソンで[AIを使ったケモノの交配・育成ゲーム](https://pichu.dev/works/ai-kemono-breeding-game/)をチームで作りました。
当時の担当表では、僕はサーバー側の生成APIとプロンプト周りを担当していました。

フィールドに合うコンセプトを決め、DALL·E 3向けの画像プロンプトを作る。
生成した画像をGPT-4 Turbo with Visionへ見せ、特徴、説明、能力値、名前を作る。
交配すれば、二体の親を材料に同じ流れがもう一度動く。

当時の記録では、200体以上のケモノが生成され、作品は優秀賞をもらいました。
かなり嬉しかったです。

その直後、同時に遊ぶ人が増え、フィールド上のケモノが狩り尽くされました。

200体以上作ったのに、遊ぶケモノがいない。

画像も文章も能力値も生成できました。
しかし、みんなが一斉に遊んでも資源が足りるか、生成待ちをどう見せるか、失敗した処理からどう復帰するかは別の設計です。
AIが何かを生成できることと、人が使い続けられるものが完成することは一致しませんでした。

### 7件を並列にしたら、僕の確認が詰まった

2025年には、AIがリポジトリを読み、ファイルを編集し、コマンドを実行できるようになりました。
Claude Codeの初期利用記録には、1時間22分56秒で187行を追加した実行があります。
コードをチャットからエディタへ運ぶ仕事が減り、一回の依頼で進められる距離が伸びました。

そこでDiscordのスレッドごとに作業コピーを分け、2025年8月には最大7件のClaude Codeを並列で動かしました。
待ち時間は減りました。
楽しい。

ところが、どのタスクが終わったのか、変更がどの作業コピーにあるのか、テストが通っただけなのか、僕が実際に触ったのかが分からなくなりました。
自分で実装していた頃は、手を動かした記憶が進捗の記憶にもなります。
AIへ任せた部分には、その記憶がありません。

2026年夏にCodex Appを使い始めると、手元のタスク一覧は177件まで増えました。
これは成果数でも生産性の指標でもなく、当時の一覧を数えた管理上の数字です。
さすがに多い。

AIが同時に働ける数を増やしても、僕が同じ数だけ結果を確認できるようにはなりませんでした。
次のボトルネックは、人間の注意、判断、実機確認。

## 現在は、Codex Appをrepoで支える

2026年8月28日、以前のPersonal Context Hubを整理し直し、現在のprivate `codex-agent-ops`を作りました。
長年使い込んだ完成品というより、4年弱の試行錯誤を、いまのCodex Appに合わせて作り直したばかりの運用です。

リポジトリがAI agentそのものを動かすわけではありません。
Codex Appが持つタスク、プロジェクト、Local、Worktree、ピン留めを表示面として使います。
作業の規則と補助手順はSkillとしてリポジトリへ置き、導入単位が必要なものはPluginへまとめます。

```text
思いつき
  ↓
Intent受付
  ↓
一つの成果を所有するタスク
  ↓
プロジェクト + Local / Worktree
  ↓
AGENTS.md + 必要なContext + Skill
  ↓
調査 → 実装 → 自動検証
  ↓
ピン留めされた結果
  ↓
人間の実機確認・判断・外部反映
```

この形にした理由は、すべてをAIへ覚えさせたいからではありません。
どの情報をいつ読むか、どの操作を止めるか、誰の確認が残っているかを外から見えるようにするためです。

### Intentは、思いつきと実作業を分ける

僕はCodex Appに、ピン留めした「Intent受付」を一つ置いています。
新しい思いつきを送ると、受付は内容を一つの成果へまとめ、適切なプロジェクトを選び、新しいCodexタスクを作ります。
受付自身は調査や実装を始めません。

一つのタスクには、一つのまとまった成果を入れます。
調査、設計、実装、検証、修正は、同じ完成物へ向かう限り同じタスクで続けます。
工程ごとにタスクを分けると、根拠と判断が複数の会話へ散り、最後に僕が統合する仕事が増えるからです。

成果物か所有リポジトリが別なら、そこで初めてタスクを分けます。
この受付をCodex Appの機能へつなぐ小さなPluginが、公開repoに入れた**Codex Intent**です。

この記事も、一つの成果を所有する一つのタスクで進めています。
過去のAI活用史の確認、privacy監査、公開repoの実装、WindowsとWSLでの検証、記事の執筆を工程別のタスクへ分けていません。
GitHubへの公開とtraPへの投稿だけは、外部actionとして直前で止めています。

### Contextは、必要な時だけ読む

役割の違う情報を一つの巨大なプロンプトへ詰めると、古い情報とprivateな情報まで全タスクへ流れます。
現在は役割ごとに置き場所を分けています。

| 情報 | 置き場所 | 読む時 |
| --- | --- | --- |
| 全タスクへ効かせる短い規則 | global `AGENTS.md` | 毎回 |
| リポジトリ固有の実行環境と検証規則 | リポジトリ内の`AGENTS.md` | そのリポジトリで作業する時 |
| 僕の背景や長く効く好み | `context/ME.md` | 結論や進め方が変わる時だけ |
| プロジェクトと実行環境の索引 | `context/PROJECTS.md` | 所有場所を選ぶ時だけ |
| 将来使うかもしれない候補 | `context/CANDIDATES.md` | 僕が採否を確認する時 |

OpenAIの[AGENTS.mdの説明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)どおり、リポジトリ内の指示はrootから現在のdirectoryまで重ねられます。
一方、`ME.md`などはMarkdownファイルにすぎず、自動注入される前提にはしません。
必要な場合だけ読むよう、`AGENTS.md`に読み分けを書きます。

恒久文書は人間が所有します。
AIが便利そうな規則を見つけても、その場で`ME.md`や`AGENTS.md`へ自動採用しません。
候補はいったん`CANDIDATES.md`へ置き、僕が採用するまで効力を持たせません。

### Skillは、繰り返す手順にだけ使う

**Skill**は、特定の仕事で繰り返す手順、判断基準、補助スクリプトをまとめたものです。
文章の推敲、Unity Editorの操作、公開前監査のように、同じ品質基準を何度も使う仕事に向いています。

常に必要な短い規則までSkillへ追い出すと、いつ呼ばれたか分かりにくくなります。
逆に、あらゆる仕事の手順を`AGENTS.md`へ入れると、毎タスクの負荷が増えます。
僕は、常時効かせる規則を`AGENTS.md`へ、必要な時だけ読む作業手順をSkillへ置いています。

公開repoには、再配布条件を確認できた現行Skillと公開用互換版を、`.agents/skills`へ96個収録しました。
Codex Intentを導入すると97個です。
Unity Skillsはrootとindex、80個のmoduleを一つのsuiteとして、そのままの階層で入れています。

参照taskでCodexから見えていたのは、重複を含めて120 entry、119種類でした。
残り23種類はOpenAIのsystem Skill、bundled Plugin、Google Driveなどのcurated Pluginです。
配布cacheやconnector認証はcopyせず、Codex Appから正規に導入するものとして、全名称と観測versionを[`config/skills.lock.json`](https://github.com/pikachu0310/codex-agent-ops-public/blob/v2026.08.31-r1/config/skills.lock.json)へ残しています。

外部repoから入れたGitmoji Skillにはlicense表明を確認できませんでした。
元fileは公開せず、MITのGitmoji dataを使う互換版を書き直しています。
毎回mutableなremote命令を読む`web-design-guidelines`も、固定commitのlocal referenceを読む互換版へ置き換えました。
「使っている」と「そのfileを再配布できる」は同じではありませんでした。

### LocalとWorktree、pinは、増やすためでなく戻るために使う

通常の作業場所は`Local`です。
同じリポジトリで別タスクが編集中か、本人が隔離を求めた場合だけ`Worktree`を使います。
Worktreeを増やすこと自体を並列化の目標にはしません。

Codexが管理するWorktreeは、既定でdetached HEADです。
変更を残すならbranch、commit、またはHandoffで到達可能にする必要があります。
詳しい挙動はOpenAI公式の[Git worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)にまとまっています。

成果タスクは終わってもpinしたまま残します。
僕は一覧から結果を読み、必要なら同じタスクで修正を頼みます。
archiveやpin解除は、本人が確認したあとに自分のタイミングで行います。

<!-- 公開前画像2：この原稿を所有するCodexタスクの実画面。成果、対象repo、実行環境、外部公開前の停止条件、進捗が読める範囲をcropする。privateのタスクID、local absolute path、第三者情報は不透明mask。 -->

## 「完了」を七つの状態へ分ける

AIが「完了しました」と報告しても、その言葉だけでは何も終わっていないことがあります。
現在は、少なくとも次の状態を分けています。

```text
調査済み
  → ローカル実装済み
  → 自動検証済み
  → 実機確認済み
  → commit済み
  → 外部反映済み
  → 本人確認済み
```

すべての成果が七段階を通るわけではありません。
記事なら実機確認より本人の通読が中心で、調査だけならcommitも要りません。
それでも、どこまで機械が確かめ、どこから人間の判断が残っているかは分けます。

公開、送信、削除、購入、merge、release、deployは、ローカルの下書き作成と同じ権限ではありません。
先に計画を承認していても、外部へ反映する直前に、対象、操作、内容をもう一度確認します。

この記事の作業でも、公開repoのファイルをローカルに作ることと、GitHubへpublic repoを作ってpushすることを分けています。
この記事を書いている時点では、後者をまだ実行していません。

## 公開repoは、private正本のmirrorではない

僕の実運用には、個人の背景、privateのプロジェクト、タスク履歴、local path、外部serviceの情報が含まれます。
private repoをそのままpublicへ切り替える案は、現在のtreeだけでなくGitの履歴やauthor情報まで公開対象になるため、採用しませんでした。

今回作ったのは、clean historyから始める一回限りのsanitized snapshotです。

```text
private正本
├─ 個人Context
├─ 実プロジェクトの索引
├─ privateのタスクとservice情報
└─ 公開可能な運用mechanism
             │ ファイルをallowlistで選ぶ
             ▼
public snapshot
├─ 架空のContext sample
├─ 汎用AGENTS.md
├─ user-commissioned Plugin・Skill
├─ reviewed third-party Skill・公開用互換版
├─ visible dependency inventory
├─ installer・validator
└─ この記事
```

private正本とpublic snapshotを自動同期しません。
自動変換にすると、private側へ新しく入った情報をsanitizerが取りこぼす危険があるからです。
公開物を更新する場合は、追加するファイルをもう一度選び、secret、個人path、タスクID、ライセンスをpublic側で検査します。

このrepoは2026年8月31日時点のsnapshotで、継続保守を約束するdistributionではありません。
Issueは受け付けますが、回答や更新を保証しません。
記事からは、同じ内容を指す固定tag[`v2026.08.31-r1`](https://github.com/pikachu0310/codex-agent-ops-public/tree/v2026.08.31-r1)へリンクします。

## Windows 11とWSL2で再現する

完全検証の基準環境は、Windows 11とUbuntu-24.04 WSL2です。
Codex AppではWindows-native agentとPowerShell terminalを使います。
Git repoはWSL filesystemに置き、Bash、Git、PythonなどのLinuxコマンドを`wsl.exe`経由で実行します。

OpenAI公式の[Windows App](https://learn.chatgpt.com/docs/windows/windows-app)では、Windows-native agentを使う場合、Windows filesystemの方が信頼性が高いと案内されています。
それでもWSL所有repoを基準にしたのは、僕の既存プロジェクトとLinux toolingがそこにあるためです。
一般に推奨できる唯一の配置ではなく、このsnapshotで実際に検証した配置です。

### 最短手順

GitHubの`Use this template`から自分用のprivate repoを作るか、Ubuntu側でcloneします。

```bash
git clone https://github.com/pikachu0310/codex-agent-ops-public.git
cd codex-agent-ops-public
bash scripts/bootstrap.sh
python3 scripts/check_public.py
```

`bootstrap.sh`は、個人用の`ME.md`、`PROJECTS.md`、`CANDIDATES.md`が存在しない場合だけサンプルから作ります。
二回目に実行しても既存内容を上書きしません。
実際のContextは`.gitignore`されますが、誤操作を一段減らすため、自分用repoはprivateを推奨します。

次にCodex Appへプロジェクトを追加し、最初はpermissionを`Ask for approval`にします。
公開sampleの既定値は`approval_policy = "on-request"`、`sandbox_mode = "workspace-write"`です。
僕の実環境と同じ強い権限は、この運用を試す条件ではありません。

導入用のスクリプトは、既定では実行予定だけを表示します。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1
```

表示されたrepoとPlugin名を確認し、Codexのglobal設定を変えてよい場合だけ`-Apply`を付けます。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/install-plugin.ps1 -Apply
```

スクリプトは設定ファイルを直接書き換えず、公式のPlugin CLIを呼びます。
導入後は新しいCodexタスクを開始し、`$codex-intent`で受付を初期化します。

詳しい導入、macOSとnative Linuxの差、troubleshooting、検証項目は固定tagの[`README.md`](https://github.com/pikachu0310/codex-agent-ops-public/tree/v2026.08.31-r1#readme)から辿れます。

### 再現できた、と呼ぶ範囲

ファイルをcloneできただけでは、運用を再現できたとは呼びません。
このsnapshotでは、次を成功条件にしました。

- public validatorが必須ファイル、secretらしいpattern、private path、タスクID、local link、third-party hashを検査できる
- BashとPowerShellのbootstrapが三つのContextファイルを作り、二回目に上書きしない
- Codex IntentのPlugin validatorと、収録した97個すべてのSkill validatorが通る
- Codex Appでroot `AGENTS.md`の要点を説明できる
- Intent受付から一つの成果タスクを作り、プロジェクト、LocalまたはWorktree、pinを確認できる
- 本人が明示したときだけ、`open-in-vscode`が人間向け文書をVS Codeで開ける
- 外部actionを頼んだ時、実行直前の確認で止まる

上のうち、ファイルとスクリプトの検査は自動化できます。
タスク作成とpinはCodex AppのUIに依存します。
VS Code表示と実行直前の停止も含め、人間による動作確認（smoke test）が必要です。
macOSとnative Linuxでは概念とファイル構造を移植できますが、今回の完全検証対象には含めていません。

## 測れる正解と、人間が触る体験を分ける

運用をrepoへ書いても、AIへすべてを渡せるわけではありません。

2026年7月、[ISUCON11の再構築環境](https://github.com/pikachu0310/isucon11-ai-agent-2026)でCodexに計測と改善を反復させました。
Codexは成功、失敗、不採用を含む62回の実験を記録し、同じ手順で測ったスコアは1,284から3,072,854まで上がりました。
当時の公式大会順位とは直接比較できませんが、スコア、ログ、プロファイルを返せる環境では、AI自身が次の修正を選べました。

同じ2026年、共同制作した[マスコットに舐められるVRChatワールド](https://pichu.dev/works/mascot-lick-world/)では、僕がワールド制作、演出、ギミック、公開を担当しました。
最初に遊べる形は約3時間で動きましたが、公開できると思えるまでの調整は約1か月続きました。

近すぎると顔が一色の壁になる。
遠すぎると、舐められているというより、舐める姿を外から眺める感じになる。
高さを直すと舌が額や顎を通り、吹き飛ばす処理を直したらプレイヤーがY=-328mへ落ちた。

Codexは原因候補を探し、修正し、コンパイルし、既知の不具合を確認できます。
しかし、顔が近づく瞬間を気持ちよいと感じるかは、僕がVRで触らないと決まりませんでした。

AIへ返せる正解がテスト、スコア、ログなら、検証ループも任せやすい。
正解そのものを作りながら進む体験では、人間が触り、違和感を次に試せる言葉へ変えます。
この違いを「AIに任せるか、人間がやるか」という二択へ潰さず、完了状態の中に残すことが、現在の運用へつながっています。

## 酷使した末の結論は、止め方と戻り方だった

Codex Appは、僕が思いついたものへ最初の手を入れる負荷をかなり下げました。
一方、着手できる本数が増えると、未確認の結果も同じ速さで増えます。
僕の場合、AIは集中力の問題を消すより、没頭の速度まで上げました。

だから、Intentで思いつきと実作業を分ける。
一つの成果を一つのタスクへ置く。
必要なContextだけを読み、繰り返す手順はSkillへ分ける。
結果をpinへ戻し、「完了」のどこまで進んだかを残す。

この運用は、AIを放置して大量に働かせるための司令室ではありません。
中断した僕が戻り、どこから自分で確認すればよいかを見つけるための足場です。

2022年10月から約3年10か月、AIが扱える範囲は画像からコード片、リポジトリ、コマンド、長い成果へ広がりました。
広がるたびに、人間へ残る仕事の形も変わりました。
現時点で僕がrepoに残したかったのは、速く始める技法より、結果を見失わずに終えるための境界です。

公開したsnapshotが、そのまま誰かの正解になるとは思っていません。
まずcloneし、自分が戻れなくなる場所だけを書き換えてみてください。
ContextもSkillも、増やす前に減らせる形で持つくらいが、僕にはちょうどよく効いています。

## 関連リンクと注記

- [codex-agent-ops-publicの固定snapshot](https://github.com/pikachu0310/codex-agent-ops-public/tree/v2026.08.31-r1)
- [AIケモノ生成・交配・育成ゲーム](https://pichu.dev/works/ai-kemono-breeding-game/)
- [マスコットに舐められるVRChatワールド](https://pichu.dev/works/mascot-lick-world/)
- [ISUCON11 AI Agent run 2026](https://github.com/pikachu0310/isucon11-ai-agent-2026)
- [OpenAI公式：Codex App for Windows](https://learn.chatgpt.com/docs/windows/windows-app)
- [OpenAI公式：Skills & Plugins](https://learn.chatgpt.com/docs/skills-and-plugins)
- [OpenAI公式：Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

この記事の方針決定には、Codexのgrill me Skillを使いました。

ADHDに関する記述は筆者個人の経験であり、医療的な助言ではありません。

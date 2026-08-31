# Public / private boundary

## このrepositoryに残したもの

- 一成果・一taskという運用契約
- Intent受付のprotocol
- context routingの構造
- Local／Worktreeの判断基準
- human-owned documentの規則
- 外部actionの確認境界
- 本人依頼で作られたPlugin／Skillと、再配布条件を確認したthird-party Skill
- 架空context、installer、validator
- 利用Skill／Pluginの名前と来歴
- 公開可能な記事原稿と画像

## 架空sampleへ置き換えたもの

- 本人の経歴、生活、健康、金銭、学業
- 実際の作業上の好みのうち、個人を特定しうるもの
- private project名とrouting
- Windows／WSLの実user path
- private task title、thread ID、内部URL
- 第三者の氏名、発言、所属
- Unity Skillsがlocal install時に生成したagent identifierとinstall timestamp

## 一切copyしないもの

- token、password、private key、OAuth secret
- 生メール、message export、外部serviceのprivate dataset
- Codex Appの内部database、cache、log
- OpenAIが管理するsystem／Plugin cache
- liveな`config.toml`
- MCP serverのcredentialやdevice ID
- private repositoryのGit history
- 加工前のscreenshot

## なぜ自動sanitizerを使わないか

credential scannerは、既知のtoken形式を見つけるのには役立ちます。しかし、private project名、本人しか意味を知らないtask title、第三者との関係、記事に不要な健康情報までは判定できません。

そのため、private treeを全文copyしてdenylistで削るのではなく、public側に必要なfileだけを新しく書くallowlist方式を採用しています。

## screenshotの境界

実画面は、運用が実在する証拠として記事へ使います。ただし、次はcropまたは不透明なmaskで除去します。

- credentialと認証情報
- 非公開URLとaccount ID
- 第三者を特定できる情報
- private task ID、project名、local path
- 無関係なsidebar、通知、recent files

blurは安全措置として扱いません。公開しても問題ない情報の見栄え調整にだけ使います。

## private正本との関係

public snapshotは更新の正本ではありません。記事公開時点で固定し、private正本から自動同期しません。

将来public snapshotを更新する場合も、private historyのmergeやmirror pushは行わず、公開可能な差分を新しいcommitとして手作業で再構成します。

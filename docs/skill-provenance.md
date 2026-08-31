# Skill provenance

「自分が作ったSkill」を、手書き、本人依頼の生成、既存知見の統合、外部導入まで一括りにすると、公開時の説明とlicense判断を誤ります。

ここでは、Codex taskの作成・導入履歴、local file hash、固定したupstreamを照合し、次の5件を分類します。private task IDや内部URLは公開しません。

## 結論

| Skill | 確認できた来歴 | 公開repoでの扱い |
| --- | --- | --- |
| `frontend-ui-engineering` | third-partyのexact install | MITの固定元を明記して収録 |
| `git-commit-style-gitmoji` | third-partyのexact install | 元fileは非収録。新規の互換版へ置換 |
| `iterate-to-evidence` | 本人依頼でCodexが新規生成 | user-commissioned outputとして収録 |
| `prepare-release-candidate` | 本人依頼でCodexが新規生成 | user-commissioned outputとして収録 |
| `research-and-align` | 本人依頼でCodexが複数の公開workflowを薄く統合 | user-commissioned adaptationとして収録 |

厳密な「本人が一字ずつ手書きした」という意味では、5件ともその証拠は確認できませんでした。一方で、後半3件は誰かのSkillをそのままinstallしたものでもありません。

## frontend-ui-engineering

- 2026年8月21日、Skill installerで`addyosmani/agent-skills`から導入
- install時commit: `91d4d07522de9577caf5d213e5bf1acc38fa3df2`
- local `SKILL.md`のSHA-256が、そのcommitのfileと一致
- upstream license: MIT

したがって、これは本人作成ではなくthird-party Skillです。公開copyにはupstreamのMIT Licenseと、Skillが参照する共有accessibility checklistを含めました。

Source: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/91d4d07522de9577caf5d213e5bf1acc38fa3df2/skills/frontend-ui-engineering)

## git-commit-style-gitmoji

- 2026年8月26日、`leftonbo/leftonbo.com`から導入
- install時commit: `56a242f6a6cf5da39fb856a897c72c32bb1dfd6b`
- localの本文とreference hashが、そのcommitのfileと一致
- 導入元repositoryにlicense表明を確認できず

これもthird-partyのexact installで、本人作成ではありません。公開可能なrepoだから再配布可能とは限らないため、元fileはvendorしていません。

代わりに、この公開repo向けの互換Skillを新規に書き、[Gitmoji公式repository](https://github.com/carloscuesta/gitmoji/tree/ab9f75032c7a97a18f8929e03c4fb1d405bef1ec)のMIT-licensed dataを固定して利用します。名前と用途は同じですが、private環境の元fileとは別物です。

Installed source: [leftonbo/leftonbo.com](https://github.com/leftonbo/leftonbo.com/tree/56a242f6a6cf5da39fb856a897c72c32bb1dfd6b/.agents/skills/git-commit-style-gitmoji)

## iterate-to-evidence

2026年8月2日、本人が繰り返していた「実画面を見て改善し、もう一度確かめる」依頼を再利用可能にするため、Codexが新規作成しました。

作成taskでは、最近のtask群と本人の依頼文を抽出し、subjectiveな品質要求をacceptance matrix、観察、変更、再観察へ落とすworkflowとしてまとめています。外部Skill installerから取得した履歴はありません。

分類はuser-commissioned originalです。本人の手書きとは表現せず、「本人の反復パターンを基にCodexが生成したSkill」と説明します。

## prepare-release-candidate

`iterate-to-evidence`と同じ2026年8月2日の作成taskで、公開前監査を独立したworkflowとしてCodexが新規作成しました。

P0–P3、GO／CONDITIONAL GO／NO-GO、external actionを別権限にする境界は、本人の過去のrelease前依頼から抽出されています。外部repositoryからのexact installではありません。

分類はuser-commissioned originalです。これも本人の手書きではなく、本人向けに生成されたoutputです。

## research-and-align

2026年8月27日のCodex環境整理で、複数の公開Skillを丸ごと導入せず、必要な考えを一つへ統合する方針で作成されました。

設計上の参照元は次です。

- OpenAI Codex best practices: 一成果を一taskで扱う、durableなrepository guidance、Worktree
- [ECC `search-first`](https://github.com/affaan-m/ecc): 既存解を先に探す
- [COMPASS `task-clarifier`](https://github.com/dongshuyan/compass-skills): 結果を変える質問だけを明示する
- [Superpowers `brainstorming`](https://github.com/obra/superpowers): 創造的な実装前に方向を合わせる

local版はmandatory subagent、設計書・commitの強制、全依頼への網羅的質問、profileの自動更新を採用していません。参照元の寄せ集めではなく、本人の運用境界に合わせた薄い再構成です。

分類はuser-commissioned adaptationです。「本人だけの完全な原案」とも「third-party Skillのそのまま導入」とも表現しません。

## 公開上の言い分け

記事とREADMEでは、次の語を使います。

- `third-party install`: 外部fileとhashが一致するもの
- `user-commissioned output`: 本人の依頼でCodexが新規生成したもの
- `user-commissioned adaptation`: 既存の公開知見を本人の運用向けに再構成したもの
- `public compatibility Skill`: 再配布境界や再現性のため、公開repo向けに新規実装した代替物

「自作」は、誰が文章を書いたかと、誰のために設計されたかを区別できないため、この来歴説明では使いません。

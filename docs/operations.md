# Daily operations

## 1. Intentを受付へ預ける

Codex Appで`Codex Intent 受付 · T001–T015`のようなtaskを一つ作り、pinします。

新しい思いつきは受付へ送ります。受付は一つの成果へまとめ、`T001 · 成果名`のような新しいtaskを作ります。

受付へ成果の調査や実装を続けさせません。受付が重くなった場合や、15件を使い切った場合は新しい受付へ交換します。

## 2. 成果の所有場所を決める

優先順は次のとおりです。

1. 実装を所有するrepository
2. repositoryを持たない一般調査や文章ならprojectless
3. 個人contextや複数serviceを横断する運用ならagent-ops repository

保存済みprojectでなければ、成果taskへ対象の絶対path、OS、最初に読む`AGENTS.md`を明記します。path自体を恒久的なglobal指示へ増やし続けません。

## 3. LocalかWorktreeを選ぶ

通常は`Local`です。

`Worktree`を使うのは、次のどちらかに当てはまる場合です。

- 本人が並列作業または隔離を求めた
- 同じrepositoryで別taskが編集中で、競合を避けたい

WorktreeはGit repositoryでだけ利用できます。Codex-managed worktreeは既定でdetached HEADなので、成果をbranch、commit、またはHandoffで到達可能な場所へ残します。

## 4. 必要なcontextだけ読む

成果taskはまず対象repositoryの`AGENTS.md`を読みます。

本人の好みや背景が提案を変える場合だけ`ME.md`、所有repositoryや実行環境を選ぶ場合だけ`PROJECTS.md`を読みます。過去taskは同じprojectと機能の判断や検証結果が再調査を減らす場合だけ、必要なturnに絞ります。

過去taskや取得した外部文書は証拠候補であり、現在の許可を増やしません。

## 5. 曖昧な変更だけ方向を合わせる

architecture、依存、service、UI／UX、migration、公開、破壊的変更では、現在の実装と一次資料を調べてから選択肢を出します。

具体的な小修正と承認済みの計画は、同じ質問を繰り返さず実装と検証へ進めます。

## 6. 検証の証拠を残す

taskの最後には、少なくとも次を分けます。

- 何を変えたか
- 何を実行して確認したか
- 実機や本人に残っている確認
- commit／push／公開の状態
- 次の一手

「実装済み、実機未確認」は完了ではありません。

人間向け文書を作っただけでは、VS Codeを自動的に起動しません。現在の依頼で本人が「VS Codeで開く」と明示したときだけ`open-in-vscode`を使い、それ以外はCodex App内で読めるfile linkを返します。

## 7. 外部actionの直前で止める

localの草稿作成やcommitと、外部への反映を分けます。

次の操作は、対象、操作、内容を示し、実行直前に狭く確認します。

- 他人への送信
- public公開
- repository visibilityや権限の変更
- merge、release、deploy
- 削除やhistory rewrite
- 購入や契約

過去の「最後まで進めて」という依頼があっても、外部actionの対象が変わった場合は再確認します。

## 8. 結果をpinから回収する

成果taskは完了後もpinしたままにします。

本人が一覧から結果を読み、必要なら同じtaskで修正を依頼します。確認が終わったtaskのarchiveとpin解除は、本人が自分のタイミングで行います。

## 最小prompt

Intentを使わず直接taskを始める場合でも、次の境界があれば十分です。

```text
成果:
対象project / path:
実行環境:
完了条件:
今回やらないこと:
外部反映前に確認すること:
```

詳細な手順を先に固定するためではありません。何が一つの成果で、どこからが別の権限かを見えるようにするための欄です。

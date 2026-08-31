# Security policy

このrepositoryは、個人用のprivate運用を公開可能な形に置き換えたsnapshotです。

継続的な保守や応答期限は保証しません。

## 報告してほしい内容

公開ファイルにcredential、個人情報、非公開URL、privateな識別子が含まれている場合は、値をIssue本文へ転載せず、GitHubのprivate vulnerability reportを使ってください。

再現手順の誤りや通常の不具合はIssueで報告できます。

## 安全上の前提

- このrepositoryへcredentialを保存しないでください。
- `context/`へ実データを作成した後は、public repositoryへpushしないでください。
- sampleのCodex設定は安全側の例です。approvalやsandboxを緩める場合は、影響を理解してから変更してください。
- Skillは命令文と実行可能scriptを含みます。出典、hash、要求permissionを確認し、更新を自動適用しないでください。
- Unity SkillsはlocalhostのEditor serverを操作します。mode、surface profile、dry-run、対象projectを確認してからwrite operationを許可してください。
- 外部への送信、公開、削除、購入、deployなどは、実行直前に人間が対象と操作を確認してください。

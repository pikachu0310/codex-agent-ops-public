# Architecture

このsnapshotは、Codexの実行能力を増やすruntimeではありません。

Codex Appがすでに持つtask、project、Local／Worktree、pin、Git、Skill、Pluginを使い、仕事の入口、文脈、権限、完了状態を揃える運用層です。

## 設計の中心

```mermaid
flowchart TB
    subgraph human[人間が所有するもの]
      M[ME / PROJECTS]
      D[公開・体験・優先順位の判断]
    end
    subgraph app[Codex Appが持つもの]
      I[Intent受付task]
      T[成果task]
      P[project / Local / Worktree]
      L[pinされた結果一覧]
    end
    subgraph repo[repositoryが持つもの]
      A[AGENTS.md]
      S[Skills / Plugin]
      V[tests / validator]
    end

    I --> T --> P
    P --> A
    P --> S
    M -. 必要時だけ .-> T
    A --> V --> L --> D
```

### 一成果・一task

同じ完成物へ向かう調査、比較、設計、実装、検証、修正を一つのtaskで続けます。

作業工程ごとにtaskを分けると、判断と根拠が複数の会話へ散り、本人が最後に統合する必要があります。分割するのは、成果物か所有projectが独立している場合だけです。

### 受付は薄くする

Codex Intentは、本人の入力を解釈して成果taskを作ります。受付自身は調査、実装、進捗監視を行いません。

独自のtask databaseやschedulerを足さず、Codex Appのtask履歴とpinを表示面として使います。

### contextは必要時に読む

毎回渡す規則、repository固有の規則、本人の背景、project索引を分けます。

| 種類 | 置き場所 | 読む条件 |
| --- | --- | --- |
| 全体の短い作業規則 | global `AGENTS.md` | 全task |
| repository固有規則 | rootから作業場所までの`AGENTS.md` | そのrepositoryで作業するとき |
| 本人の長く効く好み | `context/ME.md` | 結論や進め方を変えるとき |
| project索引 | `context/PROJECTS.md` | 作業場所や実行環境を選ぶとき |
| 未採用候補 | `context/CANDIDATES.md` | 本人がreviewするとき |

Codexはrootから現在directoryまで`AGENTS.md`を読み、近い場所の指示を後から重ねます。context文書は通常のMarkdownであり、自動注入される前提にはしません。

### 恒久文書は人間が所有する

AIが便利な規則を見つけても、正本へ自動採用しません。

将来も使えそうな内容は`CANDIDATES.md`へ置けますが、本人が採用するまで効力を持ちません。これにより、一回限りの事情や誤推論が永続的な命令になることを防ぎます。

### 完了を分解する

この運用では「完了」を一語にしません。

```text
調査済み
  → local実装済み
  → 自動検証済み
  → 実機確認済み
  → commit済み
  → 外部反映済み
  → 本人確認済み
```

成果によって不要な段階はあります。それでも、どこまで確認したかと、誰の判断が残っているかは分けます。

## public snapshotとprivate正本

このrepositoryはprivate正本からの機械的mirrorではありません。

```text
private正本
├─ 個人context
├─ 実project routing
├─ private taskや外部serviceの情報
└─ 公開可能な運用mechanism
             │ allowlistで再構成
             ▼
public snapshot
├─ 架空context
├─ 汎用AGENTS.md
├─ user-commissioned Plugin / Skill
├─ reviewed third-party Skill / compatibility Skill
├─ complete visible dependency inventory
└─ installer / validator / article
```

privateからpublicへの自動同期は行いません。公開物へ追加するfileは、その都度allowlistで選び、public側でsecret、path、task ID、licenseを検査します。

## 意図的に持たないもの

- 独自agent runtime
- task状態database
- 自動archiveやpin解除
- private dataの自動sanitizer
- 人間の体験判断を代替するscore
- 全projectを一つのrepositoryへ集める仕組み

仕組みが少ないことは制約でもありますが、壊れたときにCodex AppとGitの標準機能へ戻れることを優先しています。

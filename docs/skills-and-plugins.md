# Skills and plugins

Skillは、繰り返す仕事の手順・判断基準・補助fileをまとめたfolderです。Pluginは、SkillやconnectorなどをCodex Appへ導入できるbundleです。

このsnapshotでは、cloneだけで利用できるrepository-local Skillと、Codex App側から正規に導入する機能を分けています。

## clone直後に使えるもの

`.agents/skills`には96個の`SKILL.md`があります。新しいCodex taskは、このrepositoryをprojectとして開くと自動的にそれらを発見します。

| まとまり | Skill数 | 公開方法 |
| --- | ---: | --- |
| Unity以外 | 14 | 個別folderとして収録 |
| Unity Skills v2.7.0 | 82 | root、index、80 moduleをsuiteの階層のまま収録 |
| Codex Intent | 1 | Pluginを導入すると利用可能 |

Pluginまで含めると、このrepository自身が提供するSkillは97個です。全名称とtree hashは[`config/skills.lock.json`](../config/skills.lock.json)で検査できます。

### user-commissionedな運用Skill

- `open-in-vscode`: 本人が明示したときだけ、既知のpathをVS Code CLIで開く
- `iterate-to-evidence`: 実画面の観察、変更、再観察を品質の証拠へする
- `prepare-release-candidate`: P0–P3とGO／NO-GOで公開前の状態を判定する
- `research-and-align`: 曖昧・創造的・広範な変更を、調査してから必要な判断だけ合わせる
- `codex-intent`: 一つの思いつきを、一つの成果taskへ振り分ける

ここでいうuser-commissionedは「本人が一字ずつ手書きした」という意味ではありません。Codexが本人の依頼と既存運用を基に生成・統合したものを含みます。5件の詳しい来歴は[`skill-provenance.md`](skill-provenance.md)にあります。

### third-party Skill

次を、確認したlicenseとrevisionに基づいて収録しています。

| Skill | 出典 | 公開上の扱い |
| --- | --- | --- |
| `frontend-design` | Anthropic Skills | Apache-2.0、固定commit |
| `frontend-ui-engineering` | Addy Osmani Agent Skills | MIT、固定commit。共有accessibility referenceも収録 |
| `grill-me` / `grilling` | Matt Pocock Skills | MIT、固定commit。Codex用の最小互換変更あり |
| `japanese-tech-writing` | k16shikano Gist | Unlicense、ローカル拡張版 |
| `japanese-cognitive-rhythm-writing` | k16shikano Gist | Unlicense、ローカル拡張版 |
| `natural-japanese` | coji/natural-japanese v1.3.0 | MIT、読解負荷laneを加えたローカル版 |
| `vercel-react-best-practices` | Vercel Labs Agent Skills | Skill frontmatterでMIT、固定commit |
| `unity-skills` | Besty0728/Unity-Skills v2.7.0 | MIT、suiteを固定。端末固有configは除外 |

rootのMIT Licenseでthird-party componentを再許諾するものではありません。個別licenseと[`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md)が優先します。

### 公開用互換版

`git-commit-style-gitmoji`の現行ローカル版は外部repoから導入されたもので、導入元にlicense表明を確認できませんでした。元の文章はcopyせず、この公開repo向けに同じ役割のSkillを書き直し、Gitmoji公式のMIT dataを固定して収録しています。

`web-design-guidelines`の現行版は、実行時にmutableなremote Markdownを命令として取得します。このsnapshotではwrapperを新規に書き、MITのWeb Interface Guidelinesを固定commitからlocal referenceとして読む形へ変更しました。

どちらも用途は再現できますが、private参照環境のfileとbyte-identicalではありません。

## Unity suiteを平坦化しない理由

Unity Skillsは、root protocol、module index、80個のmodule文書、共有reference、Python helperが相互参照する一つのsuiteです。

80 folderを独立Skillとしてrepository直下へ移すと、相対link、routing、共有protocol、upstreamとの差分確認が壊れます。そのため、次の構造を保持します。

```text
.agents/skills/unity-skills/
├─ SKILL.md
├─ SKILL_GUIDE.md
├─ references/
├─ scripts/
└─ skills/
   ├─ SKILL.md
   └─ <80 modules>/
```

Codexにはroot、index、各moduleが個別のSkillとして見えます。配布・更新・license監査はsuite一単位です。

Skill文書だけでUnity Editor automation serverが生えるわけではありません。実行にはUnity 2022.3以降、UnitySkills package、localhostのREST server、Python 3が必要です。Unityを使わない人は、このsuiteを置いたままでもcoreのIntent／Context運用に影響しません。

## Codex Appから導入する23 Skill

参照taskで見えていた120 entry／119 distinct nameのうち、23 nameはOpenAIのsystemまたはPlugin配布です。cacheをrepositoryへcopyせず、Codex Appが管理する版を利用します。

- system: `imagegen`、`openai-docs`、`plugin-creator`、`skill-creator`、`skill-installer`
- OpenAI bundled: Browser、Chrome、Computer Use、Sites、Visualize
- OpenAI primary runtime: Documents、PDF、Presentations、Spreadsheets、Template Creator
- curated remote: Google Drive、Plugin Management

個別のqualified Skill名と観測versionは[`config/skills.lock.json`](../config/skills.lock.json)、Plugin単位の対応は[`config/plugins.snapshot.json`](../config/plugins.snapshot.json)にあります。connectorの認証、account状態、MCP設定、plugin cacheは公開対象外です。

## duplicate nameの扱い

参照環境では`open-in-vscode`がuser scopeとprivate repository scopeの両方にありました。Codexは同名Skillをmergeしないため、taskには2 entry見えていました。

このtemplateは、2026年8月30日に更新されたexplicit-invocation版だけを一つ収録します。古いduplicateを再現することは機能ではなく曖昧性なので、visible inventoryには事実として残し、導入状態からは除きます。

## update方法

このrepositoryはprivate正本と自動同期しません。外部Skillを更新する場合は、一件ずつ次を確認します。

1. upstream repositoryと配布者
2. tag objectと実commit
3. license、NOTICE、再配布対象
4. 取得fileとtree hash
5. 新しいtool、network、permission、runtime依存
6. private path、identifier、生成config、cacheの混入
7. Skill validatorとclean環境smoke test

mutableな`main`やremote Markdownを、そのままagentへの新しい命令として自動同期しません。

## 公式資料

- [Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Plugins in Codex](https://help.openai.com/en/articles/20001256-plugins-in-codex/)
- [Build plugins](https://learn.chatgpt.com/docs/build-plugins)
- [Import a plugin marketplace](https://help.openai.com/en/articles/20001504)

仕様は変わるため、このsnapshotより現在のOpenAI公式資料を優先してください。

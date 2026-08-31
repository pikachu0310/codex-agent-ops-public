# Third-party notices

このrepositoryのroot licenseはMITです。別のlicenseが明示されたthird-party componentには、そのcomponentのlicenseが優先して適用されます。

固定revision、tree hash、変更点は[`config/skills.lock.json`](config/skills.lock.json)に記録しています。

## Anthropic frontend-design

Path: `.agents/skills/frontend-design`

Source: [anthropics/skills](https://github.com/anthropics/skills/tree/3b3fad96af16a10759d930941b4520ba0c40edae/skills/frontend-design)

License: Apache License 2.0。component内の`LICENSE.txt`を参照してください。

## Addy Osmani frontend-ui-engineering

Paths:

- `.agents/skills/frontend-ui-engineering`
- `.agents/references/accessibility-checklist.md`

Source: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/91d4d07522de9577caf5d213e5bf1acc38fa3df2)

Copyright (c) 2025 Addy Osmani。MIT Licenseです。component内の`LICENSE`を参照してください。

## Matt Pocock grill-me / grilling

Paths:

- `.agents/skills/grill-me`
- `.agents/skills/grilling`

Source: [mattpocock/skills](https://github.com/mattpocock/skills/tree/6654f6b60cd9d5be8b54c6fafe44346dabeb3b76/skills/productivity)

Copyright (c) 2026 Matt Pocock。MIT Licenseです。各component内の`LICENSE`を参照してください。

`grill-me`では、Codex validatorが扱わないClaude固有frontmatterを除去しました。`grilling`にはCodex App向けの`agents/openai.yaml`を加えています。

## k16shikano Japanese writing Skills

Paths:

- `.agents/skills/japanese-tech-writing`
- `.agents/skills/japanese-cognitive-rhythm-writing`

Sources:

- [日本語技術文書の文章規範](https://gist.github.com/k16shikano/fd287c3133457c4fd8f5601d34aa817d)
- [日本語文章の認知的リズム設計](https://gist.github.com/k16shikano/eb2929f13ed19c97188393d297be8432)

Author: k16shikano。Unlicenseです。各component内の`LICENSE.txt`を参照してください。収録版はreference environmentで拡張されたlocal snapshotです。

## coji natural-japanese

Path: `.agents/skills/natural-japanese`

Source: [coji/natural-japanese v1.3.0](https://github.com/coji/natural-japanese/tree/v1.3.0/skills/natural-japanese)

Copyright (c) 2026 coji。MIT Licenseです。component内の`LICENSE`を参照してください。

収録版はv1.3.0を基に、読解負荷を自然度scoreと分けて指摘するlocal laneを追加しています。変更fileはlock fileに列挙しています。

## Vercel React Best Practices

Path: `.agents/skills/react-best-practices`

Source: [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/react-best-practices)

`SKILL.md` frontmatterでMITと表明されています。収録時に、compiled guide内の3 linkをbundled `rules/` directoryへ向けて修正しました。

## Unity Skills

Path: `.agents/skills/unity-skills`

Source: [Besty0728/Unity-Skills v2.7.0](https://github.com/Besty0728/Unity-Skills/tree/v2.7.0/SkillsForUnity/unity-skills~)

Copyright (c) 2026 Besty0728。Copyright (c) 2025 CoplayDev。MIT Licenseです。component内の`LICENSE`を参照してください。

upstream suiteのMarkdownとPython helperだけを収録しています。local installが生成した`agent_config.json`、agent identifier、install timestamp、Python cacheは含めません。公開treeでは、machine-specificな絶対linkを相対linkへ直し、linkとして誤解される表記をplain textへ直しました。Codex validatorが受理しない`compatibility` frontmatterは、同じ要件を保ったまま本文へ移しました。

## Gitmoji reference data

Path: `.agents/skills/git-commit-style-gitmoji/references/gitmojis.json`

Source: [carloscuesta/gitmoji](https://github.com/carloscuesta/gitmoji/tree/ab9f75032c7a97a18f8929e03c4fb1d405bef1ec)

Copyright (c) 2016–2022 Carlos Cuesta。MIT Licenseです。component内の`LICENSE`を参照してください。

`SKILL.md`自体はこの公開repo向けの新規互換実装です。license表明を確認できなかった`leftonbo/leftonbo.com`版の文章とreferenceはcopyしていません。

## Vercel Web Interface Guidelines

Path: `.agents/skills/web-design-guidelines/references/web-interface-guidelines.md`

Source: [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines/tree/e3d624baaf29dc1fc645aff3e38f03e564d2d6b1)

Copyright (c) 2025 Vercel Labs。MIT Licenseです。component内の`LICENSE`を参照してください。

`SKILL.md`はこの公開repo向けの新規互換実装です。通常実行時にmutableなremote instructionsを取得せず、固定したlocal snapshotを読みます。

## 設計上参照したがcopyしていないもの

`research-and-align`は、OpenAI Codexの公開best practices、ECC `search-first`、COMPASS `task-clarifier`、Superpowers `brainstorming`の考え方を選択的に参照しています。元Skill本文をrepositoryへcopyしていません。詳しいlineageは[`docs/skill-provenance.md`](docs/skill-provenance.md)とcomponent内の`references/design-lineage.md`にあります。

## OpenAIおよびconnector Plugin

OpenAI system Skill、bundled Plugin、primary-runtime Plugin、curated remote Pluginのcacheは、このrepositoryへ複製していません。

名前と観測versionだけを`config/skills.lock.json`と`config/plugins.snapshot.json`へ記録しています。Codex Appから各提供元の条件とpermissionを確認して導入してください。

このnoticeは法的助言ではありません。snapshotを更新するときは、取得時点のupstream、license、NOTICE、permissionを再確認してください。

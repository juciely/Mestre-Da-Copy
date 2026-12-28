<p align="center"><img src="assets/banner.svg" alt="Copywriting Master: 16 copywriting skills for Claude Code" width="100%"></p>

# Copywriting Master: copywriting skills for Claude Code

[![validate](https://github.com/juciely/Mestre-Da-Copy/actions/workflows/validate.yml/badge.svg)](https://github.com/juciely/Mestre-Da-Copy/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-3.0.0-informational)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-e8a33d)](#installation)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **Give Claude a brief and get copy you can publish: ads, social posts, video scripts, emails, landing pages and SEO articles, checked against your brand voice and your facts.**

Copywriting Master is a free, open-source Claude Code plugin with 16 copywriting and content marketing skills. Save your brand context once, then ask for each piece without explaining your audience, offer and tone again.

```text
/plugin install copywriting-master --marketplace juciely/Mestre-Da-Copy
```

## Why use it

- **Your facts stay your facts.** The rules tell Claude not to invent prices, testimonials, results or urgency.
- **Built for real formats.** 15 writing profiles cover ads, email, landing pages, social, video, SEO, Reddit and sales.
- **Review before publishing.** A rejection gate catches clichés, unsupported claims and weak calls to action.
- **Easy to inspect.** Plain Markdown and JSON, no hooks, no MCP servers, nothing runs on install. See [Security](SECURITY.md).

Formerly published as Mestre da Copy (Portuguese). Copy is delivered in the language of your request.

## Who it is for

Writers, freelancers, creators, marketing teams, founders and agencies who produce content regularly, manage brands, need consistency across formats or want their feedback to stick between sessions. It does not guarantee conversion, virality, ranking or revenue, and it does not replace human review.

## Installation

In Claude Code 2.1.275 or later:

```text
/plugin install copywriting-master --marketplace juciely/Mestre-Da-Copy
```

In earlier versions:

```text
/plugin marketplace add juciely/Mestre-Da-Copy
/plugin install copywriting-master@copywriting-master
```

Manual installation:

```bash
git clone https://github.com/juciely/Mestre-Da-Copy.git
cd Mestre-Da-Copy
claude --plugin-dir .
```

On Claude web, zip the `skills/copywriting-master` folder (keeping all its files together) and upload it as a skill. Slash commands and agents are Claude Code features.

### Claude desktop app

<p align="center"><img src="assets/claude-code-desktop-install.gif" alt="Six steps: copy the repository link on GitHub, add it as a plugin marketplace in Claude, install the plugin in the Code tab and run a skill" width="100%"></p>

1. On this page, select **Code** and copy the HTTPS link.
2. In the Claude desktop app, open **Customize > Plugins**.
3. Select **Add > Add marketplace > Add from a repository**, paste the link and confirm.
4. In the **Code** tab, start a local session, select **+** next to the prompt box, choose **Add plugins** and install `copywriting-master`.
5. Type `/` and pick a skill, such as `/copywriting-master:social`.
6. Describe what you need and send.

The animation shows simplified mockups with an illustrative reply. Menu names may differ between app versions.

## Quick start

```text
/copywriting-master:brand-setup
My brand sells business organization consulting.
Audience: small business owners.
Voice: direct, strategic, warm, no jargon.
Do not invent prices or results.
```

```text
/copywriting-master:social
Write a 6-slide Instagram carousel about content planning, with a caption and one CTA.
```

```text
/copywriting-master:review
Review the previous copy. Remove vague phrasing and unsupported claims.
```

## Commands

| Command | Use it for |
|---|---|
| `/copywriting-master:ads` | Ad copywriting for Meta and Google Ads |
| `/copywriting-master:blog` | Blog posts, news and guides |
| `/copywriting-master:brand-setup` | Brand voice and audience setup |
| `/copywriting-master:campaign` | Marketing campaigns and content calendar |
| `/copywriting-master:copy` | Commercial copywriting, offers and positioning |
| `/copywriting-master:email` | Email marketing copywriting |
| `/copywriting-master:landing` | Landing page and sales page copy |
| `/copywriting-master:learn` | Learn writing rules from feedback |
| `/copywriting-master:reddit` | Reddit and community replies |
| `/copywriting-master:review` | Copy editing, review and audit |
| `/copywriting-master:sales` | Sales messages, outreach and objection handling |
| `/copywriting-master:seo` | SEO content audit and keyword research |
| `/copywriting-master:social` | Social media posts, carousels and Stories |
| `/copywriting-master:team-plan` | Editorial planning with agents |
| `/copywriting-master:video` | Short video scripts for Reels, Shorts and TikTok |
| `/copywriting-master:copywriting-master` | Core: hybrid tasks and profile selection |

## Brand memory

```text
writing-context/
├── voice.md          # tone, vocabulary, rhythm, examples
├── anti-patterns.md  # mistakes to avoid and alternatives
├── product.md        # facts, terms, limits and proof
├── audience.md       # audience, needs and positioning
├── sources.md        # real sources and links
└── examples.md       # authorized, approved examples
```

These files are read on demand. Keep separate folders for separate brands, use `learn` to record rules from feedback, and never publish this folder with client data.

## How it works

```mermaid
flowchart TD
  A[Brief and brand files] --> B[Profile and module selection]
  B --> C[Strategist: intent, audience, plan]
  C --> D[Researcher: facts and gaps]
  D --> E[Writer: copy and structure]
  E --> F[Reviewer: facts, voice, rejection gate]
  F --> G[Final text and separate open items]
```

Simple tasks run without separate agents. The core loads only the modules each profile needs, across eight groups: voice, copywriting, psychology, strategy, SEO, formats, research and quality.

## Validation and limits

```bash
python tests/validate.py
```

The script runs static and lexical checks only. The 20 behavioral cases in `tests/editorial-fixtures.json` have not all been run, and output quality in each language has not been systematically tested.

## FAQ

**Is it free?** The plugin is free under the MIT license. Using Claude Code depends on your Anthropic plan or account.

**Does it write in languages other than English?** The skills tell Claude to write in the language of your request.

**Does it publish or generate images and video?** No. It writes copy, scripts and creative direction.

## Author

Created by Juciely Soares de Souza (Maju), [Maju Mídia](https://majumarketing.com.br).

## Contributing

Issues and pull requests are welcome. Start with [CONTRIBUTING](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). If the plugin helps you, a star makes it easier for other people to find.

## License

[MIT](LICENSE)

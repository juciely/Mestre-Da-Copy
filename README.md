**[English](README.md)** · [Português](README.pt-BR.md) · [Español](README.es.md)

# Mestre da Copy: copywriting skills for Claude Code

> **Mestre da Copy is a free, open-source (MIT) Claude Code plugin with 16 copywriting and content marketing skills.** Plan, write, review and adapt ads, social posts, carousels, short video scripts, emails, landing pages and SEO articles with brand voice, evidence and quality criteria.

The knowledge modules are written in Brazilian Portuguese. Claude reads them and is instructed to deliver the copy in the language of your request.

## Included copywriting skills

| Skill | What it does |
|---|---|
| `copy` | Commercial copy, offers and positioning |
| `ads` | Meta Ads and Google Ads creatives |
| `landing` | Landing pages and sales pages |
| `email` | Email marketing |
| `sales` | Sales messages, outreach and objections |
| `social` | Posts, carousels and Stories |
| `video` | Reels, Shorts and TikTok scripts |
| `blog` | Blog posts and guides |
| `seo` | Keyword research and SEO audit |
| `reddit` | Reddit and community replies |
| `campaign` | Campaigns and editorial calendar |
| `team-plan` | Editorial planning with agents |
| `brand-setup` | Brand voice, audience and offer setup |
| `review` | Editorial review before publishing |
| `learn` | Save writing rules from feedback |
| `mestre-da-copy` | Core: hybrid tasks and profile selection |

## Installation

In Claude Code 2.1.275 or later:

```text
/plugin install mestre-da-copy --marketplace juciely/Mestre-Da-Copy
```

In earlier versions:

```text
/plugin marketplace add juciely/Mestre-Da-Copy
/plugin install mestre-da-copy@mestre-da-copy
```

On Claude web, zip the `skills/mestre-da-copy` folder (keeping all its files together) and upload it as a skill. Slash commands and agents are Claude Code features.

## Quick start

```text
/mestre-da-copy:brand-setup
My brand sells business organization consulting.
Audience: small business owners.
Voice: direct, strategic, warm, no jargon.
Do not invent prices or results.
```

```text
/mestre-da-copy:social
Write a 6-slide Instagram carousel about content planning, with a caption and one CTA.
```

```text
/mestre-da-copy:review
Review the previous copy. Remove vague phrasing and unsupported claims.
```

## How it works

A core skill selects a profile and loads only the relevant modules out of 64, covering voice, copywriting, marketing psychology, strategy, SEO, formats, research and quality. Four agents (strategist, researcher, writer, reviewer) handle complex tasks. Brand context lives in local Markdown files under `writing-context/`, so you do not have to repeat it in every session.

## FAQ

**Does it work in languages other than Portuguese?** The skills instruct Claude to write in the language of your request. The internal modules are in Portuguese, and output in other languages has not been systematically tested.

**Is it free?** The plugin is free under the MIT license. Using Claude Code depends on your Anthropic plan or account.

**Does it guarantee sales or rankings?** No. It aims at editorial quality and strategic fit, and it does not replace human review.

**Does it publish or generate images and video?** No. It writes copy, scripts and creative direction.

## Author

Created by Juciely Soares de Souza (Maju), [Maju Mídia](https://majumarketing.com.br). Full documentation in [Portuguese](README.pt-BR.md).

## License

[MIT](LICENSE)

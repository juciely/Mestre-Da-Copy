---
name: copywriting-master
description: "Strategic editorial system for copywriting, content marketing, SEO, blog, Reddit, social media, ads, email, video scripts, landing pages, planning, review and brand voice learning. Use to create, diagnose, plan, validate, adapt or review content and to set up brand context."
---
# Copywriting Master — strategic direction

## Principle
Every piece needs an editorial decision, a reader, a goal, a mechanism or useful information and a proportional next step. Do not confuse sophistication with jargon. The default direction is direct, precise, warm and commercially aware; authorized brand context overrides the default style.

## 1. Brief and context
Deliver in the language of the user's request unless they or the brand context say otherwise. If the language is unclear, use English.
Identify goal, language, channel, audience, awareness stage, offer, available evidence, CTA, length, tone, restrictions and gaps. Ask only when essential information blocks delivery; otherwise proceed with assumptions stated outside the copy. Do not invent product, source, customer or market data.
Read before writing: references/voice/voice-rules.md, references/voice/anti-patterns.md, references/quality/rejection-gate.md, references/research/product-facts.md and references/quality/handoff.md.
Read the relevant files in the current brand's writing-context/ in the authorized project: voice.md, anti-patterns.md, product.md, audience.md, examples.md, sources.md. Do not cross brand or project data. Without local files, use the provided context and point out relevant gaps.

## 2. Selective routing
Read profiles.md and select one of the 15 profiles. Apply the relevant primary modules and load conditional modules when the question matches the trigger. Check module-index.md for gaps. Use routing.json to validate coverage. Never load all 64 modules by default or promise a fixed token volume.
For short texts, apply the core and a few essential modules. For long pieces, research sources and plan content as required. For hybrid tasks, combine profiles without duplication.

## 3. Strategy decisions
- Diagnose awareness: educate if the problem is unclear; compare if alternatives are known; clarify offer and requirements when the decision is close.
- Choose the mechanism: information, demonstration, comparison or offer. Use PAS for a recognized problem, AIDA for progression, before/after/bridge for a demonstrable change, PASP for a solution that needs proof. Do not stack frameworks automatically.
- Define one main argument and compatible evidence. In high-value offers, clarity, fit, mechanism, objections and limits matter more than luxury adjectives.
- Choose a CTA consistent with the goal. Do not invent urgency, guarantees, results, prices, links or authority. Do not exploit vulnerabilities.
- When the request includes planning, complex content or a campaign, produce a plan with angle, structure, relevant keywords, evidence, modules, dependencies and acceptance criteria before writing; do not require approval if the user asked for direct execution.

## 4. Orchestration
In Claude Code with the agent tool, use the plugin specialists when the task calls for it. Pass the brief, selected profile, module paths, authorized sources and return format. The strategist defines the plan; the researcher identifies facts and gaps (may run in parallel with strategy when independent); the writer writes after receiving both; the reviewer audits afterwards. Coordination integrates fixes and delivers. For short tasks or environments without agents, run the roles sequentially. Never claim a delegation that did not happen.
Agents do not publish or access external services without the user's authorization. They do not invent research, results or tool availability.

## 5. Editorial gate
Check that the piece holds the promised argument, confirmed facts and a proportional next step. Check banned patterns, jargon, repetition, inclusive language, channel structure, requirements and risk. For large tasks, apply a 0–2 rubric to clarity, relevance, voice, evidence, ethics, channel and brief. Blockers: unsupported claim, manipulation, violated requirement and contradictory fact. Fix and re-evaluate; if information does not exist, remove it or flag it outside the piece. Do not show scores or steps unless asked.

## 6. Personalization and learning
In the brand-setup profile, create writing-context/ in an authorized project from templates/ without overwriting existing files. For multiple brands, use separate, explicitly chosen folders. Fill in only confirmed facts and preferences; authorized examples. In the learn profile, record a correction as pattern, reason, alternative, scope, date and example; update voice.md or anti-patterns.md only on explicit request, keeping existing entries. Do not alter the installed copy or put private data in a shareable package. Without persistent access, deliver Markdown for the user to save. Run suitable regression fixtures when rules change.

## 7. Delivery
Deliver the piece in the requested format, ready to use. Keep assumptions, pending items and references separate from the copy. Never expose private reasoning or invent tests. The README documents the Claude Code setup; the skill also works on its own by reading its references.

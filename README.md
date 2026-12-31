# The Women's Community Registry

> *"OMG, okay. So there's this community and you NEED to hear what they do."*

A public registry of communities women can join, built on one idea: **visibility and transparency**. A woman should be able to see what's really out there, what each community actually offers, and whether it delivers on what it promises.

Every community gets the facts (who it's for, where, what it costs, what you get) and the spill: the full download from a best friend who's checked. Which resources are real and which are just on the website, what events they've actually held, and what members say in public.

Starting with tech, STEM and tech-adjacent communities in Alberta, Ontario and British Columbia, then the US.

> **Wider scope (Zoe, 2026-12-08):** women's business communities outside tech, and girls' programs (programs where girls are the audience), are also in scope, as primary. See [decisions](decisions.md).

Curated by **Zoe Lavena**.

## Explore

| Start here | What it is |
|---|---|
| [The registry](registry/registry.md) | Every community, what's coming up, what's promised but not delivered |
| [What delivers](learnings/delivers-vs-looks-good.md) | What separates a community that delivers from one that only looks good |
| [Gaps](learnings/gaps.md) | Where women don't have a community yet |
| [Patterns](learnings/patterns.md) | What shows up across communities |
| [Candidates](registry/candidates.md) | Communities found, not yet filed, plus Leads, Stale, Closed or dormant, and Out of scope (cleared to zero at month-end) |
| [Future reach](registry/future-reach.md) | Communities outside the current rollout, documented and on hold |
| [Digests](learnings/digests/digests.md) | What changed in each scheduled run |
| [What she's learning](learnings/what-shes-learning.md) | Gigi's diary (not Zoe's words) |
| [Method learnings](learnings/method-learnings.md) | Gigi's log of what each run teaches about the research method (not Zoe's words) |
| [Stories](learnings/stories/stories.md) | Closed or dormant communities, and what the brain can learn |
| [Campus](learnings/campus/campus.md) | Student clubs and university programs, as side research |
| [A worked example](schema/examples/com-0000-example-collective.md) | A fictional record, to show how to read one |

### Three ways to read it
1. **On GitHub:** click around. The facts are in the table at the top of each record.
2. **In Obsidian:** clone the repo and **Open folder as vault**. Install the **Dataview** community plugin for the live tables.
3. **Ask it:** open the repo in [Claude Code](https://claude.com/claude-code) and try `/ask which Calgary communities have free mentorship?`

## How to read a record

| Part | What it is |
|---|---|
| **The facts** (frontmatter) | Typed fields: region, format, cost, who can join, offers, status, sources |
| **The spill** | The best-friend download. Everything in it is backed by the facts on the same page. |
| **Promised vs delivered** | Each thing they promise, and what was actually found when it was checked |
| **Events** | What they've held in the last 12 months and what's coming up |
| **What members say** | Public reviews: what was said about the community, never who said it, always with a link |
| **Sources** | Where every fact came from, when, and whether it was verified first-hand |

**Freshness:** every community is `active`, `stale`, `dead` or `unverified`, with the date it was last checked. A registry is only as good as its freshest record.

## Principles

- **Visibility and transparency first.** Show what's real, including the gaps between promise and delivery.
- **Honest write-ups.** No community gets a better write-up for any reason other than what's true about it. Any tie the curator has to a community is disclosed on its record.
- **Public doesn't mean permitted.** Platform terms of service are respected, and Canadian privacy law (PIPEDA) is the baseline.
- **Members are protected.** Reviews capture what was said about the community, never who said it. No names, handles or personal details.
- **Exception (Zoe, 2026-12-31):** the registry may record people a community itself publicly names as past speakers, coaches, mentors or city ambassadors. Members and reviewers are still not named.

## Contribute or correct

Know a community that belongs here, run one and spotted something wrong, or want something removed? Open an issue with a link to the source. The curator reviews everything, and removal requests come first.

## For the curator

- Rules, voice and privacy: [CLAUDE.md](CLAUDE.md). The record contract: [schema/SCHEMA.md](schema/SCHEMA.md) and [schema/vocabulary.md](schema/vocabulary.md).
- Commands: `/scout`, `/add`, `/reviews`, `/verify`, `/reflect`, `/lint`, `/ask`. The scheduled learn (8:00am and 3:00pm Alberta Time) is breadth first (Zoe, 7 December 2026): it maps to `/scout` (candidates only, run event-first per Zoe, 7 December 2026: start from public event listings city by city, then trace each event to the community that runs it), learning what each new community offers from a first touch, a digest every run, a diary entry only when something changed, and `/reflect` only with evidence. Then check the records by hand and log.
- Check every touched record by hand against [schema/SCHEMA.md](schema/SCHEMA.md) and [schema/vocabulary.md](schema/vocabulary.md): required fields, allowed values, valid dates, unique IDs, active status backed by an event in the last 183 days, and a price when the cost is paid. The next ID is the highest existing number plus one. Coverage gaps are read from [registry/registry.md](registry/registry.md).

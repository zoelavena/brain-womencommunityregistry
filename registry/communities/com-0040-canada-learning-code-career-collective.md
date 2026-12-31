---
id: com-0040
type: community
name: "Canada Learning Code (Career Collective)"
url: https://www.canadalearningcode.ca/
org_type: nonprofit
regions: [CA]
format: in-person
cost_model: unverified
who_can_join: women-focused-open-to-all
focus_areas: [general-tech]
offers:
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-06; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.canadalearningcode.ca/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Canada Learning Code (Career Collective)

## The spill

Filed from `registry/candidates.md` (CA, found 2026-12-06) during the December 2026 candidate clean-up.

National not-for-profit still operating; [Career Collective](https://www.canadalearningcode.ca/career-collective/) is the current membership offer. Official homepage, Career Collective, and chapter-closure post opened. Verified: open to all, with an explicit focus on women and other equity-deserving groups; CAD $29/month (first month free; financial support available) or $250/year; next onboarding Fall 2026; charitable registration 834394108RR0001; newsletter still lists Calgary and Edmonton as cities of interest. Decision: is a women-focused-but-open-to-all national program in the primary registry? Local Alberta chapters are closed — see the note below and [[canada-learning-code-alberta-chapters]]. | **Shortlisted primary (Zoe, 2026-12-10):** networks open to everyone that centre women count. The open-to-all question above is settled. See [[decisions]].

## Promised vs delivered

```dataview
TABLE WITHOUT ID o.type AS "Offer", o.claim AS "They say", o.delivered AS "Delivered?", o.note AS "What we found", o.checked AS "Checked", o.verified_by AS "By"
WHERE file.path = this.file.path
FLATTEN offers AS o
```

## Events

```dataview
TABLE WITHOUT ID file.link AS "Event", start AS "Date", event_type AS "Type", status AS "Status", format AS "Format"
WHERE type = "event" AND community_id = this.id
SORT start DESC
```

## What members say

```dataview
TABLE WITHOUT ID file.link AS "Review", posted AS "Posted", platform AS "Where", sentiment AS "Vibe", summary AS "What they said"
WHERE type = "review" AND community_id = this.id
SORT posted DESC
```

## Chapters

```dataview
LIST
WHERE type = "community" AND parent_id = this.id
```

## Sources

```dataview
TABLE WITHOUT ID s.url AS "Source", s.kind AS "Kind", s.accessed AS "Accessed", s.supports AS "Backs up", s.verified_by AS "Verified by"
WHERE file.path = this.file.path
FLATTEN sources AS s
```

## Still checking

- Left unverified on 2026-12-31: official site unreachable (ECONNRESET).
- Open scope/identity question from first-touch notes: is a women-focused-but-open-to-all national program in the primary registry? Local Alberta chapters are closed — see the note below and [[canada-learning-code-alberta-chapters]].

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

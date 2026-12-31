---
id: com-0147
type: community
name: "Lesbians Who Tech & Allies (LWT)"
url: https://lwtsquad.com/
regions: [US]
cities: ["New York City summit"]
reach: national
format: in-person
cost_model: unverified
career_stages: [senior, executive]
top_career_stage: executive
sectors: [tech]
focus_areas: [data-ai, tech-leadership]
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lwtsquad.com/lwtsummit-2027/
    note: "Confirmed on official page (https://lwtsquad.com/lwtsummit-2027/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lwtsquad.com/lwtsummit-2027/
    note: "Confirmed on official page (https://lwtsquad.com/lwtsummit-2027/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lwtsquad.com/lwtsummit-2027/
    note: "Confirmed on official page (https://lwtsquad.com/lwtsummit-2027/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Lesbians Who Tech New York search; search showed the 13th annual summit, 5–7 Oct 2026, New York (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lwtsquad.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://lwtsquad.com/lwtsummit-2027/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://lwtsquad.com/lwtsummit-2027/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lwtsquad.com/join-our-team/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
who_can_join: women-and-gender-diverse
join_url: https://lwtsquad.com/join-our-team/
---

# Lesbians Who Tech & Allies (LWT)

## The spill

Filed from `registry/candidates.md` (US (New York City summit; national), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [summit page](https://lwtsquad.com/lwt-summit-2026/), opened 2026-12-10 morning): the page now announces LWTSUMMIT in New York, 7–9 June 2027, "both a summit and a leadership program", with an Executive Pass ("Join 200 executives") and a Leadership Pass, and hands-on AI workshops "built for every role, not just engineers". U: the October 2026 summit (search only), membership and cost, who it serves beyond the name (the page says "& Allies").

Additional notes from backfill:
- Homepage promotes LWTSUMMIT, June 7-9, 2027 (upcoming), with ticket options shown at $2000, $3000 and $800*; currency not stated. Summit tickets are not recorded as tiers because the ticket types were not clear.
- Career stages (2026-12-29): Lesbians Who Tech & Allies (LWT) says "Join 200 executives for a curated three-day experience for senior leaders navigating AI strategy, organizational transformation, and executive growth." (`senior`, `executive`). Source: https://lwtsquad.com/lwtsummit-2027/

Logo on file: `registry/logos/lesbians-who-tech-and-allies-lwt.png`.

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

- From first-touch notes (unverified): the October 2026 summit (search only), membership and cost, who it serves beyond the name (the page says "& Allies").

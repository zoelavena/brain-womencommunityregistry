---
id: com-0015
type: community
name: "PayTech Women — Calgary, AB, Canada Chapter"
url: https://www.paytechwomen.org/members/group.aspx?id=266679
org_type: chapter
regions: [CA-AB]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, tech-leadership]
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-07; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.paytechwomen.org/members/group.aspx?id=266679
    kind: official-site
    accessed: 2026-12-07
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# PayTech Women — Calgary, AB, Canada Chapter

## The spill

Filed from `registry/candidates.md` (CA-AB, found 2026-12-07) during the December 2026 candidate clean-up.

V (official chapter page and [launch event page](https://www.paytechwomen.org/events/EventDetails.aspx?id=2080478), opened through a page reader): the chapter aims to give Calgary "networking and educational opportunities for professional and personal growth" and says "ALL are welcome"; the parent describes itself as "a professional organization of accomplished women (and men!)"; inaugural in-person chapter launch, "AI, Leadership & the Future of Work," held Thursday 27 Aug 2026 in Calgary. U: membership cost, join path, later events (a book club from 26 Nov 2026 is in search summaries only), the parent's HQ. Payments and fintech, so tech-adjacent. The curator is listed among the presenters on the official launch event page, so Zoe should set `curator_relationship`. Would be a chapter record under PayTech Women.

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): membership cost, join path, later events (a book club from 26 Nov 2026 is in search summaries only), the parent's HQ.

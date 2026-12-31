---
id: com-0036
type: community
name: "PayTech Women — Vancouver Chapter"
url: https://www.paytechwomen.org/events/EventDetails.aspx?id=2088986
org_type: chapter
regions: [CA-BC]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [general-tech]
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-07; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.paytechwomen.org/events/EventDetails.aspx?id=2088986
    kind: official-site
    accessed: 2026-12-07
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# PayTech Women — Vancouver Chapter

## The spill

Filed from `registry/candidates.md` (CA-BC, found 2026-12-07) during the December 2026 candidate clean-up.

V (official event page, opened through a page reader): "Vancouver Chapter LinkUp: The Career Curve," Thursday 8 Oct 2026 in Vancouver, described as the inaugural PayTech Women Vancouver event and the official chapter launch; for women and allies in payments, fintech, financial services and technology. U: chapter page URL, cost, join path, later events. Would be a chapter record under PayTech Women.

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
- From first-touch notes (unverified): chapter page URL, cost, join path, later events.

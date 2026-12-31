---
id: com-0277
type: community
name: "Women In Product — Los Angeles chapter"
url: https://womenpm.org/join-our-community/los-angeles/
org_type: chapter
regions: [US-CA]
cities: ["Los Angeles"]
reach: local
format: in-person
cost_model: unverified
career_stages: [mid-career]
top_career_stage: mid-career
focus_areas: [product-management]
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenpm.org/join-our-community/los-angeles/
    note: "Confirmed on official page (https://womenpm.org/join-our-community/los-angeles/) on 2026-12-31."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenpm.org/join-our-community/los-angeles/
    note: "Confirmed on official page (https://womenpm.org/join-our-community/los-angeles/) on 2026-12-31."
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Wedbush Ventures x Women in Product Breakfast, Fri 16 Oct 2026, Manhattan Beach ([Tech Week](https://www.tech-week.com/calendar/la/events/wedbush-ventures-x-women-in-product-breakfast-a5fc92b9-ac66-4f66-aed5-d953737eecf7)); the event names Women in Product, not the chapter (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womenpm.org/join-our-community/los-angeles/
    kind: official-site
    accessed: 2026-12-24
    supports: [name, url]
    verified_by: assistant
  - url: https://womenpm.org/programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://womenpm.org/join-our-community/los-angeles/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenpm.org/conference/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenpm.org/join-our-community/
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
join_url: https://womenpm.org/join-our-community/
contact_url: https://womenpm.org/contact-us/
---

# Women In Product — Los Angeles chapter

## The spill

Filed from `registry/candidates.md` (US (Los Angeles), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [chapter page](https://womenpm.org/join-our-community/los-angeles/), opened 2026-12-24): "create, educate, and empower a global community of women product managers who build impactful products here in Los Angeles, California." Contact the chapter or subscribe to the newsletter; links an "LA Chapter on Circle"; companies can sponsor it. Chapter leads named on the page; not recorded. Parent Women In Product (Palo Alto mailing address). U: dated chapter events, cost.

Additional notes from backfill:
- Career stages (2026-12-29): Women In Product — Los Angeles chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/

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

- From first-touch notes (unverified): dated chapter events, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).

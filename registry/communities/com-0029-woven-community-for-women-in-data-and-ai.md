---
id: com-0029
type: community
name: "Woven (community for women in data and AI)"
url: https://www.joinwoven.com/
regions: [CA-ON]
format: hybrid
cost_model: unverified
career_stages: [founder]
top_career_stage: senior
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.linkedin.com/company/joinwoven/
  - https://www.instagram.com/join.woven
event_platforms:
  - platform: own-site
    url: https://www.joinwoven.com/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.joinwoven.com/
    note: "Mentioned briefly on https://www.joinwoven.com/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "Found on 2026-12-07; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.joinwoven.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.joinwoven.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.joinwoven.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.joinwoven.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.joinwoven.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.joinwoven.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.joinwoven.com/conference2027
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
newsletter_url: https://woven-3.kit.com/793eebcdb7
---

# Woven (community for women in data and AI)

## The spill

Filed from `registry/candidates.md` (CA-ON, found 2026-12-07) during the December 2026 candidate clean-up.

V ([about](https://www.joinwoven.com/about-woven), homepage, [Conference 2027](https://www.joinwoven.com/conference2027), [End of Year Celebration](https://www.joinwoven.com/event-details/woven-end-of-year-celebration)): calls itself "Canada's first community for women in data and AI"; claims "over 7500 women and allies" since 2018; IRL and virtual events, pitch competitions, awards; End of Year Celebration held 2 Dec 2026 in Toronto; 10th annual Woven Conference listed for May 2027 in Toronto (no day given). U: membership cost (the membership page rendered no text), legal form, whether it reaches beyond Toronto.

Additional notes from backfill:
- Homepage states "From senior practitioners to leaders building AI teams" and lists pitch competitions, awards and networking events; no pricing or dated events on homepage.
- Career stages (2026-12-29): Woven (community for women in data and AI) says "For Founders" (`founder`). Source: https://www.joinwoven.com/

Logo on file: `registry/logos/woven-community-for-women-in-data-and-ai.png`.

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

- From first-touch notes (unverified): membership cost (the membership page rendered no text), legal form, whether it reaches beyond Toronto.

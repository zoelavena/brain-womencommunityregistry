---
id: com-0224
type: community
name: "Tech Women of ATL"
url: https://www.techwomenofatl.com/
regions: [US-GA]
cities: [Atlanta]
reach: local
format: hybrid
cost_model: unverified
cost_terms:
  refund_note: "Monthly membership can be canceled at any time; no refunds or prorated credits for the current billing period."
sectors: [tech]
focus_areas: [tech-leadership]
socials:
  - https://discord.gg/facSN4YAUT
  - https://discord.gg/BGN48bh7hG
  - https://www.linkedin.com/company/tech-women-of-atl/
  - https://www.instagram.com/techwomenofatl
event_platforms:
  - platform: own-site
    url: https://www.techwomenofatl.com/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.techwomenofatl.com/
    note: "Confirmed on official page (https://www.techwomenofatl.com/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.techwomenofatl.com/
    note: "Confirmed on official page (https://www.techwomenofatl.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women in cybersecurity search; Tech Women of ATL CoWork - DEC 2026, Mon 28 Dec 2026, 10am–1pm, Condesa Coffee, Grant Park (community-run Eventbrite page, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.techwomenofatl.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/forward
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.techwomenofatl.com/forward-member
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
join_url: https://www.techwomenofatl.com/forward-member
contact_url: https://www.techwomenofatl.com/contact
newsletter_url: https://twoa.kit.com/welcome
---

# Tech Women of ATL

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://www.techwomenofatl.com/), [events](https://www.techwomenofatl.com/events) and [Tech Women Forward](https://www.techwomenofatl.com/forward) pages, opened 2026-12-16 morning): "a dynamic community dedicated to empowering women in technology through education, wellness, and collaboration"; "Women at all stages of their tech careers, from aspiring technologists to seasoned executives." Events page: Forward Holiday Dinner (Q4 Brag Dinner), 2027 Community Vision Board Party, weekly Wednesday Virtual Forward Check-in for members, and Community Cowork "EVERY LAST MONDAY OF THE MONTH". Paid membership tier Tech Women Forward: "$25/month" or "$240/year"; an 'event drop-in' option for select member meetups. Discord community. U: cost of non-member events, legal form.

Additional notes from backfill:
- Page describes educational events, workshops and programs; no prices or dated events shown. Testimonials ignored.

Logo on file: `registry/logos/tech-women-of-atl.png`.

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

- From first-touch notes (unverified): cost of non-member events, legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).

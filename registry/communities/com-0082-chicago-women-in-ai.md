---
id: com-0082
type: community
name: "Chicago Women in AI"
url: https://chicagowomeninai.com/
regions: [US-IL]
cities: [Chicago]
reach: local
format: hybrid
cost_model: free
price_tiers:
  - name: Joining
    kind: dues-tier
    amount: 0
    includes: "'joining is currently FREE'"
    basis: claimed
  - name: "Community meetups and open workshops"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Currently free to attend; registration required via Luma"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
access:
  join_route: application
  selective: selective
socials:
  - https://www.instagram.com/chicagowomeninai
  - https://www.linkedin.com/company/chicago-women-in-ai/
event_platforms:
  - platform: own-site
    url: https://chicagowomeninai.com/events
  - platform: Luma
    url: https://luma.com/i6w40xyc
  - platform: Luma
    url: https://luma.com/eeabpepi
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://chicagowomeninai.com/
    note: "Confirmed on official page (https://chicagowomeninai.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://chicagowomeninai.com/
    note: "Confirmed on official page (https://chicagowomeninai.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-21
  url: https://luma.com/i6w40xyc
  title: "Chicago Women in AI Presents Loop Her In: Build with Lovable"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago girls' STEM search; Chicago Women in AI Present: Build and Be Merry, Thu 17 Dec 2026, 6–8pm, Chicago, registration requires host approval (own homepage, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://chicagowomeninai.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://chicagowomeninai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/i6w40xyc
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://chicagowomeninai.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://chicagowomeninai.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://chicagowomeninai.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/i6w40xyc
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
---

# Chicago Women in AI

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://chicagowomeninai.com/), opened 2026-12-16 morning): "A Chicago community for women exploring, learning and building with AI"; "Chicago Women in AI is an independent community bringing women together to explore the possibilities of artificial intelligence." "Meetups, workshops and collaborative learning sessions around the city." Upcoming: Build and Be Merry (17 Dec 2026) and Loop Her In: Build with Lovable, "A hands-on AI buildathon for women", Thu 21 Jan 2027, 6–9pm. Joining is by application ("Apply to Join Us"). Its story says it grew out of an online learning community and became "an independent community of our own". U: membership cost, legal form.

Additional notes from backfill:
- Member Hub: "Apply through the application form on this page. Once approved by our team...". Listed event is January 21, 2027, outside the events window.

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

- From first-touch notes (unverified): membership cost, legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).

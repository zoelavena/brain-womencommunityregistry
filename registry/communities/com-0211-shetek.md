---
id: com-0211
type: community
name: SheTek
url: https://shetek.net/
regions: [US-NJ]
cities: [Princeton]
reach: local
format: hybrid
cost_model: free
price_tiers:
  - name: "The Outlet 36 webinar"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Free Webinar'"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
socials:
  - https://www.youtube.com/channel/UCyJJZCIuUZrxc2S5h_U8xbA
  - https://www.facebook.com/shetekglobal
  - https://www.linkedin.com/company/shetek/
  - https://www.twitter.com/SheTekGlobal
  - https://www.instagram.com/shetekglobal
event_platforms:
  - platform: own-site
    url: https://shetek.net/our-programs/webinars/
  - platform: own-site
    url: https://shetek.net/events/
offers:
  - type: workshops
    claim: "The Outlet webinar series"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://shetek.net/
    note: "Confirmed on official page (https://shetek.net/) on 2026-12-31."
  - type: mentorship
    claim: "SheTek Tech Mentorship Program"
    delivered: verified
    schedule:
      frequency: cohort-based
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://shetek.net/
    note: "Confirmed on official page (https://shetek.net/) on 2026-12-31."
events_12m:
  count: 8
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2025-12-11
      title: "Outlet 31 – Beyond Automation Building the Future of Human–AI"
      url: https://shetek.net/events/
    - date: 2026-02-26
      title: "Outlet 32 - How to Turn AI Learning into Resume-Ready Experience"
      url: https://shetek.net/events/
    - date: 2026-03-26
      title: "The AI Advantage: in-person networking night, Princeton"
      url: https://shetek.net/events/
      city: Princeton
    - date: 2026-03-27
      title: "The AI Advantage: virtual conference"
      url: https://shetek.net/events/
    - date: 2026-06-25
      title: "The Outlet 33: The AI Legal Landscape"
      url: https://shetek.net/events/
    - date: 2026-07-30
      title: "SheTek Summer Connect - In Person Networking Event"
      url: https://shetek.net/events/
    - date: 2026-10-14
      title: "The Outlet 34: The AI Era – a Call for a New Social Framework"
      url: https://shetek.net/events/
    - date: 2026-12-02
      title: "The Outlet 35: From Invisible to Influential: AI Empowered"
      url: https://shetek.net/events/
next_event:
  date: 2027-01-14
  url: https://shetek.net/the-outlet-36-human-edge-tech-moves-fast-people-skills-move-you-forward/
  title: "The Outlet 36: Human Edge - Tech moves fast. People skills move you forward."
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: New Jersey women in tech networking event search (The AI Advantage Event 2026) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://shetek.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://shetek.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://shetek.net/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event, events_12m]
    verified_by: assistant
  - url: https://shetek.net/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://shetek.net/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://shetek.net/our-programs/webinars/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://shetek.net/events/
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
contact_url: https://shetek.net/contact/
---

# SheTek

## The spill

Filed from `registry/candidates.md` (US (Princeton, NJ; New Jersey), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [event page](https://shetek.net/the-ai-advantage-elevate-empower-evolve/), [homepage](https://shetek.net/) and [events](https://shetek.net/events/), opened 2026-12-27 morning): "Shetek Women In Technology"; "SheTek Inc., a 501(c)3 organization"; "Our SheTek Community supports a pipeline of talent that is highly skilled and job ready." Programs: Tech Bootcamps, Tech Mentorship, webinars, e-learning, SheTek Careers. Events: The AI Advantage networking night, Thursday, March 26, 2026, NJ AI Hub, Princeton, and virtual conference March 27, 2026; SheTek Summer Connect, Jul 30, 2026; The Outlet webinar series; upcoming The Outlet 36, Jan 14, 2027, free webinar. U: membership cost.

Additional notes from backfill:
- Upcoming The Outlet 36, Jan 14, 2027, free webinar. Membership cost not shown.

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).

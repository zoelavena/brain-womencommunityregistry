---
id: com-0154
type: community
name: Luminary
url: https://www.weareluminary.com/
regions: [US-NY]
cities: ["New York City"]
reach: international
format: in-person
cost_model: unverified
career_stages: [early-career, executive, founder]
focus_areas: [general-tech]
top_career_stage: executive
access:
  join_route: open
  selective: not-applicable
socials:
  - https://www.facebook.com/weareluminary
  - https://www.linkedin.com/company/weareluminary/
  - https://www.instagram.com/weareluminary
  - https://www.youtube.com/@weareluminary
event_platforms:
  - platform: own-site
    url: https://www.weareluminary.com/events
  - platform: Tickettailor
    url: https://www.tickettailor.com/events/luminary
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.weareluminary.com/home
    note: "Confirmed on official page (https://www.weareluminary.com/home) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Austin women founders search; Women Future Forward SXSW '27, Mon 15 Mar 2027, The Cathedral, 2403 E 16th St, Austin ([event page](https://www.weareluminary.com/women-future-forward-2027), opened) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.weareluminary.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.weareluminary.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.weareluminary.com/faq
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.weareluminary.com/home
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.weareluminary.com/leading-with-impact-summit-2027
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.weareluminary.com/luminarymemberships
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.weareluminary.com/home
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.weareluminary.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.weareluminary.com/leading-with-impact-summit-2027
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
who_can_join: women-focused-open-to-all
contact_url: https://www.weareluminary.com/contact
---

# Luminary

## The spill

Filed from `registry/candidates.md` (US (New York City; event in Austin), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://www.weareluminary.com/) and event page, opened 2026-12-13 morning): "Empowering Women and Allies Through Professional Networking"; an NYC coworking hub; "15000+ Global Members"; individual and corporate memberships, fellowships. Found from Austin, but based in NYC (first pass done). U: membership prices.

Additional notes from backfill:
- Page says "There's no application, no gatekeeping" and "No Applications". Memberships are offered with no prices shown on the homepage.
- Career stages (2026-12-29): Luminary says "Whether you’re just starting your career or serving in the C-suite" (`early-career`, `executive`). Source: https://www.weareluminary.com/leading-with-impact-summit-2027
- Career stages (2026-12-29): Luminary says "Luminary’s Fellowship Program empowers individuals, entrepreneurs, and businesses beyond just financial support." (`founder`). Source: https://www.weareluminary.com/luminarymemberships

Logo on file: `registry/logos/luminary.svg`.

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

- From first-touch notes (unverified): membership prices.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

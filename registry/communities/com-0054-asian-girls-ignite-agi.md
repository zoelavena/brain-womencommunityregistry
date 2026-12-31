---
id: com-0054
type: community
name: "Asian Girls Ignite (AGI)"
url: https://www.asiangirlsignite.org/
regions: [US-CO]
cities: [Denver]
reach: local
format: in-person
cost_model: unverified
who_can_join: women-and-gender-diverse
focus_areas: [general-tech]
top_career_stage: student
socials:
  - https://www.facebook.com/asiangirlsignite
  - https://www.instagram.com/asiangirlsignite
  - https://www.youtube.com/channel/UCxeWKwk-MXeAr5spTcD9uog
event_platforms:
  - platform: own-site
    url: https://www.asiangirlsignite.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.asiangirlsignite.org/
    note: "Confirmed on official page (https://www.asiangirlsignite.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.asiangirlsignite.org/events
    note: "Confirmed on official page (https://www.asiangirlsignite.org/events) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-24
  url: https://www.asiangirlsignite.org/events/community-climb-behind-the-routes
  title: "Community Climb: Behind the Routes"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Denver Asian women professionals search; Lotus Collective page in results (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.asiangirlsignite.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.asiangirlsignite.org/blog/event-diaries-community-care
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
org_type: nonprofit
contact_url: https://www.asiangirlsignite.org/contact
---

# Asian Girls Ignite (AGI)

## The spill

Filed from `registry/candidates.md` (US (Denver), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://www.asiangirlsignite.org/) and [Lotus Collective page](https://www.asiangirlsignite.org/lotus-collective), opened 2026-12-20 morning): "We create spaces of mentorship and belonging where Asian American, Native Hawaiian, and Pacific Islander (AANHPI) girls and gender-expansive youth in grades 6 - 12 feel seen, celebrated, and supported to lead their own futures." Programs: middle school, high school, summer outdoors, mentorship. The Lotus Collective is its community for AANHPI women and gender-expansive adults who mentor. A girls' program: primary. U: cost, dated events.

Additional notes from backfill:
- Audience is AANHPI girls and gender-expansive youth in grades 6-12. No prices or dated events shown.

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

- From first-touch notes (unverified): cost, dated events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

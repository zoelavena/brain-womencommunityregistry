---
id: com-0126
type: community
name: "Greater Boston Chamber of Commerce — Women's Network"
url: https://bostonchamber.com/networks/womens-network/
regions: [US-MA]
cost_model: unverified
career_stages: [senior, executive, founder]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.twitter.com/bosbizwomen
  - https://www.instagram.com/bosbizwomen
event_platforms:
  - platform: own-site
    url: https://bostonchamber.com/event/calendar/
  - platform: own-site
    url: https://bostonchamber.com/event/calendar/?_upcoming=upcoming&_topic_filter=chamber-foundation
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://bostonchamber.com/networks/womens-network/
    note: "Confirmed on official page (https://bostonchamber.com/networks/womens-network/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston chamber women's network search; 2027 Pinnacle Awards (named on the page; date not in the text read) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://bostonchamber.com/networks/womens-network/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://bostonchamber.com/networks/womens-network/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://bostonchamber.com/networks/womens-network/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://bostonchamber.com/networks/womens-network/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://bostonchamber.com/event/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://bostonchamber.com/networks/womens-network/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bostonchamber.com/event/calendar/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://bostonchamber.com/event/calendar/?_upcoming=upcoming&_topic_filter=chamber-foundation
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
format: in-person
join_url: https://bostonchamber.com/become-a-member/
contact_url: https://bostonchamber.com/contact-us/
newsletter_url: https://bostonchamber.com/newsletter-signup/
---

# Greater Boston Chamber of Commerce — Women's Network

## The spill

Filed from `registry/candidates.md` (US (Greater Boston), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [network page](https://bostonchamber.com/networks/womens-network/), opened 2026-12-13 morning): "Connecting, advancing, and celebrating professionals who identify as women"; "more than 3,000 (and growing) women and male allies"; "For over 30 years"; "New England's Largest Women's Network"; yearly Pinnacle Awards. From a chamber page in search only (U): a Women's Leadership Program with Simmons University faculty, sessions from 16 Sep 2026. A chamber women's network (primary under the 2026-12-09 decision). U: cost (chamber membership).

Additional notes from backfill:
- Page describes Women's Network events and the annual Pinnacle Awards; the 2027 Pinnacle Awards Luncheon (January 29, 2027) is outside the events window.
- Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "Join us for a transformative professional development experience where managers learn practical leadership tools from a CIA‑trained facilitator" (`senior`). Source: https://bostonchamber.com/networks/womens-network/
- Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "networking program for highly talented senior executives from New England who have the interest and experience to be considered" (`executive`). Source: https://bostonchamber.com/networks/womens-network/
- Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "We offer a variety of events for local businesses & entrepreneurs, including seminars, trainings, & networking opportunities." (`founder`). Source: https://bostonchamber.com/event/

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

- From first-touch notes (unverified): cost (chamber membership).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

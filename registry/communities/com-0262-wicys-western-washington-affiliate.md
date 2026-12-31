---
id: com-0262
type: community
name: "WiCyS Western Washington Affiliate"
url: https://www.wicys.org/wicys-western-washington-affiliate-2/
regions: [US-WA]
cities: ["Western Washington", "Seattle and Bellevue"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [cybersecurity]
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/initiatives/programs/
    note: "Confirmed on official page (https://www.wicys.org/initiatives/programs/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/wicys-western-washington-affiliate-2/
    note: "Confirmed on official page (https://www.wicys.org/wicys-western-washington-affiliate-2/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/wicys-western-washington-affiliate-2/
    note: "Confirmed on official page (https://www.wicys.org/wicys-western-washington-affiliate-2/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle women in cybersecurity search; WiCyS Western Washington Affiliate at SecureWorld Seattle, 4–5 Nov 2026 ([wicys.org event page](https://www.wicys.org/event/wicys-western-washington-affiliate-secureworld-seattle/), opened) (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wicys.org/wicys-western-washington-affiliate-2/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-washington-affiliate-2/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-washington-affiliate-2/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-2027-sponsorship/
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
org_type: chapter
who_can_join: women-focused-open-to-all
join_url: https://www.wicys.org/benefits/
contact_url: https://www.wicys.org/contact/
newsletter_url: https://www.wicys.org/subscribe/
---

# WiCyS Western Washington Affiliate

## The spill

Filed from `registry/candidates.md` (US (Western Washington; Seattle and Bellevue), found 2026-12-12) during the December 2026 candidate clean-up.

V (WiCyS's own event page, opened 2026-12-12 morning): "the local WiCyS Affiliate offers mentoring, learning, networking, and career development to women at all stages of their cybersecurity careers"; WiCyS discount passes for the conference. The affiliate's page on wicys.org showed no body text to plain fetch. A 3 Feb Cybersecurity Summit Seattle/Bellevue listing came up in search only. U: membership, cost.

Additional notes from backfill:
- Page lists WiCyS-wide conferences; no affiliate-specific dated events captured.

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

- From first-touch notes (unverified): membership, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).

---
id: com-0024
type: community
name: "Tech x Women (Communitech)"
url: https://www.communitech.ca/programs/fierce-founders/
regions: [CA-ON]
cities: [Kitchener]
reach: local
format: in-person
cost_model: unverified
who_can_join: women-and-gender-diverse
career_stages: [founder]
sectors: [tech]
focus_areas: [tech-entrepreneurship]
event_platforms:
  - platform: own-site
    url: https://www.communitech.ca/community/events/
  - platform: Luma
    url: https://luma.com/user/Communitech
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.communitech.ca/programs/fierce-founders/
    note: "Confirmed on official page (https://www.communitech.ca/programs/fierce-founders/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech x Women privacy keynote (Luma) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.communitech.ca/programs/fierce-founders/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.communitech.ca/programs/fierce-founders/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/iwd2027?utm_campaign=iwd2027&utm_medium=website&utm_source=event_calendar
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.communitech.ca/programs/fierce-founders/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.communitech.ca/programs/fierce-founders/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.communitech.ca/community/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/Communitech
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
join_url: https://www.communitech.ca/membership/
---

# Tech x Women (Communitech)

## The spill

Filed from `registry/candidates.md` (CA-ON (Kitchener), found 2026-12-08) during the December 2026 candidate clean-up.

V (Communitech's [Fierce Founders \| Tech x Women page](https://www.communitech.ca/programs/fierce-founders/), the Luma event page https://luma.com/techxwomenkeynote, and Communitech's [IWD recap](https://communitech.ca/insights/give-to-gain-inside-communitechs-international-women%E2%80%99s-day-tech-x-women-event.html), opened 2026-12-08 morning): the page is headed "COMMUNITECH FIERCE FOUNDERS \| TECH X WOMEN", "Empowering women & non-binary leaders". Tech x Women is "For tech workers, leaders & allies" and "brings people together to thrive in the evolving tech landscape," to "Expand your network" and "Learn new skills." Fierce Founders is the founder track on the same page (Intensive Track, Founder Enablement). **Event:** "Tech x Women: Protecting Yourself and Your Company's Privacy in a Data-Driven World", Thu 10 Dec 2026, 8:30–10:30 AM, Communitech Hub, Kitchener (Luma; upcoming). Communitech's recap says over 175 people attended its International Women's Day Tech x Women event on Friday 6 Mar 2026. Cost not stated. **Scope question:** a program of a regional innovation hub, not an independent community.

Additional notes from backfill:
- Fierce Founders / Tech x Women page describes Intensive Track for founders and builders toward $1M revenue; no pricing or dated events on page.
- Career stages (2026-12-29): Tech x Women (Communitech) says "Programs, funding and peer connections for women and non-binary founders." (`founder`). Source: https://www.communitech.ca/programs/fierce-founders/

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

- None as of 2026-12-31.

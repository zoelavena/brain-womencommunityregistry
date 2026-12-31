---
id: com-0233
type: community
name: "The Nova — Denver and Boulder Constellations"
url: https://thenovaglobal.com/denver-nova-constellation/
regions: [US-CO, US-DC, US-MD, US-VA, US-CA, US-IL, US-TX]
cities: ["Denver and Boulder", "East Bay", "NW Chicagoland", Austin]
format: in-person
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://thenovaglobal.com/events/
offers:
  - type: networking-events
    claim: "Constellation gatherings (two to three times a month)"
    delivered: verified
    schedule:
      frequency: irregular
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thenovaglobal.com/denver-nova-constellation/
    note: "Confirmed on official page (https://thenovaglobal.com/denver-nova-constellation/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2026-12-28
  url: https://thenovaglobal.com/event/circle-28553238/
  title: "Weekly Soul Call"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://thenovaglobal.com/denver-nova-constellation/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://thenovaglobal.com/denver-nova-constellation/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://thenovaglobal.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://thenovaglobal.com/denver-nova-constellation/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://thenovaglobal.com/denver-nova-constellation/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thenovaglobal.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://thenovaglobal.com/nova-themes/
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
join_url: https://thenovaglobal.com/apply/
contact_url: https://thenovaglobal.com/contact/
---

# The Nova — Denver and Boulder Constellations

## The spill

Filed from `registry/candidates.md` (US (Denver and Boulder; other chapters incl. DMV, East Bay, NW Chicagoland, Austin), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [Denver Nova Constellation page](https://thenovaglobal.com/denver-nova-constellation/), opened 2026-12-20 morning): "An in-person community for accomplished founders, leaders, and culture-shaping creatives who are redefining the rules of success. Members gather two to three times a month for curated in-person experiences". Local Membership "$99/month or $999 pd in ful (1-year commitment)". Upcoming: "The Nova Experience, live and free, January 14th, 2027". Active chapters listed include Boulder and Denver. U: legal form.

Additional notes from backfill:
- Members gather two to three times a month; no vocabulary value matches, so irregular is recorded. 'The Nova Experience, live and free, January 14th, 2027' and other January 2027 events (Free - $25.00) are outside the events window. Joining is by application ('Apply Now').
- Career stages (2026-12-29): The Nova — Denver and Boulder Constellations says "An in-person community for accomplished founders, leaders, and culture-shaping creatives" (`founder`). Source: https://thenovaglobal.com/denver-nova-constellation/

Logo on file: `registry/logos/the-nova-denver-and-boulder-constellations.svg`.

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

- From first-touch notes (unverified): legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO, US-DC, US-MD, US-VA, US-CA, US-IL, US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

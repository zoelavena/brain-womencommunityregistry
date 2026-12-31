---
id: com-0258
type: community
name: "WiCyS Chicago Affiliate"
url: https://www.wicys.org/wicys-chicago-affiliate/
regions: [US-IL]
cities: [Chicago]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [cybersecurity, tech-leadership]
socials:
  - https://www.linkedin.com/company/women-in-cybersecurity-wicys-chicago/
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/wicys-chicago-affiliate/
    note: "Confirmed on official page (https://www.wicys.org/wicys-chicago-affiliate/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/wicys-chicago-affiliate/
    note: "Confirmed on official page (https://www.wicys.org/wicys-chicago-affiliate/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.wicys.org/wicys-chicago-affiliate/, https://www.wicys.org/events/, https://www.wicys.org/wicys-2027-sponsorship/)."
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
found_via_note: "event-first: Chicago women in cybersecurity search; WiCyS Chicago Affiliate Annual Spooky Event, Thu 29 Oct 2026, 5–8pm, free, Morningstar, 22 W Washington St, Chicago (WiCyS event page, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wicys.org/wicys-chicago-affiliate/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-chicago-affiliate/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-chicago-affiliate/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-chicago-affiliate/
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

# WiCyS Chicago Affiliate

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [affiliate page on wicys.org](https://www.wicys.org/wicys-chicago-affiliate/), its own site [chiwicys.org](https://chiwicys.org/) with its Join Us and Events pages, and the event page, opened 2026-12-16 morning): the own site says "We are a community of women, men, allies, and advocates that support the WiCyS mission to recruit, retain and advance women in cybersecurity as part of a workforce solution." Two ways to join: register with WiCyS Global and select the Chicago affiliate, or follow it on LinkedIn; also on Discord and Instagram. The affiliate page lists its leadership and links chiwicys.org (a Google Sites page). The Spooky Event was a panel on threat intelligence and security functions. A SecureWorld Chicago booth event (20 May 2026) and "The High Tea Exchange" also appear on wicys.org. Open to everyone, centres women (primary, Zoe 2026-12-10). U: membership cost, cadence.

Additional notes from backfill:
- Page lists WiCyS-wide conferences; no affiliate-specific dated events or prices captured.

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

- From first-touch notes (unverified): membership cost, cadence.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).

---
id: com-0243
type: community
name: "United Women in Business (UWIB, United Women in Business Foundation)"
url: https://www.uwibfoundation.org/
org_type: nonprofit
regions: [US-NY]
cities: ["New York City"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [student, early-career]
top_career_stage: early-career
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/uwibfoundation
  - https://www.facebook.com/UWIBFoundation
  - https://www.twitter.com/UWIBfoundation
  - https://www.linkedin.com/company/3145613/
event_platforms:
  - platform: own-site
    url: https://www.uwibfoundation.org/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.uwibfoundation.org/become-a-member
    note: "Confirmed on official page (https://www.uwibfoundation.org/become-a-member) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.uwibfoundation.org/
    note: "Confirmed on official page (https://www.uwibfoundation.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: NYC women founders Luma search; UWIB Presents: Ladies Who Launch 2026, Tue 10 Nov 2026, 6–9pm, New York, $35, sold out ([Luma page](https://luma.com/h6hybqbk), search only) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.uwibfoundation.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/about-uwib
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.uwibfoundation.org/become-a-member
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
join_url: https://www.uwibfoundation.org/become-a-member
---

# United Women in Business (UWIB, United Women in Business Foundation)

## The spill

Filed from `registry/candidates.md` (US (New York City; also a DC networking event), found 2026-12-17) during the December 2026 candidate clean-up.

V (official [homepage](https://www.uwibfoundation.org/), [events](https://www.uwibfoundation.org/events-upcoming) and [membership](https://www.uwibfoundation.org/become-a-member), opened 2026-12-17 morning): "a non-profit organization dedicated to connecting and empowering women as they excel in their careers"; "Professional & Personal development for women across all industries"; educational events, membership events and philanthropic initiatives. "Become a UWIB member for free". Events listed: Ladies Who Launch 2026 (10 Nov 2026, panel with female founders), UWIB NYC: Mats & Mochas (10 Oct 2026), Gloss & Gather in DC (11 Oct 2026), Sips & Scoops (13 Aug 2026), Central Park Picnic (12 Jul 2026), Summer Happy Hour with NY #TechWeek (2 Jun 2026), plus virtual panels and a coffee series. Women's business and professional network, not tech-specific. U: legal form details.

Additional notes from backfill:
- Homepage highlights 2027 Board of Director Elections; no prices or dated events shown.
- Career stages (2026-12-29): United Women in Business (UWIB, United Women in Business Foundation) says "inspiring and empowering women at all stages of their careers: ranging from undergraduate to graduate students" (`student`). Source: https://www.uwibfoundation.org/about-uwib
- Career stages (2026-12-29): United Women in Business (UWIB, United Women in Business Foundation) says "ranging from undergraduate to graduate students, to young professionals, female executives, entrepreneurs, and thought leaders." (`early-career`). Source: https://www.uwibfoundation.org/about-uwib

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

- From first-touch notes (unverified): legal form details.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

---
id: com-0248
type: community
name: "WE NYC (Women Entrepreneurs NYC)"
url: https://we.nyc/
regions: [US-NY]
cities: ["New York City"]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/groups/wenyc
event_platforms:
  - platform: own-site
    url: https://we.nyc/events/
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/women-entrepreneurs-nyc-we-nyc-8061499227
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/8061499227
offers:
  - type: workshops
    claim: "Weekly sessions with women entrepreneurs"
    delivered: verified
    schedule:
      frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://we.nyc/
    note: "Confirmed on official page (https://we.nyc/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
next_event:
  date: 2027-01-11
  url: https://www.eventbrite.com/e/we-connect-we-nyc-orientation-mentorship-support-tickets-2001067009292
  title: "WE Connect: WE NYC Orientation & Mentorship Support"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: We Built This Together: WE NYC Mentorship Celebration, Wed 9 Dec 2026, 5–6:30pm, Anew, New York (Eventbrite) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://we.nyc/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://we.nyc/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://we.nyc/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/we-connect-we-nyc-orientation-mentorship-support-tickets-2005716690614
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://we.nyc/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://we.nyc/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://we.nyc/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://we.nyc/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/women-entrepreneurs-nyc-we-nyc-8061499227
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
who_can_join: women-focused-open-to-all
newsletter_url: https://visitor.r20.constantcontact.com/manage/optin?v=001oO3WPVQi2L1_yH0w-QTuS8uwKtQPGwrxOTu1zhH98ilX4asWPNUoJD3e35CGSDzRtUeSHjuOiiLdGA66XgnRs9xlRv4WW5pY4peVumsNgGU%3D
---

# WE NYC (Women Entrepreneurs NYC)

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [about](https://we.nyc/about/) and [services](https://we.nyc/services/) pages and the [Eventbrite event page](https://www.eventbrite.com/e/we-built-this-together-we-nyc-mentorship-celebration-tickets-2004400778686), opened 2026-12-09 afternoon): "WE NYC (Women Entrepreneurs NYC) is an initiative based out of the New York City Department of Small Business Services". "Free services are available for Women Entrepreneurs across the five boroughs and in multiple languages." Offers WE Master workshops (funding, credit, leadership), WE Connect small-group networking and 1-on-1 sessions, and a mentorship cohort; the event page says WE NYC is launching a new mentorship platform. **Scope question:** a city government initiative, not an independent community. | **Shortlisted primary (Zoe, 2026-12-10):** women's programs run by a city government count. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- Homepage mentions free guides and tools and weekly sessions; no dated events in the window captured.
- Career stages (2026-12-29): WE NYC (Women Entrepreneurs NYC) says "WE support women entrepreneurs by connecting them to other SBS services." (`founder`). Source: https://we.nyc/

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

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

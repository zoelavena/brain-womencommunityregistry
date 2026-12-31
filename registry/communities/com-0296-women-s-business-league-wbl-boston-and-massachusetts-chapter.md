---
id: com-0296
type: community
name: "Women's Business League (WBL) — Boston and Massachusetts chapters"
url: https://womensbusinessleague.com/
regions: [US-MA, US-FL, US-GA, US-ME, US-NH, US-NC, US-SC]
cities: [Maine, "New Hampshire"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/womensbusinessleague
  - https://www.instagram.com/womensbusinessleague
  - https://www.linkedin.com/company/womensbusinessleague/
event_platforms:
  - platform: own-site
    url: https://womensbusinessleague.com/events
offers:
  - type: networking-events
    claim: "WBL Monday Morning Meeting"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womensbusinessleague.com/
    note: "Confirmed on official page (https://womensbusinessleague.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-04
  url: https://womensbusinessleague.com/event/wbl-monday-morning-meeting-11/
  title: "WBL Monday Morning Meeting"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women entrepreneurs networking search (Eventbrite listing \"New Year, New Connections!\", by Women's Business League, Thu 21 Jan 2027, Davio's Lynnfield; search only) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womensbusinessleague.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womensbusinessleague.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://womensbusinessleague.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://womensbusinessleague.com/membership-options/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://womensbusinessleague.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womensbusinessleague.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womensbusinessleague.com/the-wbl-store/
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
join_url: https://womensbusinessleague.com/the-wbl-store/
contact_url: https://womensbusinessleague.com/contact/
newsletter_url: https://favorite-hat-72811.myflodesk.com/q29lanimy2
---

# Women's Business League (WBL) — Boston and Massachusetts chapters

## The spill

Filed from `registry/candidates.md` (US (Boston and Massachusetts; also Florida, Georgia, Maine, New Hampshire, North Carolina, South Carolina and a virtual chapter), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://womensbusinessleague.com/) and [chapters](https://womensbusinessleague.com/chapters/) pages, opened 2026-12-19 morning): "Women's Business League (WBL) is a national community where women in business connect, grow, and prosper." Local, regional, online and in-person events. Upcoming on the homepage: WBL Monday Morning Meeting, Jan 4, 11am–12pm, free; Virtually Empowered – WBL Visitor Day!, Jan 21; New Year, New Connections!, Jan 21, 6–8pm, $55–$69; Power Circles, Feb 12. The chapters page lists MA chapters including Boston and Greater Boston, plus Acton/Concord, Andovers, Beverly, South Shore, Woburn and others. Also named in the mawomenleaders.org Massachusetts directory (opened). U: membership cost (the membership page URL tried returned "page can't be found").

Additional notes from backfill:
- Listed events (January and February 2027) are outside the events window: Monday Morning Meeting and Visitor Day free, "New Year, New Connections!" $55.00 - $69.00 (currency not stated). Testimonials ignored.
- Career stages (2026-12-29): Women's Business League (WBL) — Boston and Massachusetts chapters says "You get a vetted network of women business owners that you can support..." (`founder`). Source: https://womensbusinessleague.com/membership-options/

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

- From first-touch notes (unverified): membership cost (the membership page URL tried returned "page can't be found").

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA, US-FL, US-GA, US-ME, US-NH, US-NC, US-SC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

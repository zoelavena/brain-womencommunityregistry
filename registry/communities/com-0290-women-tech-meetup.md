---
id: com-0290
type: community
name: "Women Tech Meetup"
url: https://womentechmeetup.beehiiv.com/
regions: [US-CA, US-NY]
cities: ["San Francisco"]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [tech]
focus_areas: [general-tech]
offers:
  - type: networking-events
    claim: "Regular monthly event in San Francisco"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womentechmeetup.beehiiv.com/
    note: "Confirmed on official page (https://womentechmeetup.beehiiv.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Latinas in tech Bay Area search; Women Tech Meetup: 2026 Wrapped, Thu 17 Dec 2026, 5:30pm PT, San Francisco ([Luma page](https://luma.com/2026wrapped), opened) (found 2026-12-17; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womentechmeetup.beehiiv.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womentechmeetup.beehiiv.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://womentechmeetup.beehiiv.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womentechmeetup.beehiiv.com/p/before-you-go-ooo-events-investor-chats-new-reports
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
newsletter_url: https://womentechmeetup.beehiiv.com/
---

# Women Tech Meetup

## The spill

Filed from `registry/candidates.md` (US (San Francisco; events also in New York and other US cities), found 2026-12-17) during the December 2026 candidate clean-up.

V (its [newsletter site](https://womentechmeetup.beehiiv.com/) and the [Luma event page](https://luma.com/2026wrapped), opened 2026-12-17 morning): "a community of 10000 female founders and women in tech, as well as a regular monthly event held in San Francisco"; "Our meetup series spans across different cities in the USA." The Luma calendar blurb adds New York and other US cities. 2026 Wrapped: "Approval Required", ticket price 15 USD in the page data. Earlier: Impossible To Ignore, 26 May 2026 (Luma date data). Monthly newsletter (latest 8 Dec 2026). No separate website found; the newsletter site is its own page. U: membership, legal form, whether events are run by one person.

Additional notes from backfill:
- Page is a newsletter archive; post dates are newsletter dates, not event dates, so no events are counted.
- Career stages (2026-12-29): Women Tech Meetup says "Women Tech Meetup is a community of 10000 female founders and women in tech" (`founder`). Source: https://womentechmeetup.beehiiv.com/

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

- From first-touch notes (unverified): membership, legal form, whether events are run by one person.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA, US-NY]`. Previous value: `[US]` (filed 2026-12-31).

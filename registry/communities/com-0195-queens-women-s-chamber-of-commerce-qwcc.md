---
id: com-0195
type: community
name: "Queens Women's Chamber of Commerce (QWCC)"
url: https://qwcc.nyc/
org_type: nonprofit
regions: [US-NY]
cities: ["New York City", Queens]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/qwcc.nyc
  - https://www.instagram.com/qwcc__
event_platforms:
  - platform: own-site
    url: https://qwcc.nyc/events/
offers:
  - type: conference
    claim: "Annual awards and recognition programs"
    delivered: not-found
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://qwcc.nyc/, https://qwcc.nyc/events/, https://qwcc.nyc/membership/)."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Queens Women's Chamber of Commerce 14th Annual Gala: Rise Together, Impact, Fri 11 Dec 2026, Terrace On The Park, Queens (Eventbrite, opened; organized by QWCC) (found 2026-12-10; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://qwcc.nyc/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://qwcc.nyc/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://qwcc.nyc/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://qwcc.nyc/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://qwcc.nyc/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://qwcc.nyc/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://qwcc.nyc/membership/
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
join_url: https://qwcc.nyc/membership/
contact_url: https://qwcc.nyc/contact/
---

# Queens Women's Chamber of Commerce (QWCC)

## The spill

Filed from `registry/candidates.md` (US (New York City, Queens), found 2026-12-10) during the December 2026 candidate clean-up.

V (official [about page](https://qwcc.nyc/about/) and the Eventbrite page, opened 2026-12-10 morning): "a not-for-profit organization since 2013"; "the voice of the Women Owned businesses that contribute to the Queens economy"; open to business owners, aspiring entrepreneurs and professionals; membership. The gala page lists 7–11:30pm, doors at 6pm. A women's chamber, like NYWCC, so primary. U: membership cost, other events.

Additional notes from backfill:
- Career stages (2026-12-29): Queens Women's Chamber of Commerce (QWCC) says "Connecting Entrepreneurs to organizations, allies and the community to grow and strengthen their business!" (`founder`). Source: https://qwcc.nyc/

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

- From first-touch notes (unverified): membership cost, other events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

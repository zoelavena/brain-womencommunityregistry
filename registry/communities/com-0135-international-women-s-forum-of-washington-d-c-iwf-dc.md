---
id: com-0135
type: community
name: "International Women's Forum of Washington D.C. (IWF-DC)"
url: https://www.iwfdc.org/
regions: [US-DC, US-VA]
cities: [Washington, "Arlington address"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/iwf.dc
  - https://www.instagram.com/iwfdc
  - https://www.linkedin.com/company/iwf-dc/
event_platforms:
  - platform: own-site
    url: https://www.iwfdc.org/events/
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.iwfdc.org/
    note: "Confirmed on official page (https://www.iwfdc.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: washingtonwomenleaders.org DC directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.iwfdc.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.iwfdc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.iwfdc.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.iwfdc.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.iwfdc.org/members/?referrer=/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.iwfdc.org/photo-gallery/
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
org_type: nonprofit
join_url: https://www.iwfdc.org/membership/
contact_url: https://www.iwfdc.org/contact-us/
---

# International Women's Forum of Washington D.C. (IWF-DC)

## The spill

Filed from `registry/candidates.md` (US (Washington, DC; Arlington address), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://www.iwfdc.org/), opened 2026-12-23 morning through the page reader): "comprised of more than 250 leading women in politics, business, law, government, medicine, industry, technology, the arts and sciences." Upcoming: NoVA Book Club January 12; Maryland Book Club January 30; information session January 5 for a 2027 retreat. U: how members join, cost. Borderline: senior-leader membership, like Women's Forum of New York and IWF Massachusetts.

Additional notes from backfill:
- Mentions an information session for the 2027 retreat. No prices or dated events shown.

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

- From first-touch notes (unverified): how members join, cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-DC, US-VA]`. Previous value: `[US]` (filed 2026-12-31).

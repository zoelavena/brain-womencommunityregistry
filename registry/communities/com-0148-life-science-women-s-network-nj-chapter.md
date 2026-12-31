---
id: com-0148
type: community
name: "Life Science Women's Network — NJ Chapter"
url: https://lifesciwomen.org/
org_type: chapter
regions: [US-NJ]
cities: [Princeton]
reach: local
format: in-person
cost_model: unverified
career_stages: [student]
top_career_stage: student
sectors: [stem]
focus_areas: [science-research]
event_platforms:
  - platform: own-site
    url: https://lifesciwomen.org/about_the_network/webinars/
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: members-only
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lifesciwomen.org/
    note: "Confirmed on official page (https://lifesciwomen.org/) on 2026-12-31, gated behind membership/portal."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lifesciwomen.org/about_the_network/webinars/
    note: "Confirmed on official page (https://lifesciwomen.org/about_the_network/webinars/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-12-03
      title: "Life Science Women's Network New Jersey Chapter Hosted by Princeton Innovation Center BioLabs"
      url: https://luma.com/7bu2m49a
      city: Princeton
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Luma women founders New Jersey event search (Life Science Women's Network - NJ Chapter Inaugural Event) (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lifesciwomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://lifesciwomen.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/7bu2m49a
    kind: event-listing
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://lifesciwomen.org/about_the_network/memberships/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://lifesciwomen.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lifesciwomen.org/about_the_network/webinars/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lifesciwomen.org/lswn-events/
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
---

# Life Science Women's Network — NJ Chapter

## The spill

Filed from `registry/candidates.md` (US (New Jersey: New Brunswick, Princeton), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [LSWN homepage](https://lifesciwomen.org/) and Luma chapter event pages [inaugural event](https://luma.com/tegueg4j) and [December 3, 2026 meeting](https://luma.com/7bu2m49a), opened 2026-12-27 morning): LSWN is "A global life science network for women."; members get reduced passes for the Annual Life Science Women's Conference, directory, webinars. The inaugural event page: "hosting the newest Chapter of the Life Science Women's Network in New Jersey", hosted by the New Jersey Innovation Hub, New Brunswick, sold out. Chapter meeting Thursday, December 3, 2026, Princeton Innovation Center BioLabs. Likely chapter of LSWN. Life sciences, like Women In Bio chapters already listed. U: chapter page of its own, dues.

Additional notes from backfill:
- Likely chapter of LSWN. The inaugural event on Luma (https://luma.com/tegueg4j) shows no date. No dues shown.
- Career stages (2026-12-29): Life Science Women's Network — NJ Chapter says "a Founding Membership and a Student Membership." (`student`). Source: https://lifesciwomen.org/about_the_network/memberships/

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

- From first-touch notes (unverified): chapter page of its own, dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).

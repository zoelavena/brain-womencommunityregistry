---
id: com-0149
type: community
name: "Life Science Women's Network — Philadelphia chapter"
url: https://lifesciwomen.org/
org_type: chapter
regions: [US-PA]
cities: [Philadelphia]
reach: local
format: in-person
cost_model: unverified
who_can_join: women-focused-open-to-all
career_stages: [student]
top_career_stage: student
sectors: [stem]
focus_areas: [science-research]
event_platforms:
  - platform: Luma
    url: https://luma.com/huy2iha4
  - platform: own-site
    url: https://lifesciwomen.org/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lifesciwomen.org/events/
    note: "Confirmed on official page (https://lifesciwomen.org/events/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-10-20
      title: "Life Science Women's Network - Philadelphia Chapter Inaugural Event"
      url: https://luma.com/huy2iha4
      city: Philadelphia
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Luma Philadelphia women in tech event search (Life Science Women's Network - Philadelphia Chapter Inaugural Event) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lifesciwomen.org/
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://luma.com/huy2iha4
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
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
  - url: https://luma.com/huy2iha4
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lifesciwomen.org/events/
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

# Life Science Women's Network — Philadelphia chapter

## The spill

Filed from `registry/candidates.md` (US (Philadelphia), found 2026-12-28) during the December 2026 candidate clean-up.

V (Luma [inaugural event](https://luma.com/huy2iha4) and official [LSWN homepage](https://lifesciwomen.org/), opened 2026-12-28 morning): "celebrating the newest chapter of the Life Science Women's Network in PA", hosted by BioLabs for Advanced Therapeutics Philadelphia, 601 Walnut St. Tuesday, October 20, 4:00–7:00 PM; the page says the event ended 69 days before this check, so 2026. Welcomes "Professionals of all genders in life sciences". LSWN homepage: "A global life science network for women." Likely chapter of LSWN. Sister row: Life Science Women's Network NJ Chapter.

Additional notes from backfill:
- Likely chapter of LSWN. The Luma page shows Tuesday, October 20 and says the event ended 69 days before this check, so 2026. LSWN events page listed no upcoming events and no Philadelphia event among the latest past events shown.
- Career stages (2026-12-29): Life Science Women's Network — Philadelphia chapter says "a Founding Membership and a Student Membership." (`student`). Source: https://lifesciwomen.org/about_the_network/memberships/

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).

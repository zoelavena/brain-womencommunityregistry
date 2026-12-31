---
id: com-0244
type: community
name: "UpWiSE (Upstate Women in Software Engineering)"
url: https://upwisesc.org
regions: [US]
cities: ["Upstate South Carolina"]
reach: local
format: in-person
cost_model: unverified
career_stages: [career-changer]
sectors: [tech, stem]
focus_areas: [software-engineering]
socials:
  - https://github.com/UpstateWomenInSoftwareEngineering
  - https://www.linkedin.com/groups/13069092/
  - https://www.facebook.com/upwisesc
  - https://x.com/UpWiSESC
  - https://www.instagram.com/upwisesc
  - https://bsky.app/profile/upwise.bsky.social
event_platforms:
  - platform: "Luma"
    url: https://luma.com/upwisesc
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: unchecked
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-19
  url: https://luma.com/pn36gl99
  title: "UpWiSE Quarterly Community Meeting (Virtual)"
status: unverified
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: WWCode legacy list (gravitytrope/wwcode-legacygroups), Women Who Code Greenville spinoff (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://upwisesc.org
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://upwisesc.org
    kind: official-site
    accessed: 2026-12-27
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://luma.com/upwisesc
    kind: event-listing
    accessed: 2026-12-27
    supports: ["next_event"]
    verified_by: assistant
  - url: https://upwisesc.org
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://upwisesc.org
    kind: official-site
    accessed: 2026-12-29
    supports: ["career_stages"]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# UpWiSE (Upstate Women in Software Engineering)

## The spill

Filed from `registry/candidates.md` (US (Upstate South Carolina), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://upwisesc.org/), opened 2026-12-24): "builds confidence, community, and careers in South Carolina's tech industry"; "We are community-driven"; meetups, workshops, projects, mentorship and career guidance; a "Join Today" link. U: cost and upcoming dates.

Additional notes from backfill:
- Page describes workshops, projects and mentorship; no prices or dated events.
- Career stages (2026-12-29): UpWiSE (Upstate Women in Software Engineering) says "Whether you're exploring a career change, looking for your people, or just curious, you're welcome here." (`career-changer`). Source: https://upwisesc.org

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): cost and upcoming dates.

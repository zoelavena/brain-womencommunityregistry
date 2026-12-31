---
id: com-0261
type: community
name: "WiCyS Silicon Valley Affiliate"
url: https://www.wicyssiliconvalley.org/
regions: [US-CA]
reach: provincial-state
format: hybrid
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, cybersecurity]
event_platforms:
  - platform: own-site
    url: https://www.wicyssiliconvalley.org/events
  - platform: Luma
    url: https://lu.ma/wicys_sv
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicyssiliconvalley.org/
    note: "Confirmed on official page (https://www.wicyssiliconvalley.org/) on 2026-12-31."
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Bay Area women in cybersecurity search; \"AI, 0-Days in the New Era of Vulnerability Management\", Cisco + WiCyS Evening Reception, Thu 12 Nov 2026 (its events page) (found 2026-12-11; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wicyssiliconvalley.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicyssiliconvalley.org/events
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicyssiliconvalley.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicyssiliconvalley.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/wicys_sv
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
org_type: chapter
join_url: https://www.wicyssiliconvalley.org/join
---

# WiCyS Silicon Valley Affiliate

## The spill

Filed from `registry/candidates.md` (US (Silicon Valley and San Francisco), found 2026-12-11) during the December 2026 candidate clean-up.

V (official [homepage](https://www.wicyssiliconvalley.org/) and [events page](https://www.wicyssiliconvalley.org/events), opened 2026-12-11 morning): "a regional affiliate of the national WiCyS organization"; in-person and virtual events and online career resources. 2026 events included a Zero Trust for AI evening at Cloudflare's San Francisco office (Thu 29 Oct) and a joint lightning-talk night with Silicon Valley ISSA (Tue 20 Oct). "Our 2027 calendar of events is under development now"; upcoming events are posted on Luma (not opened). U: cost, membership terms. A local affiliate like WiCyS NY Metro.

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

- From first-touch notes (unverified): cost, membership terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).

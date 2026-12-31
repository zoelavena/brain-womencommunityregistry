---
id: com-0260
type: community
name: "WiCyS NY Metro Affiliate"
url: https://www.wicys.org/event/financial-services-ai-security-forum/
regions: [US]
cities: ["New York"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, cybersecurity]
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Financial Services AI Security Forum, Wed 9 Dec 2026, New York Hilton Midtown (WiCyS event page) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wicys.org/event/financial-services-ai-security-forum/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wicys.org/event/financial-services-ai-security-forum/
    kind: official-site
    accessed: 2026-12-27
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: ["next_event"]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# WiCyS NY Metro Affiliate

## The spill

Filed from `registry/candidates.md` (US (New York metro), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [WiCyS event page](https://www.wicys.org/event/financial-services-ai-security-forum/), opened 2026-12-09 afternoon): "WiCyS NY Metro Affiliate is a Proud Partner of the Financial Services AI Security Forum"; tagged for mid- and senior-career levels. U: the affiliate's own page, how to join and cost (global membership pages returned 403 in an earlier run). Parent would be WiCyS (Women in CyberSecurity), as for WiCyS Western Canada.

Additional notes from backfill:
- The listed page is a WiCyS event page showing WiCyS-wide conference navigation; no affiliate-specific prices or dated events captured.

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
- From first-touch notes (unverified): the affiliate's own page, how to join and cost (global membership pages returned 403 in an earlier run).

---
id: com-0041
type: community
name: "WiCyS Western Canada Affiliate"
url: https://www.wicys.org/wicys-western-canada-affiliate/
regions: [CA]
reach: international
cost_model: unverified
focus_areas: [cybersecurity]
socials:
  - https://www.youtube.com/@wicyswesterncanada4523
  - https://www.instagram.com/wicys_westerncanada
  - https://www.twitter.com/CanadaWicys
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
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
found_via: web-search
found_via_note: "Found on 2026-12-06; filed from candidates.md during December 2026 clean-up."
sources:
  - url: https://www.wicys.org/wicys-western-canada-affiliate/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-canada-affiliate/
    kind: official-site
    accessed: 2026-12-27
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: ["next_event"]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-canada-affiliate/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# WiCyS Western Canada Affiliate

## The spill

Filed from `registry/candidates.md` (CA (western; Alberta not verified), found 2026-12-06) during the December 2026 candidate clean-up.

Official WiCyS affiliate page opened, but it is thin (affiliate email and a leadership list). Join path and cost unverified: global membership/join URLs returned 403. Cities and whether the affiliate is Alberta-only are unverified. If filed, officer names stay out of the record. Parent would be WiCyS Global.

Additional notes from backfill:
- Page lists WiCyS-wide conferences and career fairs, none tied to the Western Canada affiliate with a date.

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
- From first-touch notes (unverified): global membership/join URLs returned 403.

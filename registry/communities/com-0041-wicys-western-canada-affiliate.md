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
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/wicys-western-canada-affiliate/
    note: "Confirmed on official page (https://www.wicys.org/wicys-western-canada-affiliate/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
status: active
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
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-canada-affiliate/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-western-canada-affiliate/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-2027-sponsorship/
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
org_type: chapter
format: hybrid
who_can_join: women-focused-open-to-all
join_url: https://www.wicys.org/benefits/
contact_url: https://www.wicys.org/contact/
newsletter_url: https://www.wicys.org/subscribe/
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

- From first-touch notes (unverified): global membership/join URLs returned 403.

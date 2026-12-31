---
id: com-0165
type: community
name: "NAWBO Greater Raleigh chapter"
url: https://nawbo-raleigh.org/
org_type: chapter
regions: [US-NC]
cities: [Raleigh]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/nawbo_gr
  - https://www.twitter.com/NAWBO_GR
  - https://www.facebook.com/NAWBOGreaterRaleigh
event_platforms:
  - platform: own-site
    url: https://nawbo-raleigh.org/meetinginfo.php
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo-raleigh.org/
    note: "Confirmed on official page (https://nawbo-raleigh.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbo-raleigh.org/
    note: "Confirmed on official page (https://nawbo-raleigh.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-28
  city: Raleigh
  url: http://www.ncsuclub.com
  title: "Unlocking Business Growth Through LinkedIn"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: raleighwomenleaders.org North Carolina directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbo-raleigh.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/meetinginfo.php
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo-raleigh.starchapter.com/meetinginfo.php
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbo-raleigh.org/Subscribe_to_Our_Newsletter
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
join_url: https://nawbo-raleigh.org/content.php?page=join
contact_url: https://nawbo-raleigh.org/form.php?form_id=14
newsletter_url: https://nawbo-raleigh.org/Subscribe_to_Our_Newsletter
---

# NAWBO Greater Raleigh chapter

## The spill

Filed from `registry/candidates.md` (US (Raleigh), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://nawbo-raleigh.org/), opened 2026-12-20 morning): "For more than 40 years, NAWBO Greater Raleigh has been the area's premier member-based organization for business acceleration resources, leadership development opportunities and inspiring programs that empower, equip and propel women business owners". Power Circles. The page says it is "in preview mode" and must be published to be live. Known family: NAWBO Austin and NAWBO-SFBA are rows. U: membership cost, dated events.

Additional notes from backfill:
- Homepage shows no prices or dated events.
- Career stages (2026-12-29): NAWBO Greater Raleigh chapter says "a professional member-based organization that empowers women business owners" (`founder`). Source: https://nawbo-raleigh.org/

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

- From first-touch notes (unverified): membership cost, dated events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

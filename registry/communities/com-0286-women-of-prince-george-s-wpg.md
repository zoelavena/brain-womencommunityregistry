---
id: com-0286
type: community
name: "Women of Prince George's (WPG)"
url: https://womenofpg.com/
regions: [US-MD]
reach: provincial-state
format: in-person
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/WomenofPrinceGeorges
  - https://www.instagram.com/womenofprincegeorges
  - https://x.com/womenofpgeorges
event_platforms:
  - platform: own-site
    url: https://womenofpg.com/events/
  - platform: own-site
    url: https://womenofpg.com/upcoming-events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://womenofpg.com/
    note: "Confirmed on official page (https://womenofpg.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-29
  url: https://womenofpg.com/events/jump-start-your-business-government-procurement-seminar/
  title: "Jump Start Your Business Government Procurement Seminar"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: washingtonwomenleaders.org DC directory and mdwomenleaders.org Maryland directory (opened) (found 2026-12-23; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://womenofpg.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://womenofpg.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://womenofpg.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://womenofpg.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://womenofpg.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://womenofpg.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenofpg.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://womenofpg.com/upcoming-events/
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
contact_url: https://womenofpg.com/contact/
newsletter_url: https://womenofpg.com/newsletter-archives/
---

# Women of Prince George's (WPG)

## The spill

Filed from `registry/candidates.md` (US (Prince George's County, Maryland), found 2026-12-23) during the December 2026 candidate clean-up.

V (official [homepage](https://womenofpg.com/), opened 2026-12-23 morning through the page reader): "Women of Prince George's is the foremost professional resource for established entrepreneurs and businesswomen in the Greater Prince George's area." "Today, we proudly celebrate 17 years of providing educational events, meaningful connections, and opportunities for women and men throughout our community." Hosts a Women's Conference and Community Leaders Awards (directory). U: cost, dated events.

Additional notes from backfill:
- Homepage shows no prices or dated events.
- Career stages (2026-12-29): Women of Prince George's (WPG) says "professional resource for established entrepreneurs and businesswomen in the Greater Prince George's area." (`founder`). Source: https://womenofpg.com/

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

- From first-touch notes (unverified): cost, dated events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MD]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

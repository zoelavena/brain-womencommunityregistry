---
id: com-0170
type: community
name: "NAWBO Silicon Valley"
url: https://www.nawbo-sv.org/
regions: [US-CA]
reach: international
format: hybrid
cost_model: unverified
career_stages: [executive, founder]
focus_areas: [general-tech]
top_career_stage: executive
access:
  join_route: application
  waitlist: open
socials:
  - https://www.facebook.com/NawboSV
  - https://www.linkedin.com/company/nawbo-sv/
  - https://www.instagram.com/nawbo_sv
  - https://x.com/nawbosv
event_platforms:
  - platform: own-site
    url: https://www.nawbo-sv.org/events/
offers:
  - type: networking-events
    claim: "Community events or programs described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nawbo-sv.org/
    note: "Confirmed on official page (https://www.nawbo-sv.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-12
  url: https://www.nawbo-sv.org/event/network-it-2/
  title: "NetWORK It!"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: cawomenleaders.org California directory (opened) (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nawbo-sv.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/about-overview/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nawbo-sv.org/event-expectations/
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
join_url: https://www.nawbo-sv.org/membership-information/
contact_url: https://www.nawbo-sv.org/contact/
newsletter_url: https://www.loom.com/share/e03bafde817f4c8aaca90933c94239df?sid=0a8bc956-2ec8-4735-a21e-9260b462a159
---

# NAWBO Silicon Valley

## The spill

Filed from `registry/candidates.md` (US (Silicon Valley / Santa Clara County, CA), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [homepage](https://www.nawbo-sv.org/), opened 2026-12-22 morning): "Creating wealth, producing leaders and influencing the global community." A 12-month program for women business owners generating $250,000 to $999,999 in annual revenue; programs at the Stanford Graduate School of Business. "New NAWBO Virtual Membership! Just $250" (national). Upcoming: NetWORK It!, January 12, 2027; NAWBO Empower Hour, January 14, 2027; The Power of Appreciation, January 19, 2027. U: chapter dues.

Additional notes from backfill:
- A 12-month program for women business owners generating $250,000 to $999,999 in annual revenue invites readers to 'Join the 2027 Waitlist' and 'Submit Application'. Listed events are in January 2027, outside the events window.
- Career stages (2026-12-29): NAWBO Silicon Valley says "destination association for CEOs, entrepreneurs and executive officers of diverse, women-owned businesses." (`executive`). Source: https://www.nawbo-sv.org/about-overview/
- Career stages (2026-12-29): NAWBO Silicon Valley says "supports and empowers women business owners." (`founder`). Source: https://www.nawbo-sv.org/about-overview/

Logo on file: `registry/logos/nawbo-silicon-valley.png`.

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

- From first-touch notes (unverified): chapter dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

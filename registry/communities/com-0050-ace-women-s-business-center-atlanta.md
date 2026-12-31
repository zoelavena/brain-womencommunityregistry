---
id: com-0050
type: community
name: "ACE Women's Business Center Atlanta"
url: https://aceloans.org/wbc-atlanta/
regions: [US-GA]
cities: [Atlanta]
reach: local
format: in-person
cost_model: free
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  capacity: 30
socials:
  - https://www.facebook.com/ACEWBCATL
  - https://www.instagram.com/acewbc
event_platforms:
  - platform: own-site
    url: https://aceloans.org/wbc-atlanta/
offers:
  - type: networking-events
    claim: "Monthly Coffee Power Hour"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aceloans.org/wbc-atlanta/
    note: "Confirmed on official page (https://aceloans.org/wbc-atlanta/) on 2026-12-31."
  - type: workshops
    claim: "On-demand webinars"
    delivered: verified
    schedule:
      frequency: on-demand
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aceloans.org/wbc-atlanta/
    note: "Confirmed on official page (https://aceloans.org/wbc-atlanta/) on 2026-12-31."
  - type: peer-circles
    claim: "Women-Owned Small Business Cohort Series"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aceloans.org/who-we-are/
    note: "Confirmed on official page (https://aceloans.org/who-we-are/) on 2026-12-31."
  - type: career-coaching
    claim: "ACE Annual Speed Coaching"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://aceloans.org/wbc-atlanta/
    note: "Confirmed on official page (https://aceloans.org/wbc-atlanta/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Atlanta women's business center search; Holiday Networking Luncheon, Tue 15 Dec 2026, 11am–2pm, sold out (its event list, opened) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://aceloans.org/wbc-atlanta/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://aceloans.org/wbc-atlanta/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://aceloans.org/wbc-atlanta/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://aceloans.org/wbc-atlanta/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://aceloans.org/wbc-atlanta/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://aceloans.org/news-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://aceloans.org/events/grow-your-rural-small-business-with-federal-contracting-the-sba-hubzone-program-2/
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
org_type: nonprofit
join_url: https://aceloans.org/join-our-newsletter/
contact_url: https://aceloans.org/contact-ace/
newsletter_url: https://aceloans.org/join-our-newsletter/
---

# ACE Women's Business Center Atlanta

## The spill

Filed from `registry/candidates.md` (US (Atlanta), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [page](https://aceloans.org/wbc-atlanta/), opened 2026-12-15): "Funded in part through a cooperative agreement with the U.S. Small Business Administration"; "a specific focus on empowering women at all stages of planning, implementation, and growth"; one-on-one coaching, workshops, a start-up hub, on-demand webinars, services in English and Spanish; "Launch HER: From Vision to LLC" for 30 participants. SBA-funded women's business centre, primary. U: cost.

Additional notes from backfill:
- Launch HER: From Vision to LLC: selected participants get guidance "at no cost"; "Space is limited to 30 participants." Listed events are in January 2027, outside the events window. A "Bi-Annual" series is named; its meaning (twice a year or every two years) is not stated.
- Career stages (2026-12-29): ACE Women's Business Center Atlanta says "Access to Capital for Entrepreneurs" (`founder`). Source: https://aceloans.org/wbc-atlanta/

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-GA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

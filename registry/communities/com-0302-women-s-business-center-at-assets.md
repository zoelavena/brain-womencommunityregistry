---
id: com-0302
type: community
name: "Women’s Business Center at ASSETS"
url: https://assetspa.org/womens-business-center/
regions: [US-PA]
cities: [Lancaster]
reach: local
format: hybrid
cost_model: paid
price_tiers:
  - name: "Discovery Meetings"
    kind: program-fee
    amount: 0
    period: per-event
    includes: "Free 30-minute session; currency not stated"
    basis: claimed
  - name: "Idea Incubator"
    kind: program-fee
    amount: 350
    period: per-event
    includes: "2026 course fee due before class begins; scholarship or payment plan available on request; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
who_can_join: women-focused-open-to-all
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://assetspa.org/calendar/
offers:
  - type: networking-events
    claim: "Discovery Meetings"
    delivered: verified
    schedule:
      frequency: on-demand
      session_length: "30 minutes"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://assetspa.org/womens-business-center/
    note: "Confirmed on official page (https://assetspa.org/womens-business-center/) on 2026-12-31."
  - type: networking-events
    claim: "Idea Incubator"
    delivered: verified
    schedule:
      frequency: annual
      session_length: "2.5 hours"
    program_structure:
      intake: "2026 applications 2026-04-03 to 2026-04-24; applicants notified by 2026-05-01; applications closed"
      pairing: group
      meeting_frequency: weekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://assetspa.org/womens-business-center/
    note: "Confirmed on official page (https://assetspa.org/womens-business-center/) on 2026-12-31."
  - type: workshops
    claim: Seminars
    delivered: verified
    schedule:
      frequency: not-stated
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://assetspa.org/womens-business-center/
    note: "Confirmed on official page (https://assetspa.org/womens-business-center/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-30
  coverage: partial
  events:
    - date: 2026-06-03
      title: "Idea Incubator 2026 classes (first weekly class; ran to 2026-08-05)"
      url: https://assetspa.org/entrepreneur-training/ideaincubator/
      city: Lancaster
next_event:
  date: 2027-01-14
  url: https://assetspa.org/event/10-steps-to-startup-2027/
  title: "10 Steps to Startup | Online"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: pawomenleaders.org Pennsylvania directory (opened); also an Eventbrite workshop listing in search (found 2026-12-30; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://assetspa.org/womens-business-center/
    kind: official-site
    accessed: 2026-12-30
    supports: [offers]
    verified_by: assistant
  - url: https://assetspa.org/womens-business-center/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://assetspa.org/calendar/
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
contact_url: https://assetspa.org/contact/
---

# Women’s Business Center at ASSETS

## The spill

Filed from `registry/candidates.md` (US (Lancaster, PA), found 2026-12-30) during the December 2026 candidate clean-up.

V (official [Women’s Business Center page](https://assetspa.org/womens-business-center/), [Idea Incubator page](https://assetspa.org/entrepreneur-training/ideaincubator/) and [10 Steps to Startup event page](https://assetspa.org/event/10-steps-to-startup-2027/), opened 2026-12-30 morning): hosted by ASSETS in partnership with, and funded in part by, the U.S. Small Business Administration. Supports women entrepreneurs and is open to all entrepreneurs. Offers free 30-minute Discovery Meetings, seminars and bootcamps, and an annual 12-week Idea Incubator course ($350 in 2026; scholarships or payment plans on request). Next hosted event: 10 Steps to Startup, online, 14 Jan 2027. U: next event price, cancellation terms. SBA women's business centre; primary candidate (proposed).

Additional notes from backfill:
- Program of ASSETS Lancaster, part of the nationwide network of Women’s Business Centers. Idea Incubator: participants must have a business idea or own a start-up. The calendar also lists 2027-03-11, How to Get Certified as a Women’s Business Enterprise (WBE) online.
- Social accounts on the pages belong to the host organization as a whole and were not recorded as accounts of this program.

Logo on file: `registry/logos/womens-business-center-at-assets.svg`.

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

- From first-touch notes (unverified): next event price, cancellation terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

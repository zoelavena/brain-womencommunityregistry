---
id: com-0301
type: community
name: "Women, Work, & Calling — Professional Women's Network (PWN)"
url: https://www.womenworkandcalling.com/in-colorado
regions: [US-CO]
format: in-person
cost_model: free
price_tiers:
  - name: "Spring small group"
    kind: program-fee
    amount: 0
    includes: "Groups are free"
    basis: claimed
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.womenworkandcalling.com/webinars-26
offers:
  - type: networking-events
    claim: "Small groups (5-6 weeks)"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      duration: "5-6 weeks"
      intake: "Spring 2027, week of February 15th through late March"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenworkandcalling.com/in-colorado
    note: "Confirmed on official page (https://www.womenworkandcalling.com/in-colorado) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: denverwomenleaders.org Colorado directory (opened) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenworkandcalling.com/in-colorado
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenworkandcalling.com/in-colorado
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womenworkandcalling.com/in-colorado
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenworkandcalling.com/webinars-26
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenworkandcalling.com/leadership-summit
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0301-coh-001
    name: "Small groups (5-6 weeks)"
    kind: program
    dates_note: "Spring 2027, week of February 15th through late March"
    cycle_status: unknown
    source_url: https://www.womenworkandcalling.com/in-colorado
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
contact_url: https://www.womenworkandcalling.com/contact-26
newsletter_url: https://www.womenworkandcalling.com/contact-26
---

# Women, Work, & Calling — Professional Women's Network (PWN)

## The spill

Filed from `registry/candidates.md` (US (metro Denver and the Front Range), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [In Colorado page](https://www.womenworkandcalling.com/in-colorado), opened 2026-12-20 morning): locally based, in-person gatherings "around faith, work, and calling", through a Professional Women's Network, meetups and coworking days. PWN offers "an evening of relationship-building, biblical insight, and encouragement"; "PWN isn't a typical networking event." The page shows "2027 COMING SOON". U: cost, dated events. Borderline: a faith-based ministry's professional network.

Logo on file: `registry/logos/women-work-and-calling-professional-womens-network-pwn.png`.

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

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

---
id: com-0266
type: community
name: "WISE Women's Business Center"
url: https://wisecenter.org/
regions: [US-NY]
cities: ["Syracuse / Central New York"]
reach: local
format: hybrid
cost_model: free
price_tiers:
  - name: "Business counseling"
    kind: program-fee
    amount: 0
    includes: "'no-cost, personalized business counseling'"
    basis: claimed
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/WiseWBC
  - https://www.instagram.com/wise_wbc
  - https://www.linkedin.com/company/wise-womens-business-center/
event_platforms:
  - platform: own-site
    url: https://wisecenter.org/calendar/
  - platform: own-site
    url: https://wisecenter.org/event-calendar/
offers:
  - type: networking-events
    claim: "Building Blocks for Starting Your Business"
    delivered: verified
    schedule:
      frequency: biweekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wisecenter.org/
    note: "Confirmed on official page (https://wisecenter.org/) on 2026-12-31."
  - type: networking-events
    claim: "Accelerate: Business Plan Intensive"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "Fall 2026 classes start September 24; application for Spring '27 cohort opens in February 2027"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wisecenter.org/
    note: "Confirmed on official page (https://wisecenter.org/) on 2026-12-31."
  - type: networking-events
    claim: "Accelerate: Financial Management Series"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "Spring 2027 cohort starts in March"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wisecenter.org/
    note: "Confirmed on official page (https://wisecenter.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
next_event:
  date: 2027-01-12
  url: https://wisecenter.org/event/wise-womens-business-center-orientation-5/
  title: "WISE Women’s Business Center Orientation"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: albanywomenleaders.org New York directory (opened) (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wisecenter.org/the-center/
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://wisecenter.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://wisecenter.org/calendar/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://wisecenter.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://wisecenter.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://wisecenter.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wisecenter.org/calendar/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wisecenter.org/resources/plan-your-business/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0266-coh-001
    name: "Accelerate: Business Plan Intensive"
    kind: program
    dates_note: "Fall 2026 classes start September 24; application for Spring '27 cohort opens in February 2027"
    cycle_status: unknown
    source_url: https://wisecenter.org/programs/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0266-coh-002
    name: "Accelerate: Financial Management Series"
    kind: program
    dates_note: "Spring 2027 cohort starts in March"
    cycle_status: unknown
    source_url: https://wisecenter.org/programs/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
contact_url: https://wisecenter.org/contact/
newsletter_url: https://wisecenter.org/subscribe/
---

# WISE Women's Business Center

## The spill

Filed from `registry/candidates.md` (US (Syracuse / Central New York), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [homepage](https://wisecenter.org/), [The Center](https://wisecenter.org/the-center/) and [programs](https://wisecenter.org/programs/), opened 2026-12-26 morning): "Supporting CNY's Women Business Owners"; founded in 2002 as an initiative of Syracuse University's Whitman School; "one of more than 150 Women's Business Centers nationwide, funded in part by the U.S. Small Business Administration (SBA)". Offers: "no-cost, personalized business counseling", training programs, state certification assistance, WISE Connect Sessions, client directory. Accelerate: Business Plan Intensive, a 10-session program, Fall 2026 classes start September 24; Accelerate: Financial Management, five-part online series, Spring 2027 cohort starts in March; Building Blocks for Starting Your Business, "Offered twice a month". SBA-funded women's business centre (primary per Zoe, 2026-12-10). U: dated events (event calendar URL returned 404).

Additional notes from backfill:
- "Building Blocks" is "Offered twice a month", recorded as biweekly. Business Plan Intensive is "A hands-on, 10-session program"; Financial Management is a "five-part online series". No dated events shown; event calendar URL returned 404.
- Career stages (2026-12-29): WISE Women's Business Center says "WISE Women's Business Center – Supporting CNY's Women Business Owners" (`founder`). Source: https://wisecenter.org/

Logo on file: `registry/logos/wise-womens-business-center.png`.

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

- From first-touch notes (unverified): dated events (event calendar URL returned 404).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

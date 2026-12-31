---
id: com-0159
type: community
name: "Morris County Chamber — Women in Business Program"
url: https://www.morrischamber.org/women-in-business-program.html
regions: [US-NJ]
reach: provincial-state
cost_model: paid
price_tiers:
  - name: "Women in Business Forum"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'These meetings are free for Chamber members to attend'"
    basis: claimed
  - name: "WIB Mastermind 2027, five sessions"
    kind: program-fee
    amount: 175
    includes: "'Five Powerful Sessions for $175'; currency not stated"
    basis: claimed
  - name: "WIB Mastermind 2027, early application"
    kind: program-fee
    amount: 150
    includes: "'Apply by Jan 8 & Save $25: 5 Sessions for $150'; currency not stated"
    basis: claimed
career_stages: [founder]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  asks_for: "WIB Mastermind 2027 application, apply by January 18; 'Morris County Chamber Members'; applications reviewed for category exclusivity"
  capacity: "'only 14 seats available , one per business category'"
event_platforms:
  - platform: own-site
    url: https://web.morrischamber.org/events?oe=true
offers:
  - type: conference
    claim: "Women in Business Forum"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.morrischamber.org/women-in-business-program.html
    note: "Confirmed on official page (https://www.morrischamber.org/women-in-business-program.html) on 2026-12-31."
  - type: peer-circles
    claim: "WIB Mastermind 2027"
    delivered: verified
    schedule:
      frequency: cohort-based
    program_structure:
      cohort_size: 14
      intake: "five virtual sessions, Jan 26 to May 25; apply by January 18"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.morrischamber.org/women-in-business-program.html
    note: "Confirmed on official page (https://www.morrischamber.org/women-in-business-program.html) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed as six rows: Morris Chamber Women in Business Program, Executive Round Table, Women in Business Mastermind, two Women in Business Speaker Series rows and Women in Golf (found 2026-12-27; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.morrischamber.org/women-in-business-program.html
    kind: official-site
    accessed: 2026-12-27
    supports: [offers]
    verified_by: assistant
  - url: https://www.morrischamber.org/public-policy-series.html
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.morrischamber.org/women-in-business-program.html
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.morrischamber.org/women-in-business-program.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.morrischamber.org/wibeventcommittee.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.morrischamber.org/signature-events--programs.html
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0159-coh-001
    name: "WIB Mastermind 2027"
    kind: program
    dates_note: "five virtual sessions, Jan 26 to May 25; apply by January 18"
    cycle_status: unknown
    source_url: https://www.morrischamber.org/wibmastermind.html
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
org_type: nonprofit
format: hybrid
join_url: https://www.morrischamber.org/premiermembers.html
---

# Morris County Chamber — Women in Business Program

## The spill

Filed from `registry/candidates.md` (US (Florham Park / Morris County, NJ), found 2026-12-27) during the December 2026 candidate clean-up.

V (official [Women in Business Program page](https://www.morrischamber.org/women-in-business-program.html) and [WIB Mastermind page](https://www.morrischamber.org/wibmastermind.html), opened 2026-12-27 morning): "a collaborative, innovative and empowering network that inspires and supports professional women". Program includes Monthly Forum, networking luncheons, Women in Golf Program, Executive Round Table ("women at executive levels of leadership in an intimate forum") and WIB Mastermind ("Peer-to-Peer discussion and support for female entrepreneurs"). "The Women in Business Forum is open to female chamber members and meets on the third Thursday of every month"; "free for Chamber members to attend". WIB Mastermind 2027: five virtual sessions (Jan 26, Feb 23, Mar 23, Apr 27, May 25), "Five Powerful Sessions for $175", early application $150, 14 seats, chamber members. One row for the program and its parts. Chamber women's network. U: speaker series dates.

Additional notes from backfill:
- Executive Round Table is for "women at executive levels of leadership". Forum meets third Thursday monthly and is open to female chamber members. top_career_stage reflects the Executive Round Table.
- Career stages (2026-12-29): Morris County Chamber — Women in Business Program says "Peer-to-Peer discussion and support for female entrepreneurs" (`founder`). Source: https://www.morrischamber.org/women-in-business-program.html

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

- From first-touch notes (unverified): speaker series dates.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

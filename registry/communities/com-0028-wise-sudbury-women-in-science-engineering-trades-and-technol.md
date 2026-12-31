---
id: com-0028
type: community
name: "WISE Sudbury (Women in Science, Engineering, Trades and Technology)"
url: https://wisesudbury.com/
regions: [CA-ON]
cost_model: membership
sectors: [tech, stem]
focus_areas: [tech-leadership, engineering, science-research]
socials:
  - https://www.facebook.com/WISESudbury
  - https://www.instagram.com/wisesudbury
  - https://www.linkedin.com/company/wise-sudbury/
  - https://x.com/WISEsudbury
event_platforms:
  - platform: own-site
    url: https://wisesudbury.com/events
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://wisesudbury.com/
    note: "Confirmed on official page (https://wisesudbury.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Sudbury women-in-STEM search (SETT Olympics, Career Café, Go ENG Girl) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://wisesudbury.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://wisesudbury.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://wisesudbury.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://wisesudbury.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wisesudbury.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://wisesudbury.com/membership-1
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
price: 20
price_period: year
price_notes: "Observed on 2026-12-31 (https://wisesudbury.com/): \"Annual membership fees are $20.00\" (currency not explicitly labeled on page)."
join_url: https://wisesudbury.com/membership-1
contact_url: https://wisesudbury.com/contact-us
---

# WISE Sudbury (Women in Science, Engineering, Trades and Technology)

## The spill

Filed from `registry/candidates.md` (CA-ON (Greater Sudbury), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://wisesudbury.com/), opened 2026-12-08 afternoon): "Dedicated to the advancement of women in SETT" in the Greater Sudbury area; encourages young women to consider SETT careers and "provides a support network for women within these fields." Members can attend events or serve on the board or as volunteers. U (search results only, not opened): SETT Olympics, Sun 7 Jun 2026, College Boreal; Career Café, Tue 29 Sep 2026, Cambrian College, free (Eventbrite); support for Go ENG Girl at Laurentian, Sat 28 Nov 2026 (LinkedIn). Cost of membership not shown.

Additional notes from backfill:
- Homepage describes social/outreach events and board/volunteer roles; no pricing or dated events on homepage.

Logo on file: `registry/logos/wise-sudbury-women-in-science-engineering-trades-and-technology.png`.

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

- None as of 2026-12-31.

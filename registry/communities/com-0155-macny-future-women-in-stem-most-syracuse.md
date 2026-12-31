---
id: com-0155
type: community
name: "MACNY Future Women in STEM (MOST, Syracuse)"
url: https://www.most.org/future-women-in-stem/
regions: [US-NY]
cities: [Syracuse]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Future Women in STEM session"
    kind: program-fee
    amount: 0
    period: per-event
    includes: "'This free series for girls in 6th-8th grades'"
    basis: claimed
career_stages: [student]
top_career_stage: student
sectors: [tech, stem]
focus_areas: [science-research]
offers:
  - type: networking-events
    claim: "MACNY Future Women in STEM"
    delivered: verified
    schedule:
      frequency: monthly
      session_length: "10:00–11:00am"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.most.org/activities/
    note: "Confirmed on official page (https://www.most.org/activities/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-10-10
      title: "Glow Getter: Engineer Your Own Light-Up Badge"
      url: https://www.most.org/future-women-in-stem/
    - date: 2026-11-14
      title: "Exploring Stormwater Runoff from Roads and Bridges"
      url: https://www.most.org/future-women-in-stem/
    - date: 2026-12-12
      title: "SHE BUILDS: Girls Take on the Trades!"
      url: https://www.most.org/future-women-in-stem/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Syracuse women in tech event search; girls' STEM search (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.most.org/future-women-in-stem/
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://www.most.org/future-women-in-stem/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.most.org/future-women-in-stem/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.most.org/activities/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.most.org/members/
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
join_url: https://www.most.org/members/
contact_url: https://www.most.org/contact/
---

# MACNY Future Women in STEM (MOST, Syracuse)

## The spill

Filed from `registry/candidates.md` (US (Syracuse, NY), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [program page](https://www.most.org/future-women-in-stem/), opened 2026-12-26 morning): "This free series for girls in 6th-8th grades brings female professionals from local companies to lead students in a fun, hands-on activity together to spark interest in high-tech careers." "Program includes FREE admission to the MOST (student and their family) and light snacks." "Programs run October through May on the 2nd Saturday of the month (March is the 3rd Saturday), 10:00–11:00am at the MOST." 2026–27 schedule includes October 10, November 14, December 12, January 9, February 13, March 20, April 10 and May 8. Science-centre girls' program (primary per Zoe, 2026-12-09); run with MACNY. U: registration capacity.

Additional notes from backfill:
- Schedule dates show month and day only; the year is taken from the "2026–27 Program Schedule" heading (October to December fall in 2026). Audience is girls in grades 6–8, recorded as student.
- Career stages (2026-12-29): MACNY Future Women in STEM (MOST, Syracuse) says "This free series for girls in 6th-8th grades brings female STEM professionals to lead students in a fun" (`student`). Source: https://www.most.org/future-women-in-stem/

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

- From first-touch notes (unverified): registration capacity.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).

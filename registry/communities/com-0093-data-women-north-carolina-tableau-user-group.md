---
id: com-0093
type: community
name: "Data + Women North Carolina (Tableau User Group)"
url: https://usergroups.tableau.com/data-women-north-carolina/
regions: [US-NC]
cities: [Cary, Raleigh]
reach: local
format: in-person
cost_model: unverified
focus_areas: [data-ai]
socials:
  - https://www.linkedin.com/company/data-women-north-carolina/
event_platforms:
  - platform: own-site
    url: https://usergroups.tableau.com/events/
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://usergroups.tableau.com/data-women-north-carolina/
    note: "Confirmed on official page (https://usergroups.tableau.com/data-women-north-carolina/) on 2026-12-31."
events_12m:
  count: 4
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-07-28
      title: "Ice Cream Social with Data + Women NC"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-ice-cream-social-with-data-women-nc/
      city: Cary
    - date: 2026-08-20
      title: "Design Your Next Career Move: From Curiosity to Action"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-design-your-next-career-move-from-curiosity-to-action/
    - date: 2026-09-30
      title: "From Stuck to Standout: A Job Search Evening"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-from-stuck-to-standout-a-job-search-evening/
      city: Raleigh
    - date: 2026-12-02
      title: "Data in Good Company: A Year-End Celebration"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-data-in-good-company-a-year-end-celebration/cohost-data-women-north-carolina
      city: Cary
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Triangle women in data, product or UX search (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://usergroups.tableau.com/data-women-north-carolina/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/data-women-north-carolina/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-ice-cream-social-with-data-women-nc/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-from-stuck-to-standout-a-job-search-evening/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-data-in-good-company-a-year-end-celebration/cohost-data-women-north-carolina/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://usergroups.tableau.com/data-women-north-carolina/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://usergroups.tableau.com/data-women-north-carolina/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-data-in-good-company-a-year-end-celebration/cohost-data-women-north-carolina/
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
join_url: https://usergroups.tableau.com/chapters/
---

# Data + Women North Carolina (Tableau User Group)

## The spill

Filed from `registry/candidates.md` (US (Raleigh area; virtual across North Carolina), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [group page](https://usergroups.tableau.com/data-women-north-carolina/), opened 2026-12-20 morning): "a community for women working in data analytics, business intelligence, and data visualization across North Carolina"; in-person meetings "initially take place in the Raleigh area". Past events listed: 30 Sep 2026 and 2 Dec 2026 ("Data in Good Company: A Year-End Celebration"). "we warmly welcome anyone who supports that mission". Known family: Data + Women NYC is a row (open-to-all networks that centre women, 2026-12-10).

Additional notes from backfill:
- Dates are shown in Spanish abbreviations (jul, ago, sept, dic).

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

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NC]`. Previous value: `[US]` (filed 2026-12-31).

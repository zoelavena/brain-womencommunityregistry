---
id: com-0094
type: community
name: "Data + Women NYC (Tableau User Group)"
url: https://usergroups.tableau.com/data-women-nyc/
regions: [US-NY]
cities: ["New York", "New York City"]
reach: local
format: hybrid
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai]
event_platforms:
  - platform: own-site
    url: https://usergroups.tableau.com/events/
offers:
  - type: networking-events
    claim: "Quarterly meetings"
    delivered: verified
    schedule:
      frequency: quarterly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://usergroups.tableau.com/data-women-nyc/
    note: "Confirmed on official page (https://usergroups.tableau.com/data-women-nyc/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "Salesforce World Tour Eve Celebration"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-salesforce-world-tour-eve-celebration/
      city: "New York"
    - date: 2026-03-25
      title: "The (AI) Future of Tableau Public: Roadmap & Community Discussion"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-the-ai-future-of-tableau-public-roadmap-amp-community-discussion/
      city: "New York"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: women-in-data-science New York search; past event \"Salesforce World Tour Eve Celebration\", 2 Dec 2026, in person (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://usergroups.tableau.com/data-women-nyc/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/data-women-nyc/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-salesforce-world-tour-eve-celebration/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-the-ai-future-of-tableau-public-roadmap-amp-community-discussion/
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://usergroups.tableau.com/data-women-nyc/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-salesforce-world-tour-eve-celebration/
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

# Data + Women NYC (Tableau User Group)

## The spill

Filed from `registry/candidates.md` (US (New York City), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [user group page](https://usergroups.tableau.com/data-women-nyc/), opened 2026-12-09 afternoon): "Data+Women NYC aims to recognize and support women in the data community." Quarterly meetings; "people of any gender identity are invited to participate"; past events include virtual talks (Dec 2025, Sept 2025) and a hybrid roadmap session (Mar 2026). Organizers are named on the page (not recorded). U: cost (none shown). A vendor-hosted user group, the same shape as Women Shaping Data + AI (Databricks). | **Shortlisted primary (Zoe, 2026-12-10):** networks open to everyone that centre women count. See [[decisions]].

Additional notes from backfill:
- Dates were shown in Spanish abbreviations ('2 dic 2026', '25 mar 2026').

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

- From first-touch notes (unverified): cost (none shown).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).

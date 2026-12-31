---
id: com-0098
type: community
name: "Django Girls"
url: https://djangogirls.org/
org_type: nonprofit
regions: [US]
reach: international
cost_model: free
price_tiers:
  - name: "Django Girls workshop"
    kind: event-ticket
    amount: 0
    includes: "'Django Girls organize free Python and Django workshops'"
    basis: claimed
who_can_join: women-focused-open-to-all
focus_areas: [software-engineering]
socials:
  - https://www.patreon.com/djangogirls
  - https://www.facebook.com/djangogirls
  - https://www.twitter.com/djangogirls
  - https://github.com/djangogirls
event_platforms:
  - platform: own-site
    url: https://djangogirls.org/en/events/
offers:
  - type: workshops
    claim: "One-day programming workshop"
    delivered: verified
    schedule:
      frequency: irregular
    program_structure:
      duration: one-day
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://djangogirls.org/en/
    note: "Confirmed on official page (https://djangogirls.org/en/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: web-search
found_via_note: "GitHub directory sweep: cristianoliveira/awesome4girls; also folkswhocode/awesome-diversity (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://djangogirls.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://djangogirls.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://djangogirls.org/en/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://djangogirls.org/en/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://djangogirls.org/en/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://djangogirls.org/en/events/map/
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
format: hybrid
contact_url: https://djangogirls.org/en/contact/
newsletter_url: https://djangogirls.org/en/newsletter/
---

# Django Girls

## The spill

Filed from `registry/candidates.md` (US/Canada and international (workshops by city), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://djangogirls.org/en/), opened 2026-12-24): "a non-profit organization and a community that empowers and helps women to organize free, one-day programming workshops"; "volunteer run organization"; upcoming events listed into 2027. Open to all networks that centre women count (Zoe, 2026-12-10).

Additional notes from backfill:
- Upcoming events listed are all in 2027, outside the events window. Impact figures on the page are the community's own claim and are not recorded as outcomes. Patreon amounts are donations, not prices.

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

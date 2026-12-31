---
id: com-0161
type: community
name: "Moxxie Mentoring Foundation"
url: https://moxxiementoringfoundation.com/
org_type: registered-charity
regions: [US-NY]
reach: provincial-state
format: hybrid
cost_model: unverified
focus_areas: [general-tech]
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: unchecked
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: unchecked
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: unchecked
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-30
      title: "Emerald Summit"
      url: https://moxxiementoringfoundation.com/
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened), listed as Moxxie Network under Long Island (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://moxxiementoringfoundation.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Moxxie Mentoring Foundation

## The spill

Filed from `registry/candidates.md` (US (Long Island, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://moxxiementoringfoundation.com/), opened 2026-12-24 morning through the page reader; plain fetch got a Cloudflare check): "A Community for Every Ambitious Woman at Every Stage of Her Career"; 501(c)(3) "committed to supporting the career advancement and leadership development of young women and women in job transition". Core programs: From College to Career (female college students), Rising Talent, Lasting Impact, Career Transition with Confidence (virtual group program). Claims "Over 800 Women Mentored" and "Over 650 Volunteer Mentors". Emerald Summit, 30 Oct 2026, Bethpage State Park. The [Moxxie Network "New Chapter" page](https://www.moxxienetwork.com/) says the for-profit Moxxie Network "concluded its operations" earlier in 2026 and the foundation now carries the brand (see Closed or dormant). U: program cost.

Additional notes from backfill:
- Programs named: From College to Career, Rising Talent Lasting Impact, and Career Transition with Confidence. Impact counts are the community's own claim. No prices shown.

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

- Skipped on 2026-12-31: official site returned HTTP 403 (automated access restricted/blocked).
- From first-touch notes (unverified): program cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

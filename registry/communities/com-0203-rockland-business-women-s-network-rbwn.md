---
id: com-0203
type: community
name: "Rockland Business Women's Network (RBWN)"
url: https://rbwn.org/
org_type: registered-charity
regions: [US-NY]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
offers:
  - type: networking-events
    claim: "Monthly meetings"
    delivered: unchecked
    schedule:
      frequency: monthly
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: Rockland County women in business networking group search; Women's Success Summit 2026 (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://rbwn.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Rockland Business Women's Network (RBWN)

## The spill

Filed from `registry/candidates.md` (US (Rockland County, Hudson Valley, NY), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://rbwn.org/), [events](https://rbwn.org/events/) and [summit page](https://rbwn.org/2026-womens-success-summit/), opened 2026-12-24 morning through the page reader; plain fetch got a Cloudflare block): 501(c)(3); mission "To provide women with opportunities for professional and business growth through a supportive community, leadership, education, and networking"; monthly meetings; committee meetings. Upcoming: "Put Yourself First: A Fresh Approach to Women's Well-Being", 12 Jan 2027, Hilton Pearl River. Women's Success Summit 2026, Nanuet Town Centre, Nanuet (date not read). U: membership cost.

Additional notes from backfill:
- 'join us at one of our monthly meetings'. Upcoming event 'Put Yourself First: A Fresh Approach to Women's Well-Being' has no date on the page, so it is not counted. No prices shown.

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

- Skipped on 2026-12-31: robots.txt HTTP 403.
- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

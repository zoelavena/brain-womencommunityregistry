---
id: com-0176
type: community
name: "New York Women's Council"
url: https://nationalwomenscouncil.org/chapters/new-york-womens-council/
regions: [US-NY]
format: in-person
cost_model: unverified
sectors: [stem]
focus_areas: [tech-leadership]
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
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
status: unverified
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened) (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nationalwomenscouncil.org/chapters/new-york-womens-council/
    kind: official-site
    accessed: 2026-12-22
    supports: [name, url]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# New York Women's Council

## The spill

Filed from `registry/candidates.md` (US (New York State), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [New York Women's Council page](https://nationalwomenscouncil.org/chapters/new-york-womens-council/), opened 2026-12-22 morning in a browser after a Cloudflare check cleared itself, after HTTP 403 on plain fetch and a Cloudflare security check through the page reader): "a statewide initiative dedicated to advocating for women's leadership, professional development, and gender equity in all sectors. By bringing together business executives, entrepreneurs, policymakers, educators, and community leaders…". Lists 12 training programs, including "Women in Leadership Development", "Women in STEM & Emerging Technologies", "Mentorship & Networking for Women – Connecting women with industry mentors, sponsors, and allies." and "Breaking Barriers: Women in Male-Dominated Industries"; 5 awards, including a "STEM Trailblazer Award". Annual summit and awards gala: October 19-23, 2026 and October 18-22, 2027 (2025: October 20-24). U: venue (none stated), cost (not stated); the page has a registration link, not opened. Borderline: statewide New York, not New York City specifically; a yearly summit and awards gala is part of its activity (open convention-centred question).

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
- From first-touch notes (unverified): venue (none stated), cost (not stated); the page has a registration link, not opened.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).

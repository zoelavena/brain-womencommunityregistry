---
id: com-0025
type: community
name: "The Glow Collective (GLOW), Guelph"
url: https://www.theglowcollectivehub.com/
regions: [CA-ON]
cities: ["Guelph and"]
reach: local
format: hybrid
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/glowcollectivehub
offers:
  - type: conference
    claim: "The GLOW Summit"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.theglowcollectivehub.com/
    note: "Confirmed on official page (https://www.theglowcollectivehub.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Guelph women-in-business events search (GuelphToday spotlight on the Holiday Sip & Shop, then GLOW's own pages) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.theglowcollectivehub.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.theglowcollectivehub.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.theglowcollectivehub.com/why-we-glow
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.theglowcollectivehub.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.theglowcollectivehub.com/2026-summit
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.theglowcollectivehub.com/2027waitlist
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers:
  - entry_id: com-0025-spk-001
    name: "Julie Cole"
    role: speaker
    event_date_as_published: 2026
    event_title: "The 2026 GLOW Summit"
    source_url: https://www.theglowcollectivehub.com/2026speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0025-spk-002
    name: "Christina Crowley Arklie"
    role: speaker
    event_date_as_published: 2026
    event_title: "The 2026 GLOW Summit"
    source_url: https://www.theglowcollectivehub.com/2026speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
  - entry_id: com-0025-spk-003
    name: "Natasha Skolny"
    role: speaker
    event_date_as_published: 2026
    event_title: "The 2026 GLOW Summit"
    source_url: https://www.theglowcollectivehub.com/2026speakers
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
org_type: nonprofit
join_url: https://www.theglowcollectivehub.com/2027waitlist
contact_url: https://www.theglowcollectivehub.com/contact
---

# The Glow Collective (GLOW), Guelph

## The spill

Filed from `registry/candidates.md` (CA-ON (Guelph and area), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.theglowcollectivehub.com/) and [workshops & events](https://www.theglowcollectivehub.com/wevents-and-products), opened 2026-12-08 afternoon): "A community for women in leadership and female entrepreneurs to connect, collaborate, and grow together." Offers workshops led by women leaders at local businesses, monthly lunches, a GLOW Summit (2027 date "Coming Soon"), charity give-backs, and the GLOW Hub: 6 weekly one-hour virtual sessions, "Investment - $249 + tax", Thursdays 12–1 pm EST starting 21 Jan 2027. **Events:** GLOW Holiday Sip, Shop & Connect at Rug & Weave, Guelph (date not shown on the page opened; GuelphToday, not opened as a source, says 3 Dec); lunch at Mijiida, Fri 8 Jan 2027. Not tech-specific: women's business (in scope as primary).

Additional notes from backfill:
- Career stages (2026-12-29): The Glow Collective (GLOW), Guelph says "The Glow Collective is for women in leadership and female entrepreneurs looking to grow personally and professionally" (`founder`). Source: https://www.theglowcollectivehub.com/why-we-glow

Logo on file: `registry/logos/the-glow-collective-glow-guelph.png`.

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

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

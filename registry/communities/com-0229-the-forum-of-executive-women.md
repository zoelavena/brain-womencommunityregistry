---
id: com-0229
type: community
name: "The Forum of Executive Women"
url: https://www.foew.com/
regions: [US-PA]
cities: [Philadelphia]
reach: local
format: hybrid
cost_model: membership
price_tiers:
  - name: "Full Membership"
    kind: dues-tier
    amount: 575
    period: year
    includes: "Annual; term July 1, 2026-June 30, 2027; currency not stated"
    basis: claimed
  - name: "Sustaining Membership"
    kind: dues-tier
    amount: 375
    period: year
    includes: "Reduced rate for a Full Member who is largely retired; currency not stated"
    basis: claimed
  - name: "Geographically Remote Membership"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Full Membership criteria, lives and works outside Greater Philadelphia; currency not stated"
    basis: claimed
  - name: "Spark Membership"
    kind: dues-tier
    amount: 300
    period: year
    includes: "Members pursuing leadership roles; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
career_stages: [executive]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
access:
  join_route: application
  selective: selective
  asks_for: "Resume, community engagement over the past five years, and two full members as sponsors"
socials:
  - https://linkedin.com/company/the-forum-of-executive-women
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.foew.com/
    note: "Confirmed on official page (https://www.foew.com/) on 2026-12-31."
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.foew.com/
    note: "Confirmed on official page (https://www.foew.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.foew.com/
    note: "Mentioned briefly on https://www.foew.com/ on 2026-12-31, without full program details or schedule."
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: pawomenleaders.org Pennsylvania directory (opened) (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.foew.com/
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://www.foew.com/membership
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://www.foew.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.foew.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.foew.com/membership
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
join_url: https://www.foew.com/membership
contact_url: https://www.foew.com/contact
---

# The Forum of Executive Women

## The spill

Filed from `registry/candidates.md` (US (Philadelphia), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [homepage](https://www.foew.com/) and [membership](https://www.foew.com/membership), opened 2026-12-28 morning): "Philadelphia's Premier Professional Women's Organization"; "A membership organization of over 600 women who hold the senior-most positions". Full members are "executive or c-suite leaders"; Spark Members are "pursuing, and progressing into, leadership roles". Annual dues: Full $575, Sustaining $375, Geographically Remote $350, Spark $300; automatic renewal $25 discount; term July 1, 2026–June 30, 2027. Joining is reviewed: resume, community engagement, two member sponsors. Peer Circles, mentoring program, signature events; "100+ events". 50th Anniversary Celebration on March 18 at the Barnes (year not shown). Career stage stated: executive.

Additional notes from backfill:
- Career stage stated: "senior-most positions" and "executive or c-suite leaders". Claims over 600 women and "100+ events". 50th Anniversary Celebration on March 18 at the Barnes; year not shown, so not recorded as next_event. Instagram link on the page is incomplete (http://instagram.com/) and was left out. No cancellation steps published. Automatic renewal discount $25.

Logo on file: `registry/logos/the-forum-of-executive-women.png`.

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

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

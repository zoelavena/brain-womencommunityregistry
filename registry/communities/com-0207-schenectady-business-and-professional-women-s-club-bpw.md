---
id: com-0207
type: community
name: "Schenectady Business & Professional Women's Club (BPW)"
url: https://www.schenectadybpw.org/
regions: [US-NY]
cities: [Schenectady]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Holiday Party (December)"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "'$45.00 per person'; currency not stated"
    basis: claimed
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.schenectadybpw.org/upcoming-events
offers:
  - type: networking-events
    claim: "Monthly business meetings"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.schenectadybpw.org/
    note: "Confirmed on official page (https://www.schenectadybpw.org/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-10-27
      title: "Monthly business meeting"
      url: https://www.schenectadybpw.org/upcoming-events
    - date: 2026-11-24
      title: "Monthly business meeting - Frugal Repast"
      url: https://www.schenectadybpw.org/upcoming-events
    - date: 2026-12-15
      title: "Holiday Party (December), $45.00 per person"
      url: https://www.schenectadybpw.org/upcoming-events
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: albanywomenleaders.org New York directory (opened) (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.schenectadybpw.org/
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://www.schenectadybpw.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.schenectadybpw.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.schenectadybpw.org/upcoming-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.schenectadybpw.org/membership-benefits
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
join_url: https://www.schenectadybpw.org/membership-benefits
contact_url: https://www.schenectadybpw.org/contact-womens-club
---

# Schenectady Business & Professional Women's Club (BPW)

## The spill

Filed from `registry/candidates.md` (US (Schenectady, NY), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [homepage](https://www.schenectadybpw.org/), [events](https://www.schenectadybpw.org/upcoming-events) and [membership](https://www.schenectadybpw.org/membership-benefits), opened 2026-12-26 morning): "Founded in 1927"; "Women Serving Women"; mission "advance the status of all women through advocacy, education, and networking"; scholarships for young adults, particularly women, in Schenectady County; Woman of the Year; annual fundraising gala. Monthly business meetings on the 4th Tuesday, 5:30 pm, Turf Tavern, Scotia, open to "Members, Friends, Family, Community". Holiday Party Tuesday, December 15, 2026, $45.00 per person. Membership page calls it a "Women Supporting Women Community" and lists mentorship; no dues amount shown. U: dues.

Additional notes from backfill:
- Board meetings are members-only and not counted. Dues amount not shown.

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

- From first-touch notes (unverified): dues.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

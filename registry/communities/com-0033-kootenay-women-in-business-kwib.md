---
id: com-0033
type: community
name: "Kootenay Women in Business (KWIB)"
url: https://www.kootenaywomen.com/
regions: [CA-BC]
cities: [Kootenays]
reach: local
format: hybrid
cost_model: membership
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/kootenaywomeninbusiness
  - https://www.instagram.com/kootenaywomeninbusiness
event_platforms:
  - platform: own-site
    url: https://www.kootenaywomen.com/events
offers:
  - type: networking-events
    claim: "Kootenay Connections (online)"
    delivered: verified
    schedule:
      frequency: biweekly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.kootenaywomen.com/
    note: "Confirmed on official page (https://www.kootenaywomen.com/) on 2026-12-31."
  - type: conference
    claim: "Kootenay Women Summit"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.kootenaywomen.com/
    note: "Confirmed on official page (https://www.kootenaywomen.com/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-04
      title: "Know Your Worth Workshops & Retreats"
      url: https://www.kootenaywomen.com/events
    - date: 2026-10-22
      title: "Know Your Worth retreat (October 22-23, 2026)"
      url: https://www.kootenaywomen.com/events
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Kootenay Women Summit, 22–23 Oct 2026, Prestige Mountain Resort, Rossland (KWIB events page); the 2027 summit early-bird notice in the Rossland Telegraph, posted by the Trail & District Chamber of Commerce, was seen in search only (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.kootenaywomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.kootenaywomen.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.kootenaywomen.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.kootenaywomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.kootenaywomen.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.kootenaywomen.com/summit-2027-early-bird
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
price: 39
price_period: month
price_notes: "Observed on 2026-12-31 (https://www.kootenaywomen.com/): \"$39/month\" (currency not explicitly labeled on page)."
join_url: https://www.kootenaywomen.com/kootenay-connections-community-membership
contact_url: https://www.kootenaywomen.com/contact
newsletter_url: https://courses.empoweredlives.ca/kwib-subscribe
---

# Kootenay Women in Business (KWIB)

## The spill

Filed from `registry/candidates.md` (CA-BC (Kootenays; summit in Rossland), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [homepage](https://www.kootenaywomen.com/) and [events](https://www.kootenaywomen.com/events), opened 2026-12-09 morning): founded "to empower women entrepreneurs, creatives, and professionals by fostering a supportive community". Offers: Kootenay Women in Business Magazine (Fall 2026 edition); Kootenay Connections, online on Zoom, "Happens Twice Every Month"; Know Your Worth workshops and retreats (online, 4 Nov 2026); the Kootenay Women Summit. Run alongside its founder's own coaching business. U: membership, ticket prices, and who runs the 2027 summit (search only). Not tech-specific: women's business (in scope as primary).

Additional notes from backfill:
- Kootenay Connections says "Happens Twice Every Month", filed as `biweekly`.
- Career stages (2026-12-29): Kootenay Women in Business (KWIB) says "Empowering Kootenay Women Entrepreneurs - Kootenay Women In Business" (`founder`). Source: https://www.kootenaywomen.com/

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

- From first-touch notes (unverified): membership, ticket prices, and who runs the 2027 summit (search only).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

---
id: com-0019
type: community
name: "All Women Entrepreneurship Circuit (AWEC Canada), Kingston"
url: https://www.awecca.com/
org_type: nonprofit
regions: [CA-ON]
cities: [Kingston]
reach: local
format: hybrid
cost_model: free
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/awec.ca
  - https://www.facebook.com/allwomenentrepreneurshipcircuit
  - https://www.linkedin.com/company/awec-all-women-entrepreneurship-circuit/
  - https://www.youtube.com/@AWECCanada
event_platforms:
  - platform: own-site
    url: https://www.awecca.com/events
offers:
  - type: conference
    claim: "Kingston Women Entrepreneurs Expo"
    delivered: verified
    schedule:
      frequency: annual
      session_length: "7 hours (9:00 AM – 4:00 PM)"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.awecca.com/
    note: "Confirmed on official page (https://www.awecca.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-17
      title: "Second Annual Kingston Women Entrepreneurs Expo 2026"
      url: https://www.awecca.com/
      city: Kingston
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Kingston Women Entrepreneurs' Expo 2026 (AWEC homepage; Tett Centre listing seen in search) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.awecca.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.awecca.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.awecca.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.awecca.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.awecca.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.awecca.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.awecca.com/events-1/gta-womens-summer-mixer-lunch-learn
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
join_url: https://www.awecca.com/join-our-markets
contact_url: https://www.awecca.com/contact
---

# All Women Entrepreneurship Circuit (AWEC Canada), Kingston

## The spill

Filed from `registry/candidates.md` (CA-ON (Kingston; also ran a GTA mixer), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.awecca.com/), opened 2026-12-08 afternoon): "AWEC Canada is a duly registered non-profit organization supporting female-owned businesses." "Empowering women entrepreneurs to thrive in business and life." Offers pop-up markets, masterclasses on Zoom, mixers, a wellness retreat, and volunteer roles. **Events:** Kingston Women Entrepreneurs' Expo 2026, 17 Oct 2026, 9:00 a.m.–4:00 p.m., Tett Centre, Malting Tower; GTA Women's Summer Mixer + Lunch & Learn, Sat 6 Jun (Toronto City Hall). U: membership price (a search snippet of the Spring Mixer page said CAD10 registration, free for AWEC members; that page was not opened). Not tech-specific: women's business (in scope as primary).

Additional notes from backfill:
- Career stages (2026-12-29): All Women Entrepreneurship Circuit (AWEC Canada), Kingston says "Empowering women entrepreneurs to thrive in business and life." (`founder`). Source: https://www.awecca.com/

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

- From first-touch notes (unverified): membership price (a search snippet of the Spring Mixer page said CAD10 registration, free for AWEC members; that page was not opened).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

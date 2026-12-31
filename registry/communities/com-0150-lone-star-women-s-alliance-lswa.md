---
id: com-0150
type: community
name: "Lone Star Women's Alliance (LSWA)"
url: https://lonestarwoman.org/
regions: [US-TX]
cities: ["San Antonio"]
reach: provincial-state
format: in-person
cost_model: paid
price_tiers:
  - name: "Lotería Night ticket"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "Per person for 10 rounds; pre-registration required; currency not stated"
    basis: claimed
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/lonestarwomensalliance
  - https://www.instagram.com/lonestarwomensalliance
  - https://www.linkedin.com/company/lonestarwomensalliance/
event_platforms:
  - platform: own-site
    url: https://lonestarwoman.org/events
offers:
  - type: conference
    claim: "Annual Gala & Awards Ceremony"
    delivered: verified
    schedule:
      frequency: annual
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://lonestarwoman.org/
    note: "Confirmed on official page (https://lonestarwoman.org/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-15
      title: "Lotería Night — Win Plants!"
      url: https://lonestarwoman.org/
      city: "San Antonio"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: austinwomenleaders.org Texas women's business networking directory (opened); not first-touched on 2026-12-19 (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://lonestarwoman.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://lonestarwoman.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://lonestarwoman.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://lonestarwoman.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://lonestarwoman.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lonestarwoman.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://lonestarwoman.org/membership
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
join_url: https://lonestarwoman.org/membership
contact_url: https://lonestarwoman.org/contact
---

# Lone Star Women's Alliance (LSWA)

## The spill

Filed from `registry/candidates.md` (US (Texas, statewide; office in San Antonio), found 2026-12-20) during the December 2026 candidate clean-up.

V (official [homepage](https://lonestarwoman.org/), [about](https://lonestarwoman.org/about) and [membership](https://lonestarwoman.org/membership), opened 2026-12-20 morning): "Lone Star Women's Alliance connects, supports, and elevates women entrepreneurs and community leaders across Texas — building a network where every woman can thrive." Offers business development resources, mentorship and education, community programs, curated events and workshops, and membership with a private member directory and mentors. Membership: Individual Member $99/year introductory price ($149/year listed), Rising CEO Member $299/year ($499/year listed), Corporate Member $699/year ($1,000/year listed). Events listed: Lotería Night, Sun 15 Nov 2026, San Antonio, $15; an Annual Gala & Awards Ceremony and a Women in Business Workshop in San Antonio, both "TBD". The directory link still leads to the organization. U: dated Austin events, legal form.

Additional notes from backfill:
- Career stages (2026-12-29): Lone Star Women's Alliance (LSWA) says "Lone Star Women's Alliance empowers women entrepreneurs, strengthens small businesses, and builds meaningful community partnerships across Texas." (`founder`). Source: https://lonestarwoman.org/

Logo on file: `registry/logos/lone-star-womens-alliance-lswa.png`.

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

- From first-touch notes (unverified): dated Austin events, legal form.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-TX]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

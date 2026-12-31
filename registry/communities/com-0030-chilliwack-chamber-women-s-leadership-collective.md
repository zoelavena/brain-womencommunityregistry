---
id: com-0030
type: community
name: "Chilliwack Chamber Women's Leadership Collective"
url: https://www.chilliwackchamber.com/
regions: [CA-BC]
cities: [Chilliwack]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [tech-leadership]
event_platforms:
  - platform: own-site
    url: https://www.chilliwackchamber.com/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.chilliwackchamber.com/, https://www.chilliwackchamber.com/events/, https://business.chilliwackchamber.com/MIC/Login)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.chilliwackchamber.com/
    note: "Confirmed on official page (https://www.chilliwackchamber.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Women in Touch: A Celebration of Connection, Wed 9 Dec 2026, 5:30–8:30pm, Coast Chilliwack Hotel (chamber homepage) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.chilliwackchamber.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.chilliwackchamber.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.chilliwackchamber.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.chilliwackchamber.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.chilliwackchamber.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://business.chilliwackchamber.com/MIC/Login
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
join_url: https://www.chilliwackchamber.com/chamber-membership/
contact_url: https://www.chilliwackchamber.com/contact-us/
---

# Chilliwack Chamber Women's Leadership Collective

## The spill

Filed from `registry/candidates.md` (CA-BC (Chilliwack), found 2026-12-09) during the December 2026 candidate clean-up.

V (the [Chilliwack Chamber of Commerce homepage](https://www.chilliwackchamber.com/), opened 2026-12-09 morning): lists the Women in Touch event with date, time and venue. U: per a Chilliwack Progress column (search only), the Collective was founded by the chamber and CultureCo on four pillars (elevate, educate, network, mentor) and tickets are sold at chilliwackchamber.com. **Scope question:** a chamber of commerce's women's program. **Shortlisted primary (Zoe, 2026-12-09):** women's networks run by a chamber of commerce count as communities. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- The homepage lists the Collective and shows a Women in Touch recap without a date. Other dated events on the page are chamber events, not attributed to the Collective.
- Career stages (2026-12-29): Chilliwack Chamber Women's Leadership Collective says "workshops to empower business owners and entrepreneurs." (`founder`). Source: https://www.chilliwackchamber.com/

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

- From first-touch notes (unverified): per a Chilliwack Progress column (search only), the Collective was founded by the chamber and CultureCo on four pillars (elevate, educate, network, mentor) and tickets are sold at chilliwackchamber.

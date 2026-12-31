---
id: com-0012
type: community
name: "Alberta Women Entrepreneurs (AWE)"
url: https://www.awebusiness.com/
regions: [CA-AB]
cities: ["Edmonton address"]
reach: provincial-state
format: in-person
cost_model: membership
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/awebusiness
  - https://www.instagram.com/awebusiness
  - https://www.linkedin.com/company/alberta-women-entrepreneurs/
  - https://x.com/awebusiness
  - https://www.youtube.com/@AlbertaWomenEntrepreneurs
event_platforms:
  - platform: own-site
    url: https://www.awebusiness.com/events
  - platform: own-site
    url: https://www.awebusiness.com/calendar
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.awebusiness.com/events
    note: "Confirmed on official page (https://www.awebusiness.com/events) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.awebusiness.com/
    note: "Confirmed on official page (https://www.awebusiness.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.awebusiness.com/events
    note: "Confirmed on official page (https://www.awebusiness.com/events) on 2026-12-31."
  - type: newsletter
    claim: "Newsletter described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.awebusiness.com/, https://www.awebusiness.com/events, https://www.awebusiness.com/calendar)."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-06
  url: https://www.awebusiness.com/calendar
  title: "Unlocking Opportunity: How AWE Supports Alberta Women Entrepreneurs"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: AWE Connect Event & Celebration, Red Deer (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.awebusiness.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.awebusiness.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.awebusiness.com/calendar
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.awebusiness.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.awebusiness.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.awebusiness.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.awebusiness.com/calendar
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
price: 99
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.awebusiness.com/): \"$99/year\" (currency not explicitly labeled on page)."
join_url: https://www.awebusiness.com/community-membership
contact_url: https://www.awebusiness.com/contact-us
newsletter_url: https://www.awebusiness.com/awe-mailing-list
---

# Alberta Women Entrepreneurs (AWE)

## The spill

Filed from `registry/candidates.md` (CA-AB (provincial; Edmonton address), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.awebusiness.com/), [events](https://www.awebusiness.com/events) and [Red Deer Connect event](https://www.awebusiness.com/calendar/awe-connect-event-celebration-red-deer), opened 2026-12-08 morning): "AWE is where women entrepreneurs find confidence, capital, community, and the clarity to move forward." "For 30 years." Offers business loans for women entrepreneurs in Alberta, programs, webinars and Learning Labs, a podcast, a newsletter, membership, events and meetups, awards, and an AWE Summit. **Event:** AWE Connect Event & Celebration, Red Deer, Thu 22 Jan 2026, at Riverbend Golf & Recreation Area. The page header says 3:00–5:00 p.m. and the body says 2:00–4:00 PM, so the time conflicts. The events page lists the next Connect Event in St. Albert on January 14, 2027. Postal address in Edmonton. Not tech-specific. **Scope question:** a provincial women's entrepreneur organization that talks about community. **Shortlisted primary (Zoe, 2026-12-08):** women's business communities outside tech count as in scope. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- Homepage describes 30 years of operation, coaching, mentorship, financing, podcast and blog for women entrepreneurs; no prices, refund terms or dated events on homepage.

Logo on file: `registry/logos/alberta-women-entrepreneurs-awe.svg`.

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

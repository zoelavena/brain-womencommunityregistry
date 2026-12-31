---
id: com-0017
type: community
name: "Tech Connect Alberta"
url: https://techconnect.amgfoundation.ca/
org_type: nonprofit
regions: [CA-AB]
cities: ["Calgary"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [software-engineering]
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: ConnectAB Summit, Summer 2026 (Platform Calgary page names it as a partner) (found 2026-12-07; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://techconnect.amgfoundation.ca/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# Tech Connect Alberta

## The spill

Filed from `registry/candidates.md` (CA-AB (Calgary), found 2026-12-07) during the December 2026 candidate clean-up.

V (official [homepage](https://techconnect.amgfoundation.ca/) and [events page](https://techconnect.amgfoundation.ca/events), opened 2026-12-07 night): "a community-driven social enterprise that connects people, technology, and purpose", running under AMG Foundation, "a registered nonprofit organization in Alberta". Claims "5000+" active community members (its own number). Its events page lists a free Meet and Greet on Fri 18 Dec 2026, 5:00–7:45 PM at Platform Calgary (upcoming), plus a 2026 gallery of panels, networking and a hackathon, including "Celebrating Women Across Industries 2026" dated 2026-03-14. Testimonials on the homepage are about job-search help (referrals, resume and interview support). **Not women-specific:** women's events are one strand of its programming. U: how to join, cost, legal form beyond the foundation umbrella. **Scope question:** is a general tech-community that runs some women's events a candidate?

Additional notes from backfill:
- Homepage describes programs and mentorship under AMG Foundation (registered Alberta nonprofit); no pricing, access terms, or dated events on homepage. Testimonials ignored.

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): how to join, cost, legal form beyond the foundation umbrella.

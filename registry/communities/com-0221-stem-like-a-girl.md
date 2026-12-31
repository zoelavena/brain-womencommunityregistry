---
id: com-0221
type: community
name: "STEM Like a Girl"
url: https://stemlikeagirl.org/
regions: [US-OR, US-WA, US-NJ]
cities: [Oregon, "Seattle workshops"]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: Workshop
    kind: program-fee
    amount: 30
    includes: "Shown on most workshop listings; currency not stated"
    basis: claimed
  - name: "3rd Annual Innovation Day at OMSI"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Currency not stated"
    basis: claimed
cost_terms:
  refund_note: "Request cancellation at least 14 days before the workshop for a full refund or transfer; no refunds within 14 days."
top_career_stage: student
sectors: [stem]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/stemlikeagirl
  - https://www.instagram.com/stemlikeagirl_org
  - https://www.linkedin.com/company/stem-like-a-girl/
event_platforms:
  - platform: own-site
    url: https://stemlikeagirl.org/upcoming-events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://stemlikeagirl.org/upcoming-events/
    note: "Mentioned briefly on https://stemlikeagirl.org/upcoming-events/ on 2026-12-31, without full program details or schedule."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://stemlikeagirl.org/
    note: "Confirmed on official page (https://stemlikeagirl.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Seattle girls STEM search; STEM Like a Girl Workshop, Sun 15 Nov 2026, 1–4pm, MG2 Architecture and Design, Seattle (Seattle's Child listing, search only) (found 2026-12-12; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://stemlikeagirl.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://stemlikeagirl.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://stemlikeagirl.org/faqs/
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://stemlikeagirl.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://stemlikeagirl.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://stemlikeagirl.org/upcoming-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://stemlikeagirl.org/about-the-workshops/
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
---

# STEM Like a Girl

## The spill

Filed from `registry/candidates.md` (US (Oregon, Washington and New Jersey; Seattle workshops), found 2026-12-12) during the December 2026 candidate clean-up.

V (official [about the workshops page](https://stemlikeagirl.org/about-the-workshops/), opened 2026-12-12 morning): mission "to excite and empower girls with knowledge and confidence in STEM"; girls and an adult do hands-on activities and "meet female STEM mentors"; it works in "Oregon, Washington, and New Jersey", and most listed workshops are in Oregon. A ParentMap excerpt says 3rd–5th grade (U). A girls' program. U: cost, base city.

Additional notes from backfill:
- Audience is 3rd-5th grade girls with a parent or caregiver. Listed 2027 workshops (for example 4.18.27 and 4.25.27) are outside the events window. The Innovation Day listing shows both "5.23.27" and "Sunday, May 31st", so no date is recorded.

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

- From first-touch notes (unverified): cost, base city.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-OR, US-WA, US-NJ]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

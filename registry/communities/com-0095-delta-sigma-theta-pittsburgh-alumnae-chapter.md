---
id: com-0095
type: community
name: "Delta Sigma Theta — Pittsburgh Alumnae Chapter"
url: https://dstpghalumnae.org/
org_type: chapter
regions: [US-PA]
reach: local
format: hybrid
cost_model: free
price_tiers:
  - name: "Entrepreneurship Mindset Series 2026-2027"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free and open to the public; registration required"
    basis: claimed
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/DSTPghAlumnae
  - https://www.instagram.com/dstpghalumnae
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
offers:
  - type: networking-events
    claim: "Entrepreneurship Mindset Series 2026-2027"
    delivered: verified
    schedule:
      frequency: cohort-based
      session_length: "90 minutes"
    program_structure:
      intake: "Workshops on 2026-10-29, 2026-11-30 and 2027-01-28; pitch competition on 2027-05-15"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://dstpghalumnae.org/
    note: "Confirmed on official page (https://dstpghalumnae.org/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-10-29
      title: "Entrepreneurship Mindset Series – Business Planning and Legal Foundations"
      url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
    - date: 2026-11-30
      title: "Entrepreneurship Mindset Series – Branding and Marketing Strategy"
      url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
next_event:
  date: 2027-01-28
  url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
  title: "Entrepreneurship Mindset Series – Funding Strategy and Financial Projections"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh Black women entrepreneur network search (Entrepreneurship Mindset Series 2026-2027, Eventbrite) (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://dstpghalumnae.org/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
    kind: event-listing
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://dstpghalumnae.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://dstpghalumnae.org/?post_type=tribe_events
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
join_url: https://dstpghalumnae.org/membership/
contact_url: https://dstpghalumnae.org/contact-us/
---

# Delta Sigma Theta — Pittsburgh Alumnae Chapter

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh and Western Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([chapter homepage](https://dstpghalumnae.org/) and its [Eventbrite series page](https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607); opened 2026-12-29 morning): women's sorority alumnae chapter focused on sisterhood, scholarship, service and social action. Runs a free, public, virtual Entrepreneurship Mindset Series for aspiring and existing entrepreneurs, ending with the Crimson Launch Tank Pitch Competition on 15 May 2027. Likely chapter of Delta Sigma Theta Sorority, Inc. Membership requirements were not found.

Additional notes from backfill:
- Likely chapter of Delta Sigma Theta Sorority, Inc. All listed series events are online. The homepage publishes its Facebook and Instagram accounts as http links; recorded with https.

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

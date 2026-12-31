---
id: com-0303
type: community
name: "Womxn Built"
url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
regions: [US-IL]
cities: [Chicago]
reach: local
format: in-person
cost_model: paid
price_tiers:
  - name: "Workshop, Standard"
    kind: program-fee
    amount: 99
    includes: "Sliding-scale tuition; currency not stated"
    basis: claimed
  - name: "Workshop, REDUCED"
    kind: program-fee
    amount: 79
    includes: "20% off; currency not stated"
    basis: claimed
  - name: "Workshop, ACCESS"
    kind: program-fee
    amount: 59
    includes: "40% off; currency not stated"
    basis: claimed
who_can_join: women-and-gender-diverse
career_stages: [career-changer]
sectors: [tech]
focus_areas: [data-ai, tech-entrepreneurship]
access:
  capacity: 10
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/119382501431
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
    note: "Confirmed on official page (https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.eventbrite.com/organizer/event-type/create-a-workshop/
    note: "Confirmed on official page (https://www.eventbrite.com/organizer/event-type/create-a-workshop/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-16
  city: Chicago
  url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
  title: "Build Your Tech Portfolio: Create & Publish Your First Project"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago girls' STEM search; Build Your Tech Portfolio: Create & Publish Your First Project, Sat 16 Jan 2027, 12–3pm, studio 838, 2233 S Throop St, Chicago (community-run Eventbrite page, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
    kind: event-listing
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/o/119382501431
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/d/canada--calgary/events/
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
contact_url: https://www.eventbrite.com/organizer/contact-sales/
---

# Womxn Built

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-16) during the December 2026 candidate clean-up.

V (community-run [Eventbrite event page](https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460), opened 2026-12-16 morning): "We're a Chicago-based community helping womxn learn technology, build businesses, and create opportunities together through hands-on education and in-person connection." The workshop is for "Women and gender-diverse people of all experience levels"; General Admission $55, "Returning Womxn Built & Devi-Labs Members: $45". Signed "Devina, Founder of Womxn Built". Likely the same group as the lead **Women Built: Innovators in Tech & AI** (Meetup, 2026-12-15), whose excerpt also speaks of "women & gender non-conforming folks"; not confirmed. Own site not found. U: own site, membership terms.

Additional notes from backfill:
- "Each workshop is limited to 10 students." The listed workshop is Saturday, January 16, 2027, outside the events window.
- Career stages (2026-12-29): Womxn Built says "Whether you're exploring tech, changing careers, or building something of your own, we'd love to have you!" (`career-changer`). Source: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460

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

- From first-touch notes (unverified): own site, membership terms.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).

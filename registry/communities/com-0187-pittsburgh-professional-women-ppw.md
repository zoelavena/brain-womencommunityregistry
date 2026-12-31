---
id: com-0187
type: community
name: "Pittsburgh Professional Women (PPW)"
url: https://www.pittsburghprofessionalwomen.com/
regions: [US-PA]
cities: [Pittsburgh]
reach: local
format: hybrid
cost_model: membership
price_tiers:
  - name: "Individual Membership"
    kind: dues-tier
    amount: 99
    period: year
    includes: "Individual professionals and business owners; currency not stated"
    basis: claimed
  - name: "Business Membership"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Companies, nonprofits and government organizations; currency not stated"
    basis: claimed
  - name: "Young Professional"
    kind: dues-tier
    amount: 75
    period: year
    includes: "Young professional women, college through age 30; currency not stated"
    basis: claimed
  - name: "The Year-End Audit – PPW Members Price"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Online event on 30 Dec 2026; currency not stated"
    basis: claimed
  - name: "The Year-End Audit – Non-Members Price"
    kind: event-ticket
    amount: 55
    period: per-event
    includes: "Online event on 30 Dec 2026; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "Membership dues and event registrations are final once paid. An attendee may send a colleague; with more than 48 hours' notice, the attendee can contact PPW to gift the ticket to another woman. No separate cancellation steps found."
  free_trial: not-stated
  expensable: not-stated
career_stages: [student, early-career, founder]
top_career_stage: early-career
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/groups/1658277/
event_platforms:
  - platform: own-site
    url: https://www.pittsburghprofessionalwomen.com/upcomingevents
  - platform: Eventbrite
    url: https://www.eventbrite.com/e/now-what-a-half-day-winter-retreat-for-women-tickets-2005482983590
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pittsburghprofessionalwomen.com/
    note: "Confirmed on official page (https://www.pittsburghprofessionalwomen.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.pittsburghprofessionalwomen.com/
    note: "Confirmed on official page (https://www.pittsburghprofessionalwomen.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-04-17
      title: "Sparkle & Style Networking"
      url: https://www.pittsburghprofessionalwomen.com/event-details/sparkle-style-networking
      city: Pittsburgh
next_event:
  date: 2026-12-30
  url: https://www.pittsburghprofessionalwomen.com/event-details/the-year-end-audit-what-worked-what-didnt-whats-next
  title: "The Year-End Audit: What worked. What didn't. What's next."
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Pittsburgh professional women networking event search (Sparkle & Style Networking, 17 Apr 2026); also in the pawomenleaders.org directory (found 2026-12-29; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.pittsburghprofessionalwomen.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [offers]
    verified_by: assistant
  - url: https://www.pittsburghprofessionalwomen.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.pittsburghprofessionalwomen.com/upcomingevents
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/e/now-what-a-half-day-winter-retreat-for-women-tickets-2005482983590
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
org_type: nonprofit
who_can_join: women-focused-open-to-all
join_url: https://www.pittsburghprofessionalwomen.com/pricing-plans/list
contact_url: https://www.pittsburghprofessionalwomen.com/contact
---

# Pittsburgh Professional Women (PPW)

## The spill

Filed from `registry/candidates.md` (US (Pittsburgh / Western Pennsylvania), found 2026-12-29) during the December 2026 candidate clean-up.

V ([about](https://www.pittsburghprofessionalwomen.com/about), [membership](https://www.pittsburghprofessionalwomen.com/pricing-plans/list) and [events](https://www.pittsburghprofessionalwomen.com/upcomingevents); opened 2026-12-29 morning): leadership membership community for professional women from all industries in Western Pennsylvania. Virtual and in-person workshops, conferences, networking, members-only directory and digital success library. Yearly membership: Individual $99, Business $350, Young Professional (college through age 30) $75; non-refundable. Next listed event 30 Dec 2026, online. Described in its terms as a division of a private company.

Additional notes from backfill:
- Career stages come from members it describes (college students and entrepreneurs) and the Young Professional tier; it also welcomes retirees and states no senior-specific stage. The January–March 2027 events on the about page show weekdays and dates without years; those weekdays match 2027.
- Career stages (2026-12-29): Pittsburgh Professional Women (PPW) also says "A new option for young professional women college through age 30."; this audience wording (young professionals defined by age) is recorded only as a note. Source: https://www.pittsburghprofessionalwomen.com/

Logo on file: `registry/logos/pittsburgh-professional-women-ppw.png`.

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

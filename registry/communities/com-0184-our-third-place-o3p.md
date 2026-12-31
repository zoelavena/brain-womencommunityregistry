---
id: com-0184
type: community
name: "Our Third Place (O3P)"
url: https://www.o3p.com/
regions: [US-CA, US-NY]
cities: ["Los Angeles", "New York City", London]
format: in-person
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Monthly membership"
    kind: dues-tier
    amount: 18
    period: month
    includes: "'$18/' and 'month'; 'Billed monthly. Cancel anytime.'; currency not stated"
    basis: claimed
  - name: "Annual membership"
    kind: dues-tier
    amount: 179
    period: year
    includes: "'$179/' and 'year'; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: open
socials:
  - https://www.instagram.com/ourthirdplace_hq
  - https://www.linkedin.com/company/our-third-place/
event_platforms:
  - platform: own-site
    url: http://member.o3p.com/all-events
offers:
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.o3p.com/
    note: "Confirmed on official page (https://www.o3p.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: stale
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Women in Media & Tech Wellness Mixer, Wed 7 Oct 2026, SF, with Spring Fertility ([Tech Week](https://www.tech-week.com/calendar/sf/events/women-in-media-and-tech-wellness-mixer-481da725-1538-4799-95c2-2ba97a7a92af)) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.o3p.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.o3p.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.o3p.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.o3p.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.o3p.com/membership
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
join_url: https://www.o3p.com/membership
---

# Our Third Place (O3P)

## The spill

Filed from `registry/candidates.md` (US (chapters incl. San Francisco, Los Angeles, New York City; London), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.o3p.com/) and [membership page](https://www.o3p.com/membership), opened 2026-12-24): "A community built for women who crave connection beyond business cards"; "a friendship-first community of women". Claims "1,800+ Members Globally", "34+ Active City Chapters". Membership USD 18/month or USD 179/year, "No approval process; all are welcome." Local dinners in groups of 4 to 8 women, brunches, field trips, Slack community. Women's community for professional connection, not tech-specific: adjacent under the 2026-12-06 rule.

Additional notes from backfill:
- 'Cancel anytime. No application review period.' One experience per quarter is included; that is a benefit, not a quarterly price. Testimonials ignored. No dated events shown.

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

- **Regions:** now `[US-CA, US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

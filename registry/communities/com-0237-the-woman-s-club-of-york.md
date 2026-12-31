---
id: com-0237
type: community
name: "The Woman’s Club of York"
url: https://thewomansclubofyork.org/about/
regions: [US-PA]
cities: [York]
reach: local
format: in-person
cost_model: membership
focus_areas: [general-tech]
price_tiers:
  - name: "Membership dues"
    kind: dues-tier
    amount: 50
    period: year
    includes: "currency not stated"
    basis: claimed
  - name: "Lunch, Meeting & Program — Members"
    kind: event-ticket
    amount: 29
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Lunch, Meeting & Program — Guests"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Meeting and program without lunch — Members"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Fall Fundraiser Luncheon — Members"
    kind: event-ticket
    amount: 55
    period: per-event
    includes: "currency not stated"
    basis: claimed
  - name: "Fall Fundraiser Luncheon — Guests"
    kind: event-ticket
    amount: 60
    period: per-event
    includes: "currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: application
  selective: not-stated
event_platforms:
  - platform: own-site
    url: https://thewomansclubofyork.org/all-events/
offers:
  - type: networking-events
    claim: "Monthly luncheon, meeting and program"
    delivered: members-only
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://thewomansclubofyork.org/all-events/
    note: "Confirmed on official page (https://thewomansclubofyork.org/all-events/) on 2026-12-31, gated behind membership/portal."
events_12m:
  count: 9
  as_of: 2026-12-31
  coverage: partial
  events:
    - date: 2026-09-18
      title: "New Member Welcome Reception: “Getting to Know You”"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2026-10-15
      title: "Fall Fundraiser Luncheon and Card Party"
      url: https://thewomansclubofyork.org/all-events/
      city: York
    - date: 2026-11-20
      title: "Leg Up Farm"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2026-12-15
      title: "Christmas Musical Luncheon: “Bringing Tidings to One and All”"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2027-01-15
      title: "Luncheon and Card/Games Party"
      url: https://thewomansclubofyork.org/all-events/
      city: York
    - date: 2027-02-19
      title: "February Luncheon: Katallasso Family Health Center"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2027-03-19
      title: "March Luncheon: Entrepreneurship"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2027-04-16
      title: "Do You See What EYE See: Pollinator Vision"
      url: https://thewomansclubofyork.org/all-events/
    - date: 2027-05-21
      title: "Woman’s Club of York Annual Spring Luncheon"
      url: https://thewomansclubofyork.org/all-events/
next_event:
  date: 2027-01-15
  city: York
  url: https://thewomansclubofyork.org/all-events/
  title: "Luncheon and Card/Games Party"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: York Pennsylvania women's professional association monthly meeting search; 2026-2027 Event Calendar (found 2026-12-31; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://thewomansclubofyork.org/about/
    kind: official-site
    accessed: 2026-12-31
    supports: [name, url]
    verified_by: assistant
  - url: https://thewomansclubofyork.org/all-events/
    kind: official-site
    accessed: 2026-12-31
    supports: [offers]
    verified_by: assistant
  - url: https://thewomansclubofyork.org/membership/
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
join_url: https://thewomansclubofyork.org/membership/
---

# The Woman’s Club of York

## The spill

Filed from `registry/candidates.md` (US (York, PA), found 2026-12-31) during the December 2026 candidate clean-up.

V (official [main page](https://thewomansclubofyork.org/all-events/), [page 2](https://thewomansclubofyork.org/about/), [page 3](https://thewomansclubofyork.org/membership/), [page 4](https://thewomansclubofyork.org/wp-content/uploads/2026/06/Membership-Application.pdf), opened 2026-12-31 morning): a women's civic and social club dating to 1904. Holds monthly luncheons, meetings and programs, usually on the third Friday at the Country Club of York. Membership dues $50 a year by application form. Regular programs: members $29, guests $35; members may attend the meeting and program without lunch at no charge. Next: luncheon and card/games party 15 Jan 2027 in York. U: cancellation terms, whether volunteer-run. Social and civic club; primary or exclusion for Zoe to confirm.

Additional notes from backfill:
- Years for the calendar entries follow the heading 2026-2027 Event Calendar. Cities are recorded only where the event entry itself names the city; the page says most events are at the Country Club of York.
- No social account links were found on the pages read.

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

- From first-touch notes (unverified): cancellation terms, whether volunteer-run.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

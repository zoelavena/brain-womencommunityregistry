---
id: com-0035
type: community
name: "Nanaimo Women's Business Network (NWBN)"
url: https://www.nanaimowbn.com/
regions: [CA-BC]
cities: [Nanaimo]
reach: local
format: in-person
cost_model: unverified
cost_terms:
  refund_note: "Event tickets: full refund if cancelled more than 72 hours before the event; no refund within 72 hours. Cancel a reservation by emailing the organization."
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.nanaimowbn.com/events
offers:
  - type: networking-events
    claim: "Monthly themed events"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nanaimowbn.com/
    note: "Confirmed on official page (https://www.nanaimowbn.com/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-16
      title: "Member Displays - Dec 2026"
      url: https://www.nanaimowbn.com/event-details-registration/member-displays-dec-2026
      city: Nanaimo
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Twists & Turns, Wed 16 Dec 2026 (NWBN events page) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nanaimowbn.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.nanaimowbn.com/general-5
    kind: official-site
    accessed: 2026-12-27
    supports: [cost_terms]
    verified_by: assistant
  - url: https://www.nanaimowbn.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.nanaimowbn.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nanaimowbn.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nanaimowbn.com/event-details-registration/member-displays-dec-2026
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
join_url: https://www.nanaimowbn.com/membershipbenefits
---

# Nanaimo Women's Business Network (NWBN)

## The spill

Filed from `registry/candidates.md` (CA-BC (Nanaimo), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.nanaimowbn.com/) and [events](https://www.nanaimowbn.com/events), opened 2026-12-08 afternoon): "Inspire. Educate. Motivate. Empower." Monthly themed events "where entrepreneurs, business leaders, and diverse voices in the community are welcomed" ("You Don't Have To Be A Business Owner To Attend"); paid membership with member-priced tickets and members-only display tables. **Events:** Twists & Turns and Member Displays, Wed 16 Dec 2026, Nanaimo Golf Club. U: membership and ticket prices (not shown on the pages opened). Not tech-specific: women's business (in scope as primary).

Additional notes from backfill:
- Paid membership with member-priced tickets; membership and ticket prices not shown. Upcoming: Marketing Lab (Jan 27, 2027) and IWD2027 (Mar 31, 2027), outside the 12-month window.
- Career stages (2026-12-29): Nanaimo Women's Business Network (NWBN) says "The NWBN is dedicated to supporting community members, entrepreneurs, and business professionals in achieving their highest potential." (`founder`). Source: https://www.nanaimowbn.com/

Logo on file: `registry/logos/nanaimo-womens-business-network-nwbn.png`.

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

- From first-touch notes (unverified): membership and ticket prices (not shown on the pages opened).

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

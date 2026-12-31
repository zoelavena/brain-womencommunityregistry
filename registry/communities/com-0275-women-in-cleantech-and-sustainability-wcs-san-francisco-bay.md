---
id: com-0275
type: community
name: "Women in Cleantech and Sustainability (WCS) — San Francisco Bay Area Chapter"
url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
org_type: chapter
regions: [US-CA]
cities: ["San Francisco"]
reach: local
format: in-person
cost_model: unverified
career_stages: [student]
focus_areas: [general-tech]
top_career_stage: student
event_platforms:
  - platform: own-site
    url: https://www.womenincleantechsustainability.org/events/
  - platform: Luma
    url: https://luma.com/user/womencleantech
  - platform: Luma
    url: https://luma.com/wcs
  - platform: "Google Calendar"
    url: https://calendar.google.com/calendar?cid=d29tZW5jbGVhbnRlY2hzdXN0YWluYWJpbGl0eS5vcmdfNDBra3I1OG5yZXZvOG41b2pwdnFmbm45Y29AZ3JvdXAuY2FsZW5kYXIuZ29vZ2xlLmNvbQ
offers:
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
    note: "Confirmed on official page (https://www.womenincleantechsustainability.org/chapters/sf-chapter/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "Café Cheer with Cozy Connections: A WCS SF Pre-Holiday Networking Social"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
    - date: 2026-09-26
      title: "Turning: A Fall Release Walk"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
    - date: 2026-07-24
      title: "WCS SF Lakeside Picnic & Networking: Connect, Recharge, and Grow"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
next_event:
  date: 2027-01-08
  url: https://luma.com/kbg6gitg
  title: "Monthly Virtual Networking (Members Only)"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Reverse Pitch Night: Cleantech & Sustainability Investors, Mon 5 Oct 2026, SF, with Innovation Norway ([Tech Week](https://www.tech-week.com/calendar/sf/events/reverse-pitch-night-cleantech-and-sustainability-investors-d50db0ce-3431-4fbb-a31a-be272a0f5d12)); the event names WCS, not the chapter (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://luma.com/kbg6gitg
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms, next_event]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/wcs-membership/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/womencleantech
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
price_notes: "Checked 2026-12-31: WCS corporate membership tiers start at $500/year (Startup) up to $8,000/year (Champion); individual membership dues were not visible on the opened pages."
join_url: https://www.womenincleantechsustainability.org/wcs-membership/corporate-membership/
contact_url: https://www.womenincleantechsustainability.org/contact/
---

# Women in Cleantech and Sustainability (WCS) — San Francisco Bay Area Chapter

## The spill

Filed from `registry/candidates.md` (US (San Francisco Bay Area), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [SF chapter page](https://www.womenincleantechsustainability.org/chapters/sf-chapter/), opened 2026-12-24): "The mission of the San Francisco Bay Area Chapter is to foster a regional WCS community of professionals that connects, cultivates and creates new opportunities for participants through events focused on Northern California"; "known for our social outing events such as hikes, beach clean ups, and other excursions." Upcoming: The Power of US: Women Shaping What's Next Together, 21 Jan 2027, San Francisco. U: membership cost.

Additional notes from backfill:
- Past events are paginated (pages 1-9); only the first page was read, so the count is a minimum. January 21, 2027 event is outside the window. No prices shown.
- Career stages (2026-12-29): Women in Cleantech and Sustainability (WCS) — San Francisco Bay Area Chapter says "To qualify for a student membership" (`student`). Source: https://www.womenincleantechsustainability.org/wcs-membership/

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

- From first-touch notes (unverified): membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

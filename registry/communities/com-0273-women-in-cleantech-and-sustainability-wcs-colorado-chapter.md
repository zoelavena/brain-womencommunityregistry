---
id: com-0273
type: community
name: "Women in Cleantech and Sustainability (WCS) — Colorado Chapter"
url: https://www.womenincleantechsustainability.org/colorado-chapter/
org_type: chapter
regions: [US-CO]
cities: ["Denver and Boulder"]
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
    evidence: https://www.womenincleantechsustainability.org/colorado-chapter/
    note: "Confirmed on official page (https://www.womenincleantechsustainability.org/colorado-chapter/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-08
  url: https://luma.com/kbg6gitg
  title: "Monthly Virtual Networking (Members Only)"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Denver women in tech events search on Luma; Women in Cleantech - RiNo Beer Garden Happy Hour (Luma, opened; past event) (found 2026-12-20; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenincleantechsustainability.org/colorado-chapter/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenincleantechsustainability.org/colorado-chapter/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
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
  - url: https://www.womenincleantechsustainability.org/colorado-chapter/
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

# Women in Cleantech and Sustainability (WCS) — Colorado Chapter

## The spill

Filed from `registry/candidates.md` (US (Denver and Boulder), found 2026-12-20) during the December 2026 candidate clean-up.

V (community-run [Luma event page](https://luma.com/wcs-9m18), official [Colorado chapter page](https://www.womenincleantechsustainability.org/colorado-chapter/) and [membership page](https://www.womenincleantechsustainability.org/wcs-membership/), opened 2026-12-20 morning): the chapter's mission is "to foster a regional WCS community of professionals that connects, cultivates and creates new opportunities for participants through events focused on the Denver and Boulder areas"; known for hikes, clean-ups and excursions. The Luma page invites "women and allies working across climate, energy, sustainability, and emerging technologies". Membership: "Individual & Student $70–150", plus a WCS Access Pass. U: dated upcoming Colorado events.

Additional notes from backfill:
- Page names FoundHER in Climate 2026, 2026 Reverse Pitch and 2026 Pitch Competition without dates. No prices shown.
- Career stages (2026-12-29): Women in Cleantech and Sustainability (WCS) — Colorado Chapter says "To qualify for a student membership" (`student`). Source: https://www.womenincleantechsustainability.org/wcs-membership/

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

- From first-touch notes (unverified): dated upcoming Colorado events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CO]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

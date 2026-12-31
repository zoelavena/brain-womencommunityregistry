---
id: com-0246
type: community
name: "Vibe Code Mama"
url: https://www.vibecodemama.org/
regions: [US-NY, US-CA]
cities: ["Los Angeles", "New York", "Tech Week programs in NY", "LA and SF"]
format: in-person
cost_model: free
price_tiers:
  - name: "Claude SMB workshops"
    kind: event-ticket
    amount: 0
    includes: "'Free hands-on workshops for women building businesses.'"
    basis: claimed
  - name: "Demo Nights"
    kind: event-ticket
    amount: 0
    includes: "'Free RSVP'"
    basis: claimed
sectors: [tech]
focus_areas: [data-ai]
access:
  join_route: invite-only
  waitlist: open
socials:
  - https://www.instagram.com/vibecodemama
  - https://www.linkedin.com/company/vibecodemama/
event_platforms:
  - platform: Luma
    url: https://luma.com/user/vibecodemama
offers:
  - type: networking-events
    claim: "Demo Nights and monthly showcases"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.vibecodemama.org/
    note: "Confirmed on official page (https://www.vibecodemama.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-26
  city: "Los Angeles"
  url: https://luma.com/gffq1br3
  title: "Claude SMB Workshop with Vibe Code Mama: Los Angeles"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Tech Week official calendar (Tech Week MCP); Vibe Code Mama Presents: AI Creator Salon with Michelle Phan, Mon 12 Oct 2026, LA ([Tech Week](https://www.tech-week.com/calendar/la/events/vibe-code-mama-presents-ai-creator-salon-with-michelle-phan-e9ad6711-3a67-47bb-a396-a3dd4cda83de)); co-host of Female Founder Collective build labs (8 Oct SF virtual, 15 Oct LA) (found 2026-12-24; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.vibecodemama.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.vibecodemama.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/gffq1br3
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.vibecodemama.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.vibecodemama.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/vibecodemama
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.vibecodemama.org/join/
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
join_url: https://www.vibecodemama.org/join/
newsletter_url: https://vibecodemama.beehiiv.com/p/edit-019-fall-back-to-yourself-issue
---

# Vibe Code Mama

## The spill

Filed from `registry/candidates.md` (US (New York, Los Angeles; Tech Week programs in NY, LA and SF), found 2026-12-24) during the December 2026 candidate clean-up.

V (official [homepage](https://www.vibecodemama.org/) and [join page](https://www.vibecodemama.org/join), opened 2026-12-24): page title "AI Adoption Community for Women"; "Where ambitious women go from AI FOMO to AI builder." Community: "an invite-only, complimentary WhatsApp community" joined by request. Tinker Labs and Demo Nights, free hands-on Claude workshops for women building businesses in New York, Los Angeles or Toronto; paid advisory. U: membership beyond the free WhatsApp community.

Additional notes from backfill:
- 'invite-only, complimentary WhatsApp community'. Tinker Lab waitlist is offered. No dated events shown.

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

- From first-touch notes (unverified): membership beyond the free WhatsApp community.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY, US-CA]`. Previous value: `[US]` (filed 2026-12-31).

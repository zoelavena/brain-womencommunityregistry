---
id: com-0231
type: community
name: "The Latina Speaking Network"
url: https://www.latinaspeakingnetwork.com/
org_type: nonprofit
regions: [US-IL]
cities: [Chicago]
reach: local
format: in-person
cost_model: free
price_tiers:
  - name: "Hermanas community"
    kind: dues-tier
    amount: 0
    includes: "'FREE hermanas community'"
    basis: claimed
career_stages: [founder]
socials:
  - https://www.tiktok.com/@latinaspeakingnetwork
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/cc/the-latina-speaking-network-4756393/
audience_focus: [latin-identified]
focus_areas: [general-tech]
offers:
  - type: peer-circles
    claim: "Group coaching cohort"
    delivered: partial
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "Cohort begins September 2026; virtual sessions September 18, October 16 and November 13, 2026"
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.eventbrite.com/cc/the-latina-speaking-network-4756393/
    note: "Mentioned briefly on https://www.eventbrite.com/cc/the-latina-speaking-network-4756393/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-18
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
    - date: 2026-10-16
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
    - date: 2026-11-13
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Chicago Latina women search; Tu Voz Importa: Virtual Speaking Circle for Latinas, Fri 18 Dec 2026, 11am–1pm, on the &Rise events page (opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.latinaspeakingnetwork.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.latinaspeakingnetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.latinaspeakingnetwork.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.latinaspeakingnetwork.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.latinaspeakingnetwork.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.eventbrite.com/cc/the-latina-speaking-network-4756393/
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0231-coh-001
    name: "group coaching cohort"
    kind: cohort
    dates_note: "Our next group coaching cohort begins in September 2026!"
    cycle_status: started
    source_url: https://www.latinaspeakingnetwork.com/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
---

# The Latina Speaking Network

## The spill

Filed from `registry/candidates.md` (US (Chicago), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [homepage](https://www.latinaspeakingnetwork.com/) and the [&Rise event page](https://www.womenrisechicago.org/events/tu-voz-importa-virtual-speaking-circle-for-latinas), opened 2026-12-16 morning): "a supportive comunidad and platform created with our culture, stories, and latinidad at its heart", offering public speaking coaching for Latinas; "The Latina Speaking Network is a program designed to empower Latina women"; group coaching cohort dates 18 Sep, 16 Oct and 13 Nov 2026; site menu includes "FREE hermanas community". "You do not have to be Latina to join." Founded by Jennifer Solarte, also founder of the nonprofit &Rise. Borderline: a coaching program and community of one founder. U: cost, how the free community works.

Additional notes from backfill:
- Group coaching price not shown. Testimonials ignored.
- Career stages (2026-12-29): The Latina Speaking Network says "Are you a Latina professional, entrepreneur" (`founder`). Source: https://www.latinaspeakingnetwork.com/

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

- From first-touch notes (unverified): cost, how the free community works.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-IL]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

---
id: com-0091
type: community
name: "Cyber Ladies"
url: https://www.cyberladies.org/
regions: [US-DC, US-CA, US-NY]
cities: ["Washington, DC", "Washington DC", "San Francisco", "New York"]
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, cybersecurity, tech-leadership]
event_platforms:
  - platform: own-site
    url: https://www.cyberladies.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.cyberladies.org/
    note: "Confirmed on official page (https://www.cyberladies.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.cyberladies.org/
    note: "Confirmed on official page (https://www.cyberladies.org/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-10
      title: "Cyber Ladies & WIIT Happy Hour (Washington, DC)"
      url: https://www.cyberladies.org/
      city: "Washington, DC"
    - date: 2026-12-02
      title: "Cyber Ladies Holiday Reception (Washington, DC)"
      url: https://www.cyberladies.org/
      city: "Washington, DC"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC women in cybersecurity search (events page in results) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.cyberladies.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.cyberladies.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms, events_12m]
    verified_by: assistant
  - url: https://www.cyberladies.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cyberladies.org/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.cyberladies.org/about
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
org_type: nonprofit
---

# Cyber Ladies

## The spill

Filed from `registry/candidates.md` (US (Washington DC; dinners and socials "across D.C., San Francisco, New York, and beyond"), found 2026-12-16) during the December 2026 candidate clean-up.

V (browser: official [homepage](https://www.cyberladies.org/) and [events page](https://www.cyberladies.org/events), opened 2026-12-16 morning in the browser; plain fetch got 403): calls itself "community-led", "EMPOWERING WOMEN TO LEAD IN CYBER & AI", "Powered by Vivid Strategies LLC". Offers "Networking Dinners & Socials", "Mentorship & Support" and "Community Spotlights", with a "JOIN NOW" button. Homepage events: "Cyber Ladies & WIIT Happy Hour", November 10, 2026, Washington, DC, and "Cyber Ladies Holiday Reception", December 2, 2026, DC. The events page lists "Summer Social" (July 9, 2026), "VIP Executive Suite Experience" (July 27, 2026), "Fall Wine Tour" (October 2026) and "Annual Holiday Reception & Dinner" (December 2026); the two lists differ, so one may be out of date. U: membership cost, legal form, which events page is current.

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

- From first-touch notes (unverified): membership cost, legal form, which events page is current.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-DC, US-CA, US-NY]`. Previous value: `[US]` (filed 2026-12-31).

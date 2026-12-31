---
id: com-0283
type: community
name: "Women in Technology (WIT), DC area"
url: https://www.womenintechnology.org/
org_type: registered-charity
regions: [US-DC, US-MD, US-VA]
cities: ["Washington DC"]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
sectors: [tech, cross-industry]
focus_areas: [tech-leadership]
socials:
  - https://www.linkedin.com/company/11190298/
  - https://www.youtube.com/channel/UCyrSZ8ZHdmwjNSKChdkgTXA
  - https://www.facebook.com/WITWomenDC
  - https://www.twitter.com/WITWomen
  - https://www.instagram.com/wit_washington_dc
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenintechnology.org/
    note: "Confirmed on official page (https://www.womenintechnology.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.womenintechnology.org/
    note: "Confirmed on official page (https://www.womenintechnology.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Washington DC women in tech search; WIT Holiday Party, Wed 16 Dec 2026 (its events page, opened) (found 2026-12-15; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.womenintechnology.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.womenintechnology.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.womenintechnology.org/about-wit
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.womenintechnology.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenintechnology.org/event-listing
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.womenintechnology.org/membership-committee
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
join_url: https://www.womenintechnology.org/membership-committee
---

# Women in Technology (WIT), DC area

## The spill

Filed from `registry/candidates.md` (US (Washington DC, Maryland and Virginia), found 2026-12-15) during the December 2026 candidate clean-up.

V (official [homepage](https://www.womenintechnology.org/) and [events page](https://www.womenintechnology.org/wit-events), opened 2026-12-15): "a regional 501(c)(3) organization dedicated to advancing women in technology careers in the DC metro area"; "Since 1994"; programs Accelerate(Her), Girls in Technology, the Mentor-Protégé Program and the Leadership Foundry (board-service preparation for executive women); a Leadership Awards (28th annual) and job fairs; upcoming events include the Holiday Party (16 Dec 2026), Mentor Protégé Program 56 graduation (12 Jan 2027) and WIT.Connect (21 Jan 2027). U: membership price. Not the same organization as WIT in Atlanta.

Additional notes from backfill:
- Listed Mentor Protege session is January 12, 2027, outside the events window. No prices shown.
- Career stages (2026-12-29): Women in Technology (WIT), DC area says "Helps established and new women business owners" (`founder`). Source: https://www.womenintechnology.org/about-wit

Logo on file: `registry/logos/women-in-technology-wit-dc-area.png`.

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

- From first-touch notes (unverified): membership price.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-DC, US-MD, US-VA]`. Previous value: `[US]` (filed 2026-12-31).

---
id: com-0105
type: community
name: "eWomenNetwork — Albany/Greater Capital Region Chapter"
url: https://www.ewomennetwork.com/chapters/553
org_type: chapter
regions: [US-NY]
reach: local
format: in-person
cost_model: unverified
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
offers:
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ewomennetwork.com/event/platinum-summit-2027-02-23-2027-12450/register
    note: "Confirmed on official page (https://www.ewomennetwork.com/event/platinum-summit-2027-02-23-2027-12450/register) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.ewomennetwork.com/event
    note: "Confirmed on official page (https://www.ewomennetwork.com/event) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: albanywomenleaders.org New York directory (opened) (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.ewomennetwork.com/chapters/553
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/553
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/chapters/553
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.ewomennetwork.com/event/platinum-summit-2027-02-23-2027-12450/register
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
join_url: https://www.ewomennetwork.com/join-platinum
contact_url: https://www.ewomennetwork.com/contactus
---

# eWomenNetwork — Albany/Greater Capital Region Chapter

## The spill

Filed from `registry/candidates.md` (US (Albany / Greater Capital Region, NY), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [chapter page](https://www.ewomennetwork.com/chapters/553), opened 2026-12-26 morning): headed "Albany/Greater Capital Region Chapter"; unlike the Buffalo and Saratoga Springs pages, it does not say the chapter is looking for a managing director. Upcoming local events listed are national ones: PLATINUM Summit 2027, 23 Feb 2027 (San Diego), and Conference 2027, 4 Aug 2027. Likely chapter of eWomenNetwork. U: whether a managing director leads the chapter, local events, membership cost.

Additional notes from backfill:
- Likely chapter of eWomenNetwork. Upcoming local events listed are national: PLATINUM Summit 2027 (23 Feb 2027) and Conference 2027 (4 Aug 2027), outside the events window. No chapter prices shown.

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

- From first-touch notes (unverified): whether a managing director leads the chapter, local events, membership cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

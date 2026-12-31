---
id: com-0214
type: community
name: "Society of Professional Women (SPW)"
url: https://spwmainline.com/
regions: [US-PA]
cities: [Malvern, Philadelphia, "Main Line / Wayne"]
reach: provincial-state
format: in-person
cost_model: unverified
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/spwmainline
  - https://www.facebook.com/SPWmainline/
  - https://www.linkedin.com/company/spwmainline/
event_platforms:
  - platform: own-site
    url: https://spwmainline.com/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://spwmainline.com/
    note: "Confirmed on official page (https://spwmainline.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://spwmainline.com/
    note: "Confirmed on official page (https://spwmainline.com/) on 2026-12-31."
events_12m:
  count: 2
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-11-18
      title: "SPW Trademark: Leading with Impact: A Fireside Chat"
      url: https://spwmainline.com/events
      city: Malvern
    - date: 2026-12-04
      title: "Gold Leaf Celebration"
      url: https://spwmainline.com/events
      city: Philadelphia
next_event:
  date: 2027-02-11
  city: Malvern
  url: https://spwmainline.com/events
  title: "Trademark: The New I in AI: Build Creativity's Business ROI in The Imagination Era"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Philadelphia chamber of commerce women's network search (found 2026-12-28; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://spwmainline.com/
    kind: official-site
    accessed: 2026-12-28
    supports: [name, url]
    verified_by: assistant
  - url: https://spwmainline.com/events
    kind: official-site
    accessed: 2026-12-28
    supports: [offers]
    verified_by: assistant
  - url: https://spwmainline.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://spwmainline.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://spwmainline.com/events-overview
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
who_can_join: women-focused-open-to-all
join_url: https://spwmainline.com/join-the-main-line-chamber
contact_url: https://spwmainline.com/contact
---

# Society of Professional Women (SPW)

## The spill

Filed from `registry/candidates.md` (US (Main Line / Wayne, PA; Philadelphia region), found 2026-12-28) during the December 2026 candidate clean-up.

V (official [about](https://spwmainline.com/about) and [events](https://spwmainline.com/events), opened 2026-12-28 morning): "a community for you and of you"; "professional women at every stage"; welcomes men who support the work. Address 175 Strafford Ave, Wayne, PA. Programs in the menu: Women Helping Women mentorship, No Limits Leadership. Events: SPW Trademark fireside chat, Wednesday, November 18, 2026, The Desmond Malvern; Gold Leaf Celebration, Friday, December 4, 2026, Philadelphia Country Club; Trademark event, Thursday, February 11, 2027, The Desmond Malvern. Claims a community of more than 4,000. U: dues.

Additional notes from backfill:
- Says it is for "professional women at every stage", so no single career stage. Claims a community of more than 4,000. No dues found. Gold Leaf Celebration is at Philadelphia Country Club.

Logo on file: `registry/logos/society-of-professional-women-spw.png`.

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

- From first-touch notes (unverified): Women Helping Women mentorship, No Limits Leadership.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-PA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

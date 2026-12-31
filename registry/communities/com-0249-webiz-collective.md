---
id: com-0249
type: community
name: "WEbiz Collective"
url: https://www.webizcollective.com/
regions: [US-WA]
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.instagram.com/webizcollective
  - https://www.facebook.com/groups/1843960979120132
event_platforms:
  - platform: own-site
    url: https://www.webizcollective.com/events
offers:
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.webizcollective.com/
    note: "Confirmed on official page (https://www.webizcollective.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.webizcollective.com/
    note: "Confirmed on official page (https://www.webizcollective.com/) on 2026-12-31."
  - type: online-community
    claim: "Online community or member portal described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.webizcollective.com/
    note: "Confirmed on official page (https://www.webizcollective.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-06
  url: https://www.webizcollective.com/events/member-meetup-2027-t2abe
  title: "Monthly member meetup"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Eastside women in business search; Speed Networking for Women Business Owners, 5 Nov 2026 (NewsBreak, search only) and a Kirkland/Redmond member meetup, Tue 6 Oct 2026 (events page excerpt, search only) (found 2026-12-13; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.webizcollective.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.webizcollective.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.webizcollective.com/events
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.webizcollective.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.webizcollective.com/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.webizcollective.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.webizcollective.com/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.webizcollective.com/membership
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
format: hybrid
join_url: https://www.webizcollective.com/membership
contact_url: https://www.webizcollective.com/contact
---

# WEbiz Collective

## The spill

Filed from `registry/candidates.md` (US (Seattle's Eastside: Bothell to Issaquah), found 2026-12-13) during the December 2026 candidate clean-up.

V (official [homepage](https://www.webizcollective.com/), opened 2026-12-13 morning): "a community of female business owners who value relationships, learning, and fun"; "three chapters spanning the Eastside from Bothell to Issaquah"; small-group meetups, workshops, speed networking and retreats, some open to the public and some for members only; a member directory. U: cost.

Additional notes from backfill:
- Membership is offered with no price shown. Some events are reserved for members, with free and discounted access for members; others are open to the public.
- Career stages (2026-12-29): WEbiz Collective says "dynamic community for women entrepreneurs offering events, networking, and support in the Puget Sound and Eastside areas." (`founder`). Source: https://www.webizcollective.com/

Logo on file: `registry/logos/webiz-collective.png`.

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

- From first-touch notes (unverified): cost.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-WA]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

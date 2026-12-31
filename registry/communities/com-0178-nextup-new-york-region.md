---
id: com-0178
type: community
name: "NextUp — New York region"
url: https://www.nextupisnow.org/regions/new-york/
regions: [US-NY]
cities: ["New York City"]
reach: provincial-state
format: hybrid
cost_model: unverified
who_can_join: women-focused-open-to-all
career_stages: [executive]
top_career_stage: executive
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.linkedin.com/company/new-new-york-metro-region/
event_platforms:
  - platform: own-site
    url: https://www.nextupisnow.org/events/
  - platform: own-site
    url: https://www.nextupisnow.org/events/event-calendar/
offers:
  - type: leadership-program
    claim: "Leadership program described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nextupisnow.org/events/2027-01-12-cherry-on-top/
    note: "Mentioned briefly on https://www.nextupisnow.org/events/2027-01-12-cherry-on-top/ on 2026-12-31, without full program details or schedule."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.nextupisnow.org/regions/new-york/, https://www.nextupisnow.org/events/, https://www.nextupisnow.org/events/)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nextupisnow.org/regions/new-york/
    note: "Confirmed on official page (https://www.nextupisnow.org/regions/new-york/) on 2026-12-31."
  - type: job-board
    claim: "Job board described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.nextupisnow.org/regions/new-york/
    note: "Confirmed on official page (https://www.nextupisnow.org/regions/new-york/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: nywomenleaders.org New York directory (opened); remaining NYC name from 2026-12-21 (found 2026-12-22; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.nextupisnow.org/regions/new-york/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.nextupisnow.org/regions/new-york/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.nextupisnow.org/for-members/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.nextupisnow.org/regions/new-york/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.nextupisnow.org/for-members/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.nextupisnow.org/regions/new-york/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.nextupisnow.org/events/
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
join_url: https://www.nextupisnow.org/for-members/
contact_url: https://www.nextupisnow.org/submit-a-ticket/
newsletter_url: https://www.nextupisnow.org/subscribe/
---

# NextUp — New York region

## The spill

Filed from `registry/candidates.md` (US (New York City; New York region), found 2026-12-22) during the December 2026 candidate clean-up.

V (official [New York region page](https://www.nextupisnow.org/regions/new-york/), [about](https://www.nextupisnow.org/about/) and [for members](https://www.nextupisnow.org/for-members/), opened 2026-12-22 morning): "Our mission is to build the next generation of leaders and foster inclusive workplace cultures that advance all people, including women, in business. Open to all genders". 20 regions governed by region boards; leadership development programs, a job board, member directory, Leadership Summit and Executive Forum. "An individual NextUp membership costs $269 for individual members, and $99 for student members annually." The New York region page says "There are currently no upcoming events in the New York region" and lists a region board; virtual events open to all regions are listed for 2027 (for example Cherry on Top, Tue 12 Jan 2027). Formerly Network of Executive Women (NEW), per its social account names. U: recent New York in-person events. Open to everyone that centres women (Zoe, 2026-12-10).

Additional notes from backfill:
- Listed member orientations are in 2027, outside the events window; some are marked Free.
- Career stages (2026-12-29): NextUp — New York region says "Forum offers a unique opportunity for senior and c-suite leaders to connect and learn among their peers" (`executive`). Source: https://www.nextupisnow.org/for-members/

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

- From first-touch notes (unverified): recent New York in-person events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

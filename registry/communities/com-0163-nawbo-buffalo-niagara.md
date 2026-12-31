---
id: com-0163
type: community
name: "NAWBO Buffalo Niagara"
url: https://nawbowny.org/
org_type: chapter
regions: [US-NY]
cities: [Buffalo, Buffalo-Niagara]
reach: local
format: in-person
cost_model: unverified
career_stages: [founder]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/NAWBOWNY
  - https://x.com/nawbowny
  - https://www.instagram.com/nawbowny
  - https://www.linkedin.com/company/nawbo-buffalo-niagara/
  - https://www.youtube.com/channel/UC0X1KD10dqjXAL9RavZszVg
event_platforms:
  - platform: own-site
    url: https://nawbowny.org/events/
offers:
  - type: networking-events
    claim: "Networking: Coffee & Conversation"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbowny.org/
    note: "Confirmed on official page (https://nawbowny.org/) on 2026-12-31."
  - type: networking-events
    claim: "Dinner Meeting"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbowny.org/
    note: "Confirmed on official page (https://nawbowny.org/) on 2026-12-31."
  - type: volunteering
    claim: "Advocacy Committee Meeting"
    delivered: partial
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://nawbowny.org/
    note: "Mentioned briefly on https://nawbowny.org/ on 2026-12-31, without full program details or schedule."
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
next_event:
  date: 2027-01-07
  city: Buffalo
  url: https://nawbowny.org/event/networking-coffee-conversation-january/
  title: "Networking: Coffee & Conversation – January"
status: active
added: 2026-12-31
found_via: directory-or-list
found_via_note: "directory: albanywomenleaders.org New York directory (opened); also in the Buffalo women entrepreneurs event search (found 2026-12-26; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://nawbowny.org/
    kind: official-site
    accessed: 2026-12-26
    supports: [offers]
    verified_by: assistant
  - url: https://nawbowny.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://nawbowny.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://nawbowny.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://nawbowny.org/about/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://nawbowny.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbowny.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://nawbowny.org/event/networking-coffee-conversation-january/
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
contact_url: https://nawbowny.org/contact/
newsletter_url: https://nawbowny.org/newsletter/
---

# NAWBO Buffalo Niagara

## The spill

Filed from `registry/candidates.md` (US (Buffalo-Niagara, NY), found 2026-12-26) during the December 2026 candidate clean-up.

V (official [homepage](https://nawbowny.org/) and [events](https://nawbowny.org/events/), opened 2026-12-26 morning): "The National Association of Women Business Owners (NAWBO) – Buffalo Niagara Chapter, a registered 501(c)(6) organization, has been empowering women business owners since 1994." Offers: dinner meetings, informal gatherings, educational programs, advocacy, committees (Advocacy, Next Gen), mentoring, member directory, WOMANink newsletter. Upcoming: Networking: Coffee & Conversation, 7 Jan 2027, 10–11 am, free, "Open to everyone, no membership required"; Free NYS MWBE Certification Workshop, 7 Jan 2027; dinner meetings monthly; Each One Reach One 2027, 12 May 2027. Likely chapter of NAWBO. U: membership cost.

Additional notes from backfill:
- Likely chapter of NAWBO. Listed events run January to June 2027, outside the events window. Coffee & Conversation is "free" and "Open to everyone, no membership required." No membership prices shown.
- Career stages (2026-12-29): NAWBO Buffalo Niagara says "has been helping women entrepreneurs thrive since 1994." (`founder`). Source: https://nawbowny.org/about/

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

- **Regions:** now `[US-NY]`. Previous value: `[US]` (filed 2026-12-31).
- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

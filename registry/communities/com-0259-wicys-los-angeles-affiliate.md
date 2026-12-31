---
id: com-0259
type: community
name: "WiCyS Los Angeles Affiliate"
url: https://www.wicys.org/organizer/wicys-los-angeles/
regions: [US-CA]
cities: ["Los Angeles"]
reach: local
format: in-person
cost_model: unverified
sectors: [tech]
focus_areas: [cybersecurity]
socials:
  - https://www.facebook.com/wicys
  - https://www.twitter.com/WiCySorg
  - https://www.instagram.com/wicysorg
  - https://www.linkedin.com/company/women-in-cybersecurity-wicys/
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/initiatives/programs/
    note: "Confirmed on official page (https://www.wicys.org/initiatives/programs/) on 2026-12-31."
  - type: conference
    claim: "Annual conference, summit or flagship forum described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/organizer/wicys-los-angeles/
    note: "Confirmed on official page (https://www.wicys.org/organizer/wicys-los-angeles/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wicys.org/organizer/wicys-los-angeles/
    note: "Confirmed on official page (https://www.wicys.org/organizer/wicys-los-angeles/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles women in cybersecurity search; WiCyS Los Angeles Affiliate Open House, Tue 19 May 2026, 8–9pm, virtual (WiCyS event page, opened), and Reboot and Reconnect!, Sat 13 Jun 2026, 10am–1:30pm, Microsoft office at Playa Vista, free (WiCyS event page, opened) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wicys.org/organizer/wicys-los-angeles/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wicys.org/organizer/wicys-los-angeles/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.wicys.org/organizer/wicys-los-angeles/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wicys.org/organizer/wicys-los-angeles/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wicys.org/wicys-2027-sponsorship/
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
org_type: chapter
who_can_join: women-focused-open-to-all
join_url: https://www.wicys.org/benefits/
contact_url: https://www.wicys.org/contact/
newsletter_url: https://www.wicys.org/subscribe/
---

# WiCyS Los Angeles Affiliate

## The spill

Filed from `registry/candidates.md` (US (Los Angeles), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [organizer page](https://www.wicys.org/organizer/wicys-los-angeles/) and two event pages, opened 2026-12-16 morning): a WiCyS professional affiliate for Los Angeles, contact email on the page; the Open House invited people "to meet the community, hear what they are planning for the affiliate, and help shape what comes next"; Reboot and Reconnect was for "A student exploring cybersecurity", people "Looking for your first role", "Growing your career in security or privacy" and "A seasoned professional wanting to give back", with networking, career discussions and mentors. A WiCyS site search also lists "WiCyS LA Affiliate / Los Angeles Official Cybersecurity Summit" (booth). The organizer page showed no upcoming events on this run. Same family as WiCyS NY Metro, Silicon Valley, Utah, Western Washington and Austin already listed. U: membership cost, cadence, volunteer status.

Additional notes from backfill:
- Page lists WiCyS-wide conferences; no affiliate-specific dated events or prices captured.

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

- From first-touch notes (unverified): membership cost, cadence, volunteer status.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).

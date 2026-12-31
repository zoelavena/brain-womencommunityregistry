---
id: com-0045
type: community
name: "#LatinaGeeks — Los Angeles Chapter"
url: https://latinageeks.com/chapters/los-angeles/
org_type: registered-charity
regions: [US-CA]
cities: [Pomona, "Los Angeles"]
reach: local
format: hybrid
cost_model: free
career_stages: [founder]
audience_focus: [latin-identified]
sectors: [tech, cross-industry]
focus_areas: [data-ai]
event_platforms:
  - platform: own-site
    url: https://latinageeks.com/events/
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://latinageeks.com/member/
    note: "Mentioned briefly on https://latinageeks.com/member/ on 2026-12-31, without full program details or schedule."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://latinageeks.com/chapters/los-angeles/
    note: "Confirmed on official page (https://latinageeks.com/chapters/los-angeles/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://latinageeks.com/chapters/los-angeles/
    note: "Confirmed on official page (https://latinageeks.com/chapters/los-angeles/) on 2026-12-31."
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-04
      title: "Unlocking Your Digital Assistant | Simple Tools for Work & Everyday Life"
      url: https://latinageeks.com/event/unlocking-your-digital-assistant-for-work-and-life/?event_date=2026-06-04
    - date: 2026-07-10
      title: "2026 #LatinaGeeks Day Celebration: Los Angeles"
      url: https://latinageeks.com/event/2026-latinageeks-day-celebration-los-angeles/?event_date=2026-07-10
      city: Pomona
    - date: 2026-12-16
      title: "Money Moves 2027: Own Your Worth, Build Your Wealth"
      url: https://latinageeks.com/event/money-moves-2027-financial-empowerment/?event_date=2026-12-16
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Los Angeles Latina women tech founders search (chapter page in results); Money Moves 2027: Own Your Worth, Build Your Wealth, Wed 16 Dec 2026, 12–1pm, online, and Plant Your Intentions: Succulents & Cafecito Workshop, Sat 9 Jan 2027, 9:30am–12pm (chapter page) (found 2026-12-16; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://latinageeks.com/chapters/los-angeles/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://latinageeks.com/chapters/los-angeles/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://latinageeks.com/event/2026-latinageeks-day-celebration-los-angeles/?event_date=2026-07-10
    kind: official-site
    accessed: 2026-12-27
    supports: [events_12m]
    verified_by: assistant
  - url: https://latinageeks.com/about-us/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://latinageeks.com/chapters/los-angeles/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://latinageeks.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://latinageeks.com/event/women-in-tech-festival-juntas-we-rise/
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
join_url: https://latinageeks.com/member/
contact_url: https://latinageeks.com/contact-us/
---

# #LatinaGeeks — Los Angeles Chapter

## The spill

Filed from `registry/candidates.md` (US (Los Angeles), found 2026-12-16) during the December 2026 candidate clean-up.

V (official [chapter page](https://latinageeks.com/chapters/los-angeles/) and [member page](https://latinageeks.com/member/), opened 2026-12-16 morning): "our Los Angeles Chapter is dedicated to helping Latinas build future-proof tech skills and strengthen their career and entrepreneurial journeys. Our volunteer team creates welcoming learning spaces"; past events include the 2026 #LatinaGeeks Day Celebration: Los Angeles (Fri 10 Jul 2026) and a Scale Your Small Business with AI Workshop (Sat 28 Feb 2026). The organization is "a 501(c)(3) nonprofit organization", "Since August 2012". Membership benefits listed: newsletters, advance access to events, job listings, discounts and free tickets to partner events, networking, career mentor sessions, members-only online events. Same organization as the Silicon Valley chapter listed 2026-12-11; the site also lists a San Diego chapter. U: membership cost (not stated), volunteer status of the chapter.

Additional notes from backfill:
- January 2027 events are outside the events window.
- Career stages (2026-12-29): #LatinaGeeks — Los Angeles Chapter says "networking events for Latina tech professionals and business owners." (`founder`). Source: https://latinageeks.com/about-us/

Logo on file: `registry/logos/latinageeks-los-angeles-chapter.png`.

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

- From first-touch notes (unverified): membership cost (not stated), volunteer status of the chapter.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-CA]`. Previous value: `[US]` (filed 2026-12-31).
- **Audience focus:** now `[latin-identified]`. Previous value: unset.

---
id: com-0253
type: community
name: "WEST (Women in the Enterprise of Science and Technology)"
url: https://www.westorg.org/
org_type: registered-charity
regions: [US-MA]
cities: ["Cambridge and Boston"]
reach: local
format: hybrid
cost_model: unverified
sectors: [tech, stem]
focus_areas: [tech-leadership, science-research]
socials:
  - https://www.linkedin.com/groups/2689034/
  - https://www.twitter.com/WESTorg
event_platforms:
  - platform: own-site
    url: https://www.westorg.org/upcoming-events
  - platform: own-site
    url: https://www.westorg.org/past-events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.westorg.org/
    note: "Confirmed on official page (https://www.westorg.org/) on 2026-12-31."
  - type: peer-circles
    claim: "Peer circles or roundtables described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.westorg.org/
    note: "Confirmed on official page (https://www.westorg.org/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.westorg.org/
    note: "Confirmed on official page (https://www.westorg.org/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.westorg.org/
    note: "Confirmed on official page (https://www.westorg.org/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Boston women in tech events search (a Boston startup-events calendar in search named WEST and an event at LabCentral on 20 Jan 2027); \"When Yes Isn't Leadership: The Challenge of Saying No\", Wed 20 Jan 2027, 6–8pm ET, Lab Central, Cambridge (upcoming events page, opened) (found 2026-12-19; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.westorg.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.westorg.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.westorg.org/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.westorg.org/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.westorg.org/upcoming-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.westorg.org/past-events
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
join_url: https://www.westorg.org/membership
contact_url: https://www.westorg.org/contact
newsletter_url: http://info.westorg.org/newsletter-request?hs_preview=HaVwMFbh-4463998145%20
---

# WEST (Women in the Enterprise of Science and Technology)

## The spill

Filed from `registry/candidates.md` (US (Cambridge and Boston, Massachusetts), found 2026-12-19) during the December 2026 candidate clean-up.

V (official [homepage](https://www.westorg.org/), [upcoming events](https://www.westorg.org/upcoming-events) and [membership](https://www.westorg.org/membership) pages, opened 2026-12-19 morning): "WEST empowers women and allies in STEM at every stage and discipline through mentoring, professional development, and relationship-building, in person and online"; "For the last 25 years, we have built a vibrant community of women and allies"; "over 40 annual events, attracting 3,500 participants". A 501(c)(3) nonprofit. Programs named in the menu: Mentoring Program, Executive Peer Circles, Event Scholarships. Membership for one year from sign-up, not auto-renewed: Individual $50 (Student/Postdoc/In Transition), $125 Professional, $250 Supporter, $500 Friend of WEST. The 20 Jan 2027 workshop costs $15 for members, $30 for non-members. Another workshop, "Beyond the Status Update", is listed for Feb 9, but the page gives its date as "February 9, 2026". U: the Feb 9 year, next dated events after January. Borderline: open to allies as well as women in STEM.

Additional notes from backfill:
- Page claims "over 40 annual events, attracting 3,500 participants" (community's own claim); no dated events or prices shown.

Logo on file: `registry/logos/west-women-in-the-enterprise-of-science-and-technology.png`.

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

- From first-touch notes (unverified): Mentoring Program, Executive Peer Circles, Event Scholarships.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-MA]`. Previous value: `[US]` (filed 2026-12-31).

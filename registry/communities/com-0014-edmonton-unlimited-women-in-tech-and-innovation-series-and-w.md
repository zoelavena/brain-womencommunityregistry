---
id: com-0014
type: community
name: "Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential"
url: https://edmontonunlimited.com/programs/wired-for-potential/
regions: [CA-AB]
cities: [Edmonton]
reach: local
format: in-person
cost_model: free
career_stages: [senior, founder]
top_career_stage: senior
sectors: [tech]
focus_areas: [tech-entrepreneurship]
access:
  join_route: application
  selective: selective
  capacity: 14
  waitlist: not-stated
event_platforms:
  - platform: own-site
    url: https://edmontonunlimited.com/events/
  - platform: Meetup
    url: https://www.meetup.com/edmontonunlimited/
offers:
  - type: networking-events
    claim: "Wired for Potential"
    delivered: verified
    schedule:
      frequency: monthly
    program_structure:
      intake: "May 2026–April 2027 (in-person monthly; virtual in July or August)"
      cohort_size: 14
      pairing: application-based
      meeting_frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://edmontonunlimited.com/programs/wired-for-potential/
    note: "Confirmed on official page (https://edmontonunlimited.com/programs/wired-for-potential/) on 2026-12-31."
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-05-01
      title: "Wired for Potential 2026–2027 cohort (May 2026–April 2027)"
      url: https://edmontonunlimited.com/programs/wired-for-potential/
next_event:
  date: 2027-01-06
  url: https://edmontonunlimited.com/events/community-coffee-jan-6/
  title: "Community Coffee"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Women in Tech & Innovation Christmas Luncheon (Luma) (found 2026-12-07; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://edmontonunlimited.com/programs/wired-for-potential/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://edmontonunlimited.com/programs/wired-for-potential/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://edmontonunlimited.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://edmontonunlimited.com/programs/wired-for-potential/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://edmontonunlimited.com/programs/wired-for-potential/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://edmontonunlimited.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://edmontonunlimited.com/programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts:
  - entry_id: com-0014-coh-001
    name: "Wired for Potential"
    kind: cohort
    opens_date: 2026-03-05
    closes_date: 2026-03-25
    starts_date: 2026-05-07
    dates_note: "May 2026–April 2027"
    cycle_status: started
    source_url: https://edmontonunlimited.com/programs/wired-for-potential/
    checked_date: 2026-12-31
    basis: community_page
    listing_status: listed
    collected_by: gigi
last_verified: 2026-12-31
last_verified_by: assistant
contact_url: https://edmontonunlimited.com/contact-us/
---

# Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential

## The spill

Filed from `registry/candidates.md` (CA-AB (Edmonton), found 2026-12-07) during the December 2026 candidate clean-up.

V (official [Wired for Potential page](https://edmontonunlimited.com/programs/wired-for-potential/), the [Edmonton Unlimited homepage](https://edmontonunlimited.com/), and two Edmonton Unlimited event pages on Luma, opened 2026-12-07 night). **Events it runs:** the [Christmas Luncheon](https://luma.com/edmonton-mbuc), Thu 10 Dec 2026, 11:00 AM–1:00 PM at Edmonton Unlimited, 87 going, registration "subject to host approval" (upcoming); and [Women in Tech & Innovation, presented by Alberta Blue Cross](https://luma.com/8av8gziq), 6 Oct 2026 at the Citadel Theatre as part of Edmonton Startup Week, 169 went. The luncheon page says it will "celebrate the women who make this community what it is". **Program:** Wired for Potential is for "women tech founders and senior leaders", application-based, 10–14 participants, in-person sessions on the first Thursday of each month, May 2026–April 2027. "This program is offered at no cost." The homepage says Edmonton Unlimited's programs are offered at no cost thanks to funding. The page for the 5 March 2026 event did not load (HTTP 404), so that event is not filed. U: ticket cost of the events, whether the series has members or is just an events series, legal form. **Scope question:** the series and the program belong to a general entrepreneurship organization; is that a women's community entity?

Additional notes from backfill:
- Cohort size stated as 10–14 participants (upper bound 14 recorded); designed for "women tech founders and senior leaders" (`top_career_stage: senior`; founder is not on the ladder).
- Career stages (2026-12-29): Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential says "Wired for Potential is designed for women tech founders and senior leaders who are actively scaling ventures with validated" (`senior`, `founder`). Source: https://edmontonunlimited.com/programs/wired-for-potential/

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

- From first-touch notes (unverified): ticket cost of the events, whether the series has members or is just an events series, legal form.

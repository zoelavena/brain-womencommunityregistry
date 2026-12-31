---
id: com-0063
type: community
name: "BioHive — Women in Technology & Science (WITS)"
url: https://www.biohive.com/programs/
org_type: registered-charity
regions: [US-UT]
cities: ["South Salt Lake", "Salt Lake City"]
reach: local
format: in-person
cost_model: unverified
career_stages: [student, founder, returner]
top_career_stage: student
sectors: [tech, stem]
focus_areas: [engineering, science-research]
event_platforms:
  - platform: own-site
    url: https://www.biohive.com/events/
  - platform: "Google Calendar"
    url: https://calendar.google.com/calendar/u/0?cid=Y181NThmOWZkNDA1OWZhMzU5MjgxNjQxMTk1YmQ3MzNiZGUxNzc5YjQwNjczNzk4ZjA1ZTQ2OTdlYzdlOWRkNzBmQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20
  - platform: "Google Calendar"
    url: https://calendar.google.com/calendar/ical/c_558f9fd4059fa359281641195bd733bde1779b40673798f05e4697ec7e9dd70f%40group.calendar.google.com/public/basic.ics
  - platform: Luma
    url: https://luma.com/biohive
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: not-found
    checked: 2026-12-31
    verified_by: assistant
    note: "Not found on the official pages checked on 2026-12-31 (https://www.biohive.com/programs/, https://www.biohive.com/events/, https://luma.com/biohive)."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.biohive.com/programs/
    note: "Confirmed on official page (https://www.biohive.com/programs/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-27
  city: "South Salt Lake"
  url: https://luma.com/biohive-puov
  title: "Founder Fellowship"
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Utah women in life sciences search; BioHive's Women in Tech & Science: Speed Mentoring, Nelson Laboratories, Salt Lake City, with Silicon Slopes Latino and the Utah HealthTech Network (Luma, opened; past, date not shown) (found 2026-12-18; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.biohive.com/programs/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.biohive.com/programs/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.biohive.com/events/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/biohive
    kind: event-listing
    accessed: 2026-12-27
    supports: [next_event]
    verified_by: assistant
  - url: https://www.biohive.com/about-utah-life-sciences/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages, top_career_stage]
    verified_by: assistant
  - url: https://www.biohive.com/programs/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.biohive.com/programs/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.biohive.com/events/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/biohive
    kind: event-listing
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
last_verified: 2026-12-31
last_verified_by: assistant
join_url: https://www.biohive.com/programs/
newsletter_url: https://www.biohive.com/newsletter-sign-up/
---

# BioHive — Women in Technology & Science (WITS)

## The spill

Filed from `registry/candidates.md` (US (Salt Lake City, Utah), found 2026-12-18) during the December 2026 candidate clean-up.

V (official [Our Communities page](https://www.biohive.com/programs/), opened 2026-12-18 morning): "The BioHive Women in Technology and Science chapter strives to promote and support the participation, retention, and advancement of women in science, technology, engineering, and mathematics fields in Utah." BioHive is "a 501(c)(3) non profit, public-private partnership" for Utah's life science and healthcare innovation (Luma event pages). The Luma page for [STEM By Step: Your Mentorship Journey](https://luma.com/w9x474ec) (opened): "WITS events are open to anyone and everyone who wants to support women in life science STEM", Wed 9/10 (year not shown), Blackrock Neurotech, Research Park, SLC. U: cost, join path, dated 2026 events. Borderline: a women's community inside a larger nonprofit (same open question as programs inside a larger organization), and life sciences.

Additional notes from backfill:
- Programs page does not name Women in Technology & Science (WITS) in the extracted text. Newsletter is bi-weekly. No prices or dated WITS events shown.
- Career stages (2026-12-29): BioHive — Women in Technology & Science (WITS) says "we bring together brilliant minds, startups, students" (`student`). Source: https://www.biohive.com/about-utah-life-sciences/
- Career stages (2026-12-29): BioHive — Women in Technology & Science (WITS) says "empower Utah’s life sciences and healthcare entrepreneurs" (`founder`). Source: https://www.biohive.com/programs/
- Career stages (2026-12-29): BioHive — Women in Technology & Science (WITS) says "prepare and create resources and opportunities for returners" (`returner`). Source: https://www.biohive.com/programs/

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

- From first-touch notes (unverified): cost, join path, dated 2026 events.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Regions:** now `[US-UT]`. Previous value: `[US]` (filed 2026-12-31).

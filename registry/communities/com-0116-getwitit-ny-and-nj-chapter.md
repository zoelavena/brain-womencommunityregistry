---
id: com-0116
type: community
name: "getWITit (NY & NJ chapter)"
url: https://getwitit.org/
org_type: chapter
regions: [US]
reach: local
format: in-person
cost_model: unverified
career_stages: [senior]
top_career_stage: senior
sectors: [tech]
focus_areas: [general-tech]
event_platforms:
  - platform: own-site
    url: https://getwitit.org/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: unchecked
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: unchecked
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: unchecked
  - type: scholarships
    claim: "Scholarships described on official pages"
    delivered: unchecked
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
added: 2026-12-31
found_via: event
found_via_note: "event-first: getWITit NY & NJ: Cybersecurity Panel Event, Mon 5 Oct 2026, 4–6pm EDT, PwC, 300 Madison Ave, New York (Humanitix) (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://getwitit.org/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://getwitit.org/
    kind: official-site
    accessed: 2026-12-27
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://getwitit.org/catalyst-leadership-program
    kind: official-site
    accessed: 2026-12-29
    supports: ["career_stages", "top_career_stage"]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
---

# getWITit (NY & NJ chapter)

## The spill

Filed from `registry/candidates.md` (US (New York and New Jersey chapter; national nonprofit), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [homepage](https://getwitit.org/) and the [Humanitix event page](https://events.humanitix.com/getwitit-ny-and-nj-cybersecurity-panel-event), opened 2026-12-09 afternoon): the event page's host block says "getWITit is a nonprofit organization dedicated to empowering, connecting, and advancing women in technology." The homepage says it provides "mentorship programs, networking events, and workshops" and "scholarships and financial assistance"; people can "become a member", volunteer, mentor or donate. U: membership cost, the NY & NJ chapter's own page (/programs/ returned 404), headquarters (a search summary places it in Columbus, Ohio, and says it is ten years old; not verified).

Additional notes from backfill:
- Homepage describes mentorship programs, networking events and workshops; no prices or dated events shown.
- Career stages (2026-12-29): getWITit (NY & NJ chapter) says "is designed for all people in tech who are ready to move from manager to strategic leader." (`senior`). Source: https://getwitit.org/catalyst-leadership-program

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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.
- From first-touch notes (unverified): membership cost, the NY & NJ chapter's own page (/programs/ returned 404), headquarters (a search summary places it in Columbus, Ohio, and says it is ten years old; not verified).

---
id: com-0279
type: community
name: "Women in Security and Privacy (WISP)"
url: https://www.wisporg.com/
regions: [US]
cities: ["New York City"]
reach: national
format: hybrid
cost_model: unverified
sectors: [tech]
focus_areas: [data-ai, cybersecurity]
socials:
  - https://www.linkedin.com/company/women-in-security-and-privacy/
  - https://www.facebook.com/WISPFB
  - https://www.twitter.com/wisporg
  - https://www.instagram.com/wispsfbayarea
event_platforms:
  - platform: own-site
    url: https://www.wisporg.com/upcoming-events
  - platform: Luma
    url: https://luma.com/user/usr-KFPxn02L9vuFBVP
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wisporg.com/
    note: "Confirmed on official page (https://www.wisporg.com/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wisporg.com/
    note: "Confirmed on official page (https://www.wisporg.com/) on 2026-12-31."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.wisporg.com/
    note: "Confirmed on official page (https://www.wisporg.com/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: women-in-cybersecurity New York search; WISP's events page lists the Financial Services AI Security Forum (partner), Wed 9 Dec 2026, New York Hilton Midtown (found 2026-12-09; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.wisporg.com/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.wisporg.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://luma.com/3svbqv18
    kind: event-listing
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.wisporg.com/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.wisporg.com/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.wisporg.com/upcoming-events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://luma.com/user/usr-KFPxn02L9vuFBVP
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
contact_url: https://www.wisporg.com/contact-us
newsletter_url: https://www.wisporg.com/newsletter-subscribe
---

# Women in Security and Privacy (WISP)

## The spill

Filed from `registry/candidates.md` (US (national; New York City events), found 2026-12-09) during the December 2026 candidate clean-up.

V (official [homepage](https://www.wisporg.com/) and [upcoming events](https://www.wisporg.com/upcoming-events), opened 2026-12-09 afternoon): "advancing women and underrepresented communities to lead the future of security and privacy." Offers mentorship programs, local events, networking, online and in-person events, podcasts and hands-on workshops. "There are no membership fees to join WISP. All are welcome to join." Events on 9 Dec 2026: partner of the Financial Services AI Security Forum in New York (WISP code gives a $195 rate; practitioners only, 21+), Secure Connections virtual holiday networking (4–5:30pm PT, Zoom), and a member social at Holey Moley Golf Club hosted by Katten. Homepage shows "50,000+" without a label. U: headquarters, legal form, chapter list. | **Shortlisted primary (Zoe, 2026-12-10):** networks open to everyone that centre women count. See [[decisions]].

Additional notes from backfill:
- Homepage describes mentorship, events and workshops; no prices, access terms or dated events shown.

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

- From first-touch notes (unverified): headquarters, legal form, chapter list.

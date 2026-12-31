---
id: com-0016
type: community
name: "Southern Alberta Women in Business (SAWIB)"
url: https://www.sawib.ca/
regions: [CA-AB]
cities: [Lethbridge]
reach: local
format: in-person
cost_model: membership
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/lethwib
  - https://www.instagram.com/sawib.ca
event_platforms:
  - platform: own-site
    url: https://www.sawib.ca/events
offers:
  - type: mentorship
    claim: "Mentorship described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.sawib.ca/
    note: "Confirmed on official page (https://www.sawib.ca/) on 2026-12-31."
  - type: workshops
    claim: "Workshops, webinars or speaker sessions described on official pages"
    delivered: partial
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.sawib.ca/
    note: "Mentioned briefly on https://www.sawib.ca/ on 2026-12-31, without full program details or schedule."
  - type: networking-events
    claim: "Networking events or meetups described on official pages"
    delivered: verified
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.sawib.ca/
    note: "Confirmed on official page (https://www.sawib.ca/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: October Mix & Mingle and 2nd Annual Winter Ball (SAWIB event pages) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.sawib.ca/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.sawib.ca/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.sawib.ca/contact
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.sawib.ca/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.sawib.ca/events
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.sawib.ca/join-sawib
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
price: 250
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.sawib.ca/): \"Annual Membership - 2027 Regular Price $250.00\" (currency not explicitly labeled on page)."
join_url: https://www.sawib.ca/join-sawib
contact_url: https://www.sawib.ca/contact
---

# Southern Alberta Women in Business (SAWIB)

## The spill

Filed from `registry/candidates.md` (CA-AB (Lethbridge), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.sawib.ca/), [join](https://www.sawib.ca/join-sawib), [October Mix & Mingle](https://www.sawib.ca/events-1/october-mix-mingle) and [Winter Ball](https://www.sawib.ca/events-1/2nd-annual-winter-ball), opened 2026-12-08 morning): "an organization created to provide education, mentorship and connection for ALL women across southern Alberta, regardless of the stage of business or industry they're in." Lists fun connection-filled events, educational seminars, mentorship and networking. The join page calls it "a supportive community of local business leaders" and offers an "Annual Membership - 2027"; no price is shown on the pages opened. **Events:** October Mix & Mingle, Thu 15 Oct 2026, 5:30–7:30 PM at The Loft on 5th, Lethbridge (tickets not on sale). 2nd Annual Winter Ball, Thu 19 Nov 2026, 6:00–10:00 PM at Sandman Signature Lethbridge Lodge; non-member ticket $50.00, 2026 SAWIB member $0.00; registration closed. Not tech-specific. **Scope question:** a women's business community outside tech. Same kind of question as AspiHer and Megaphone Project in the evening run. **Shortlisted primary (Zoe, 2026-12-08):** women's business communities outside tech count as in scope. The scope question above is settled. See [[decisions]].

Additional notes from backfill:
- Homepage states "ALL women across southern Alberta, regardless of the stage of business or industry" and lists events and mentorship; no prices or dated events shown on the homepage.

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

- None as of 2026-12-31.

## Vocabulary backfill (2026-12-31)

Applied from Zoe's decisions of 2026-12-31. See [[decisions]].

- **Focus areas:** now `[general-tech]`, the default Zoe chose for groups with no stated focus area. Previous value: unset.

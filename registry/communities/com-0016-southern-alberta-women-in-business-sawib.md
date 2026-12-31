---
id: com-0016
type: community
name: "Southern Alberta Women in Business (SAWIB)"
url: https://www.sawib.ca/
regions: [CA-AB]
cities: ["Lethbridge"]
reach: local
format: in-person
cost_model: unverified
sectors: [cross-industry]
socials:
  - https://www.facebook.com/lethwib
  - https://www.instagram.com/sawib.ca
event_platforms:
  - platform: own-site
    url: https://www.sawib.ca/events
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
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: unverified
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
    supports: ["event_platforms"]
    verified_by: assistant
  - url: https://www.sawib.ca/contact
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
past_speakers: []
coaches_mentors: []
city_ambassadors: []
cohorts: []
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

- Filed with `status: unverified` during the December 2026 candidate clean-up (Zoe's decision, 2026-12-31). Needs a `/verify` pass to confirm any unset vocabulary fields and check delivered offers.

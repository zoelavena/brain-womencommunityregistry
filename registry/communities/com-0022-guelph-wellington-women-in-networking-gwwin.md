---
id: com-0022
type: community
name: "Guelph-Wellington Women in Networking (GWWIN)"
url: https://www.gwwin.ca/
regions: [CA-ON]
reach: provincial-state
format: in-person
cost_model: membership
career_stages: [founder]
sectors: [cross-industry]
focus_areas: [general-tech]
socials:
  - https://www.facebook.com/GWINetworking
  - https://www.instagram.com/gwinetworking
  - https://www.linkedin.com/company/gwinetworking/
event_platforms:
  - platform: own-site
    url: https://www.gwwin.ca/event-list
offers:
  - type: networking-events
    claim: "In-person networking events"
    delivered: verified
    schedule:
      frequency: monthly
    checked: 2026-12-31
    verified_by: assistant
    evidence: https://www.gwwin.ca/
    note: "Confirmed on official page (https://www.gwwin.ca/) on 2026-12-31."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
status: active
added: 2026-12-31
found_via: event
found_via_note: "event-first: Celebrating 45 Years of Women, Connections & Community (GWWIN event page) (found 2026-12-08; filed from candidates.md during December 2026 clean-up)"
sources:
  - url: https://www.gwwin.ca/
    kind: official-site
    accessed: 2026-12-25
    supports: [offers]
    verified_by: assistant
  - url: https://www.gwwin.ca/
    kind: official-site
    accessed: 2026-12-27
    supports: [event_platforms]
    verified_by: assistant
  - url: https://www.gwwin.ca/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
  - url: https://www.gwwin.ca/
    kind: official-site
    accessed: 2026-12-29
    supports: [career_stages]
    verified_by: assistant
  - url: https://www.gwwin.ca/
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.gwwin.ca/event-list
    kind: official-site
    accessed: 2026-12-31
    supports: [status, offers]
    verified_by: assistant
  - url: https://www.gwwin.ca/event-details/jessica-dailley-financial-advisor-with-edward-jones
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
org_type: nonprofit
price: 50
price_period: year
price_notes: "Observed on 2026-12-31 (https://www.gwwin.ca/): \"$50 per year\" (currency not explicitly labeled on page)."
---

# Guelph-Wellington Women in Networking (GWWIN)

## The spill

Filed from `registry/candidates.md` (CA-ON (Guelph and Wellington County), found 2026-12-08) during the December 2026 candidate clean-up.

V (official [homepage](https://www.gwwin.ca/), opened 2026-12-08 afternoon): "a local community of women building meaningful professional connections across Guelph and Wellington County." Offers monthly in-person networking events, guest speakers, a member directory and social media visibility, and community initiatives. "Membership is $50 per year." Accepts all members over 18. The homepage says it "is run entirely by volunteers." **Events:** Celebrating 45 Years of Women, Connections & Community, Wed 9 Dec 2026, 5:30–8:30 p.m., Bar Mason, Guelph, general admission $42.00 (search result showed the event page; the homepage, opened, lists the event on Dec 09); next listed: Tue 5 Jan and Tue 2 Feb at Bar Mason at Delta Hotel. Not tech-specific: a women's business and professional network (in scope as primary, Zoe 2026-12-08). Question for Zoe: volunteer-run, so primary or tertiary? **Tertiary: volunteer-run (Zoe, 2026-12-09):** any volunteer-run group is tertiary, even a women's business community. The question above is settled. See [[decisions]].

Additional notes from backfill:
- Career stages (2026-12-29): Guelph-Wellington Women in Networking (GWWIN) says "is a community of women entrepreneurs" (`founder`). Source: https://www.gwwin.ca/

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

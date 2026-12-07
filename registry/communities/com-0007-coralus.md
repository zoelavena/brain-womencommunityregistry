---
id: com-0007
type: community
name: Coralus
aliases: [SheEO]
url: https://coralus.world/
org_type: social-enterprise
founded: 2015
regions: [CA, US]
reach: international
format: hybrid
cost_model: membership
price: 92
currency: CAD
price_period: month
price_notes: "Official about, join and activate pages, opened on 2026-12-06: $92/month or $1,100/year. The join page says payment is charged in Canadian dollars (CAD). The annual window to join was listed as OPEN, closing December 15 (the page did not state the year). The activate page also lists UK, New Zealand and Australia prices, which are not filed here."
who_can_join: women-and-gender-diverse
career_stages: [founder]
sectors: [tech]
focus_areas: [tech-entrepreneurship]
join_url: https://plus.coralus.world/activate
offers:
  - type: grants-funding
    claim: Members (Activators) take part in venture selection, and the community makes zero-interest loans to women and non-binary-led ventures
    claimed_at: https://plus.coralus.world/activate
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "The activate page says a contribution funds women and non-binary entrepreneurs and that members participate in venture selection. The about page claims more than $21 million CAD in zero-interest loans, no collateral, no ownership diluted, and a 90% repayment rate, and that 45% of founders funded have historically been excluded from traditional systems of capital. The homepage claims 260+ ventures, 45% founders from excluded groups, and $21M+ in non-extractive funding. These are the community's own claims; the loan program itself was not checked from outside."
  - type: peer-circles
    claim: Learning Circles
    claimed_at: https://plus.coralus.world/activate
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Listed on the official activate page. Not checkable from outside."
  - type: networking-events
    claim: Community Calls
    claimed_at: https://plus.coralus.world/activate
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Listed on the official activate page. Not checkable from outside."
  - type: online-community
    claim: A global community of Activators and ventures
    claimed_at: https://plus.coralus.world/activate
    delivered: members-only
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed on the official activate page. Not checkable from outside."
status: unverified
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Found during the 2026-12-06 three-province sweep; filed after Zoe's community-identity decision the same day
sources:
  - url: https://coralus.world/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, url, reach, offers]
    verified_by: assistant
  - url: https://coralus.world/about
    kind: official-site
    accessed: 2026-12-06
    supports: [name, aliases, founded, reach, cost_model, price, currency, price_period, price_notes, status, offers]
    verified_by: assistant
  - url: https://coralus.world/join
    kind: official-site
    accessed: 2026-12-06
    supports: [cost_model, price, currency, price_period, price_notes]
    verified_by: assistant
  - url: https://plus.coralus.world/activate
    kind: official-site
    accessed: 2026-12-06
    supports: [who_can_join, regions, reach, cost_model, price, currency, price_period, price_notes, join_url, offers]
    verified_by: assistant
---

# Coralus

Not tech-specific; in scope under the community-identity rule (Zoe, 2026-12-06). See [[decisions]].

## The spill

Okay, Coralus is a global community that funds and backs ventures, not a tech-only room. They say they started in 2015 as SheEO, and their own history timeline marks 2020–2022 as "Reckoning & Renaming," when "Our gendered name gave way to Coralus." I didn't find a more exact public announcement date on the pages I opened, so I'm not filing one.

They call members Activators. On 2026-12-06 the official about and join pages said the annual window to join the community was open, closing December 15 (no year on the page). The price listed was $92 a month or $1,100 a year, charged in Canadian dollars. The activate page also lets you pick a region: Canada, the US, the UK, New Zealand or Australia.

What they say you get: a vote in venture selection, Community Calls, Learning Circles, and a community of Activators and ventures. The loans are described as zero-interest, to women and non-binary-led ventures. Their own impact numbers, from the homepage and about page: 260+ ventures, $21 million CAD or $21M+ in non-extractive funding, a 90% repayment rate, and 45% of founders funded from historically excluded groups. Those are claims. I couldn't check the loans or the member spaces from the outside.

I filed the status as unverified because no dated event from the last six months was logged. The open join window is activity, but it isn't an event record.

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
- Not tech-specific. `sectors: [tech]` and `focus_areas: [tech-entrepreneurship]` are the closest existing vocabulary values, not a true fit. Coralus backs ventures across sectors.
- `org_type` is `social-enterprise` as the closest value. The pages opened call it a "self-organizing global community" and do not state a legal form.
- `who_can_join` is `women-and-gender-diverse` because the activate page talks about funding women and non-binary entrepreneurs and a community of Activators and ventures. The activate title also says "radically generous women." The membership rule itself is not spelled out.
- `regions` are `[CA, US]`, which are in the vocabulary. The activate page also lists the UK, New Zealand and Australia; those have no vocabulary values yet, so they are not filed. `format: hybrid` is a holding value: digital Community Calls and Learning Circles are listed, but in-person gatherings were not checked on these pages.
- An exact rename date of 25 July 2022 was not on the official pages opened; only the 2020–2022 timeline entry was.
- Status is `unverified` because no dated event was logged. The join window was open on 2026-12-06.

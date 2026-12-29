---
id: com-0001
type: community
name: Chic Geek
aliases: [Chic Geek Society]
url: https://thechicgeek.ca/
org_type: nonprofit
founded: 2013
regions: [CA-AB]
cities: [Calgary]
reach: local
format: hybrid
cost_model: unverified
price_notes: "No membership or program fee was stated on the official pages opened on 2026-12-06. Cost model is unverified."
who_can_join: women-only
career_stages: [mid-career]
top_career_stage: mid-career
sectors: [tech]
focus_areas: [general-tech]
contact_url: https://thechicgeek.ca/contact
socials:
  - https://www.linkedin.com/company/chic-geek/
  - https://www.instagram.com/chicgeek_io
  - https://www.facebook.com/chicgeekyyc
  - https://www.twitter.com/ChicGeekYYC
  - https://www.youtube.com/channel/UCLAl3Atc-gE5H2dxicinNaw
offers:
  - type: mentorship
    claim: Career Pathing, a virtual mentorship and strategic networking service for intermediate women in technology
    claimed_at: https://thechicgeek.ca/career-pathing
    delivered: partial
    checked: 2026-12-06
    verified_by: assistant
    evidence: https://thechicgeek.ca/career-pathing
    note: "The program page was still up on 2026-12-06, but the official sunset letter says operations have been discontinued, so the program is not running. The letter claims 59% of mentees advanced their careers during 12 months of participation, 255 mentors, and 1,435 connections for 250 mentees."
  - type: conference
    claim: Geeky Summit, hosted in 2016, 2017 and 2018, described as the pioneering conference for women in technology in Canada
    claimed_at: https://thechicgeek.ca/
    delivered: partial
    checked: 2026-12-06
    verified_by: assistant
    note: "Dates and the 'pioneering conference' wording come from the official sunset letter. No separate recap URLs were opened for those years. The organization has since discontinued operations."
  - type: networking-events
    claim: Over 160 events hosted since 2013, with 17 events hosted post-pandemic reaching 1,303 individuals
    claimed_at: https://thechicgeek.ca/
    delivered: partial
    checked: 2026-12-06
    verified_by: assistant
    note: "These are the community's own claims in the sunset letter. The organization has discontinued operations, so there are no upcoming events to check."
  - type: job-board
    claim: Featured 391 jobs that were viewed by 3,456 individuals
    claimed_at: https://thechicgeek.ca/
    delivered: not-found
    checked: 2026-12-06
    verified_by: assistant
    note: "Claimed in the sunset letter. No live job board was found on the official pages opened on 2026-12-06."
  - type: newsletter
    claim: Monthly newsletters
    claimed_at: https://thechicgeek.ca/our-why
    delivered: unchecked
    note: "Our Why mentions subscribing to monthly newsletters. No newsletter sign-up URL was verified, and operations have been discontinued."
    schedule:
      frequency: monthly
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: complete
outcomes_claimed:
  - claim: "59% of Career Pathing mentees advanced their careers during 12 months of participation (255 mentors, 1,435 connections for 250 mentees)"
    kind: promotions
    as_of: 2026-12-06
    claimed_at: https://thechicgeek.ca/sunset-announcement
status: dead
last_verified: 2026-12-06
last_verified_by: assistant
added: 2026-12-06
found_via: web-search
found_via_note: Official site found while scouting Alberta women-in-tech communities
sources:
  - url: https://thechicgeek.ca/
    kind: official-site
    accessed: 2026-12-06
    supports: [name, aliases, org_type, founded, regions, cities, reach, format, who_can_join, career_stages, status, offers]
    verified_by: assistant
  - url: https://thechicgeek.ca/sunset-announcement
    kind: official-site
    accessed: 2026-12-06
    supports: [org_type, founded, status, offers]
    verified_by: assistant
  - url: https://thechicgeek.ca/career-pathing
    kind: official-site
    accessed: 2026-12-06
    supports: [who_can_join, career_stages, format, offers]
    verified_by: assistant
  - url: https://thechicgeek.ca/our-why
    kind: official-site
    accessed: 2026-12-06
    supports: [who_can_join, offers]
    verified_by: assistant
  - url: https://thechicgeek.ca/contact
    kind: official-site
    accessed: 2026-12-06
    supports: [contact_url]
    verified_by: assistant
  - url: https://thechicgeek.ca/
    kind: official-site
    accessed: 2026-12-27
    supports: [socials]
    verified_by: assistant
---

# Chic Geek

Closed. Story of what happened: [[chic-geek]].

## The spill

Girl, this one is a goodbye. Chic Geek was a Calgary nonprofit for intermediate women in tech, and its official site still carries the announcement: they decided to discontinue operations. They say reliance on annual funding cycles, and the constant fundraising that came with that, got in the way of serving the community.

I can't tell you the year they closed. The sendoff is dated Monday, June 19th, with no year, so that stays unverified.

What they built is on the record, in their words. They say the work began in 2013, that they connected over 14,000 women in technology and allies, ran Career Pathing (a virtual mentorship and strategic networking service), hosted Geeky Summit in 2016, 2017 and 2018, and held over 160 events since 2013, including 17 after the pandemic that reached 1,303 people. They also say they featured 391 jobs. I couldn't find a live job board on the pages I opened.

The Career Pathing page is still up, and it still reads like a program you could join. The sunset letter says operations have stopped, so I wouldn't count on that. As a legacy, they said they were gifting 200 memberships to Toast. Their letter also points to Women in Tech World, Women in Communication Technology, and She Geeks Out as organizations still doing this work.

Membership or program fees were not stated on the official pages I opened, so the cost is filed as unverified, not as free.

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
- Closure year: the official sendoff is "Monday, June 19th" with no year.
- Cost model: no membership or program fee was stated on the official pages opened on 2026-12-06. Filed as `cost_model: unverified` (a 6 Dec 2026 proposal on the still-proposed vocabulary, so a fee was not invented). Zoe should confirm or revert that value.
- Calgary and Alberta come from legal text on the official site ("The Website is controlled by Chic Geek from Calgary, Alberta," plus a Calgary mailing address in the site's shipping text). A standalone terms URL was not found (common /terms and /privacy paths 404'd; the homepage footer still says "Privacy Policy (Coming Soon)").
- Whether allies could join as members, or only appear as mentors and in the "14,000 women in technology and allies" claim, is unverified. This record uses `who_can_join: women-only` from the "intermediate-level women in tech" and "for women in tech" wording, and flags the allies language here.
- `curator_relationship` is unset. Zoe should fill it in if she has a tie to Chic Geek.

## Career stages backfill (2026-12-29)

- **Career stages backfill (2026-12-29):** Checked 2 official public pages; existing career_stages kept unchanged.
- **Note:** Career stages (2026-12-29): Chic Geek says "encourage and support intermediate-level women in tech" (`mid-career`). Source: https://thechicgeek.ca/

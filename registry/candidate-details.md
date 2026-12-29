---
type: doc
---

# Candidate details (one-time backfill)

Companion to [[candidates]]. Holds the newly approved schema fields (`price_tiers`, `cost_terms`, `top_career_stage`, `access`, `events_12m`, `outcomes_claimed`, offer `schedule`, offer `program_structure`) for candidate rows, without changing the table columns in `registry/candidates.md`.

A second one-time backfill on 2026-12-27 added event_platforms, next_event, city on dated events in events_12m, and published cancellation details in cost_terms. Each entry records that pass in its Event backfill (2026-12-27) line.

A third one-time backfill on 2026-12-27 added socials, the official public social accounts of each community. Each entry records that pass in its Socials backfill (2026-12-27) line, except entries left untouched because of existing invalid YAML.

A fourth one-time backfill on 2026-12-29 recorded career stages that communities explicitly state on their own pages. Each entry records that pass in its Career stages backfill (2026-12-29) line, except entries left untouched because of existing invalid YAML.

Each section is keyed by the exact candidate name and section from `registry/candidates.md`. Only facts seen on the community's own public pages are recorded; unknown fields are omitted. Sites whose terms or bot challenges block automated access are skipped.

---

## Alberta (CA-AB)

### Alberta Women's Science Network (AWSN)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.awsn.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-11
      title: "WinSTEM Week 2026 (Oct 11–17, 2026)"
      url: https://www.awsn.org/
    - date: 2026-10-17
      title: "WinSTEM Week Expo 2026 (ticket by donation)"
      url: https://www.awsn.org/
      city: "Calgary"
offer_schedules:
  - offer: "WinSTEM Week"
    schedule: {frequency: annual}
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.ca/e/1988710931932
socials:
  - https://www.facebook.com/AWSN.social
  - https://www.instagram.com/awsnsocial
  - https://www.twitter.com/AWSNSocial
  - https://www.linkedin.com/company/alberta-women's-science-network/
career_stages:
  - student
top_career_stage: student
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.awsn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.awsn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): Alberta Women's Science Network (AWSN) says "Whether you are a young aspiring scientist, a student exploring future career paths" (`student`). Source: https://www.awsn.org/
- **Source:** https://www.awsn.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### IEEE Southern Alberta Section — Women in Engineering
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 403 on https://southern-alberta.ieeecanada.org/about/affinity-groups/; no fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Official site could not be used (ReadTimeout). Other attempts: https://www.southern-alberta.ieeecanada.org/about/affinity-groups/ (unreachable: SSLError); http://southern-alberta.ieeecanada.org/about/affinity-groups/ (ReadTimeout); http://www.southern-alberta.ieeecanada.org/about/affinity-groups/ (unreachable: ConnectionError). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### YYC Women Techmakers
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://www.womentechmakerscalgary.com/; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.womentechmakerscalgary.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://womentechmakerscalgary.com/ (unreachable: SSLError); http://www.womentechmakerscalgary.com/ (HTTP 404); http://womentechmakerscalgary.com/ (HTTP 404). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 404). No career stages added.

### YEGWIT
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://yegwit.com/; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://yegwit.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.yegwit.com/ (unreachable: SSLError); http://yegwit.com/ (unreachable: ConnectionError); http://www.yegwit.com/ (unreachable: ConnectionError). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt ConnectionError). No career stages added.

### SWE Calgary Affiliate Chapter
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on calgary.swe.org).
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (swe.org). No career stages added.

### Women in Tech World (WiTWorld)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://womenintechworld.com/; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://womenintechworld.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.womenintechworld.com/ (unreachable: SSLError); http://womenintechworld.com/ (unreachable: ConnectionError); http://www.womenintechworld.com/ (unreachable: ConnectionError). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt ConnectionError). No career stages added.

### PayTech Women — Calgary, AB, Canada Chapter
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare 403 on paytechwomen.org).
- **Event backfill (2026-12-27):** terms-skip (paytechwomen.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (paytechwomen.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (paytechwomen.org). No career stages added.

### WCE Calgary (Women in Consulting Engineering)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/18821494620
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/54689655423
socials:
  - https://www.instagram.com/wcecalgary
  - https://www.linkedin.com/company/wce-calgary/
```
- **Note:** Homepage gives only mission statement and core values; no pricing, access terms, or dated events shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://edmontonunlimited.com/programs/wired-for-potential/ (official-site, verified_by: assistant)
```yaml
top_career_stage: senior
access:
  join_route: application
  selective: selective
  capacity: 14
  waitlist: not-stated
offer_schedules:
  - offer: "Wired for Potential"
    schedule: {frequency: monthly}
    program_structure:
      intake: "May 2026–April 2027 (in-person monthly; virtual in July or August)"
      cohort_size: 14
      pairing: application-based
      meeting_frequency: monthly
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-05-01
      title: "Wired for Potential 2026–2027 cohort (May 2026–April 2027)"
      url: https://edmontonunlimited.com/programs/wired-for-potential/
event_platforms:
  - platform: own-site
    url: https://edmontonunlimited.com/events/
  - platform: Meetup
    url: https://www.meetup.com/edmontonunlimited/
next_event:
  date: 2027-01-06
  url: https://edmontonunlimited.com/events/community-coffee-jan-6/
  title: "Community Coffee"
career_stages:
  - senior
  - founder
```
- **Note:** Cohort size stated as 10–14 participants (upper bound 14 recorded); designed for "women tech founders and senior leaders" (`top_career_stage: senior`; founder is not on the ladder).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://edmontonunlimited.com/programs/wired-for-potential/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://edmontonunlimited.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: senior, founder.
- **Note:** Career stages (2026-12-29): Edmonton Unlimited — Women in Tech & Innovation series and Wired for Potential says "Wired for Potential is designed for women tech founders and senior leaders who are actively scaling ventures with validated" (`senior`, `founder`). Source: https://edmontonunlimited.com/programs/wired-for-potential/
- **Source:** https://edmontonunlimited.com/programs/wired-for-potential/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Lean In Calgary (Lean In Canada city network)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag: Lean In / leanincanada.com bans automated access / bot challenge).
- **Event backfill (2026-12-27):** terms-skip (leanincanada.com). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (leanincanada.com). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (leanincanada.com). No career stages added.

### SheLeadsTech Calgary (ISACA Calgary Chapter)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.isaca.org/membership/sheleadstech (official-site, verified_by: assistant)
```yaml
access:
  join_route: open
  selective: not-applicable
  waitlist: none
offer_schedules:
  - offer: "SheLeadsTech webinar series"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.isaca.org/training-and-events/online-training/webinars
  - platform: own-site
    url: https://engage.isaca.org/events/calendar
```
- **Note:** Page states "All are welcome. ISACA members earn 1 FREE CPE." Lists on-demand webinars available into 2027, no dated Calgary chapter events on the global page.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.isaca.org/membership/sheleadstech (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://engage.isaca.org/events/calendar (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Tech Connect Alberta
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://techconnect.amgfoundation.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes programs and mentorship under AMG Foundation (registered Alberta nonprofit); no pricing, access terms, or dated events on homepage. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### HER Tech Connect (Calgary)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Data Calgary (a YYC Data Society stream)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.yycdata.ca/services-and-programs/yyc-data-meetup (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "YYC Data Meetup (Platform Calgary)"
    schedule: {frequency: bi-monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/calgary-ai/
socials:
  - https://www.linkedin.com/company/yyc-data-community/
  - https://yycdatacommunity.slack.com/join/shared_invite/zt-9g38lqk7-No1saecPXHvpwO3fMfEgFQ
```
- **Note:** Page states "Held bi-monthly at Platform Calgary" (every two months). Schedule changed from `irregular` to `bi-monthly` on 2026-12-25 after Zoe approved the `bi-monthly` value; previously recorded as `irregular`. No pricing or dated events on this page.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.yycdata.ca/services-and-programs/yyc-data-meetup (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.yycdata.ca/services-and-programs/yyc-data-meetup (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Edmonton Women in Machine Learning & Data Science
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Southern Alberta Women in Business (SAWIB)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.sawib.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.sawib.ca/events
socials:
  - https://www.facebook.com/lethwib
  - https://www.instagram.com/sawib.ca
```
- **Note:** Homepage states "ALL women across southern Alberta, regardless of the stage of business or industry" and lists events and mentorship; no prices or dated events shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.sawib.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.sawib.ca/contact (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Alberta Women Entrepreneurs (AWE)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.awebusiness.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.awebusiness.com/events
  - platform: own-site
    url: https://www.awebusiness.com/calendar
next_event:
  date: 2027-01-06
  url: https://www.awebusiness.com/calendar
  title: "Unlocking Opportunity: How AWE Supports Alberta Women Entrepreneurs"
socials:
  - https://www.facebook.com/awebusiness
  - https://www.instagram.com/awebusiness
  - https://www.linkedin.com/company/alberta-women-entrepreneurs/
  - https://x.com/awebusiness
  - https://www.youtube.com/@AlbertaWomenEntrepreneurs
```
- **Note:** Homepage describes 30 years of operation, coaching, mentorship, financing, podcast and blog for women entrepreneurs; no prices, refund terms or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.awebusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.awebusiness.com/calendar (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.awebusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Women in Business Medicine Hat
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://wibmedicinehat.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-20
      title: "Networking lunch at Hometown Culinary Inc. (12–1 PM)"
      url: https://wibmedicinehat.com/
offer_schedules:
  - offer: "Networking lunches"
    schedule: {frequency: irregular, session_length: "1 hour"}
event_platforms:
  - platform: own-site
    url: https://wibmedicinehat.com/events
socials:
  - https://www.instagram.com/wibmedicinehat
  - https://www.facebook.com/WIBMedicineHat
  - https://www.linkedin.com/company/wibmedicinehat/
```
- **Note:** Also references a March 20 event without year stated; November 20, 2026 (12–1 PM) is explicitly dated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wibmedicinehat.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://wibmedicinehat.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### YMM STEMWomen (Fort McMurray)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### aspiHer Women's Club (AspiHer)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://aspiher.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://aspiher.ca/events/
next_event:
  date: 2027-01-10
  city: "Calgary"
  url: https://aspiher.ca/event/bend-brunch-with-yogi-joey-complimentary-member-only/
  title: "Bend & Brunch – Complimentary Member Only"
socials:
  - https://www.facebook.com/aspiHerWomensClub
  - https://www.instagram.com/aspiherwomensclub
  - https://www.linkedin.com/company/aspiher-womens-business-club/
career_stages:
  - founder
```
- **Note:** Homepage describes networking, mentorship and workshops open to women and male allies; no pricing, access terms or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://aspiher.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://aspiher.ca/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://aspiher.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): aspiHer Women's Club (AspiHer) says "We are a community of leaders, entrepreneurs" (`founder`). Source: https://aspiher.ca/
- **Note:** Career stages (2026-12-29): aspiHer Women's Club (AspiHer) also says "Our women’s business club is dedicated to supporting women leaders and entrepreneurs through networking"; this audience wording (women leaders) is recorded only as a note. Source: https://aspiher.ca/
- **Source:** https://aspiher.ca/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women in Agile and Tech Calgary
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

---
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

## Ontario (CA-ON)

### WinTECH (Women in TECH)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://womenintechcommunity.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Community membership"
    kind: dues-tier
    amount: 0
    currency: CAD
    period: year
    includes: "Free Toronto community for women in tech"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-30
      title: "The Power of Mentorship in Building a Successful Career"
      url: https://womenintechcommunity.org/
event_platforms:
  - platform: own-site
    url: https://womenintechcommunity.org/upcoming-events/
socials:
  - https://www.linkedin.com/company/wintechcommunity/
  - https://www.instagram.com/wintech_ca
  - https://www.youtube.com/@WinTECH-WomeninTECHCommunity
  - https://www.tiktok.com/@wintechcommunity
career_stages:
  - career-changer
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womenintechcommunity.org/join-us-at-our-event/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://womenintechcommunity.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: career-changer.
- **Note:** Career stages (2026-12-29): WinTECH (Women in TECH) says "Whether you're looking to transition into tech" (`career-changer`). Source: https://womenintechcommunity.org/
- **Source:** https://womenintechcommunity.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WSTEM TO (Women in STEM Toronto)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://wstemto.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "MeetUps"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wstemto.com/events
  - platform: Meetup
    url: https://www.meetup.com/WSTEM-TO/
socials:
  - https://www.linkedin.com/groups/13721584/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wstemto.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://wstemto.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.
- **Note:** Career stages (2026-12-29): WSTEM TO (Women in STEM Toronto) also says "A Toronto-based initiative aimed at creating a strong & supportive community of women leaders in STEM"; this audience wording (women leaders) is recorded only as a note. Source: https://wstemto.com/

### SWE Toronto Affiliate
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on toronto.swe.org).
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (swe.org). No career stages added.

### SWE Ottawa Affiliate
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on ottawa.swe.org).
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (swe.org). No career stages added.

### The Firehood
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://firehood.net/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage mentions 2026 launch of Prosperity Platform, networking, jobs, funding and mentors; no pricing or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Women in Product — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/toronto/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - mid-career
top_career_stage: mid-career
```
- **Note:** Chapter page invites newsletter subscription for upcoming events; no pricing or dated events on page.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/toronto/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: mid-career.
- **Note:** Career stages (2026-12-29): Women in Product — Toronto chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- **Note:** Career stages (2026-12-29): Women in Product — Toronto chapter also says "and empower a global community of women product managers who build impactful products here in Toronto"; this audience wording (product managers) is recorded only as a note. Source: https://womenpm.org/join-our-community/toronto/
- **Source:** https://womenpm.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### WCT — Greater Toronto Area, National Capital Region, Waterloo Region and London chapters
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/518228/
career_stages:
  - early-career
  - senior
  - executive
top_career_stage: executive
```
- **Note:** Homepage mentions Early Career and leadership pipeline programs across three decades; no pricing or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: early-career, senior, executive.
- **Note:** Career stages (2026-12-29): WCT — Greater Toronto Area, National Capital Region, Waterloo Region and London chapters says "development program tailored to early career women" (`early-career`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): WCT — Greater Toronto Area, National Capital Region, Waterloo Region and London chapters says "Tailored for mid-level managers" (`senior`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): WCT — Greater Toronto Area, National Capital Region, Waterloo Region and London chapters says "The Pinnacle Project is for women in Director and VP roles aspiring to move into C-Suite roles" (`executive`). Source: https://wct-fct.com/programs/
- **Source:** https://wct-fct.com/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Tech2Step Ottawa
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Woven (community for women in data and AI)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.joinwoven.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: senior
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.joinwoven.com/events
socials:
  - https://www.linkedin.com/company/joinwoven/
  - https://www.instagram.com/join.woven
career_stages:
  - founder
```
- **Note:** Homepage states "From senior practitioners to leaders building AI teams" and lists pitch competitions, awards and networking events; no pricing or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.joinwoven.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.joinwoven.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Woven (community for women in data and AI) says "For Founders" (`founder`). Source: https://www.joinwoven.com/
- **Source:** https://www.joinwoven.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women Who Network (WWN)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.womenwhonetwork.co/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenwhonetwork.co/events
socials:
  - https://www.instagram.com/womenwhonetwork.co
  - https://www.linkedin.com/company/womenwhonetwork.co/
  - https://www.tiktok.com/@womenwhonetwork
career_stages:
  - founder
```
- **Note:** Homepage shows 2027 teaser only; no pricing, access terms or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.womenwhonetwork.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.womenwhonetwork.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Women Who Network (WWN) says "Women Who Network — Toronto's Home for Ambitious Women Entrepreneurs" (`founder`). Source: https://www.womenwhonetwork.co/
- **Source:** https://www.womenwhonetwork.co/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WoSEC Ottawa (Women of Security)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.womenofsecurity.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/WIST-Ottawa/
socials:
  - https://www.linkedin.com/groups/12560315/
  - https://www.twitter.com/wosectweets
career_stages:
  - student
top_career_stage: student
```
- **Note:** No pricing, access terms or dated events shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.womenofsecurity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.womenofsecurity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; added career_stages: student.
- **Note:** Career stages (2026-12-29): WoSEC Ottawa (Women of Security) says "Whether you're a student who wants to pursue a career in the sciences" (`student`). Source: https://www.womenofsecurity.com/
- **Source:** https://www.womenofsecurity.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Leading Cyber Ladies — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://leadingcyberladies.github.io/leadingcyebrladies/chapters.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/Cyber-Ladies-Toronto/
socials:
  - https://www.linkedin.com/company/leading-cyber-ladies/
  - https://www.twitter.com/LadiesCyber
  - https://www.instagram.com/leadingcyberladies
```
- **Note:** Chapters page directs Toronto events to Meetup (skipped due to Meetup terms ban).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://leadingcyberladies.github.io/leadingcyebrladies/chapters.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://leadingcyberladies.github.io/leadingcyebrladies/chapters.html (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Ladies that UX — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/toronto/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/ladies-that-ux-toronto/
```
- **Note:** Chapter page notes Toronto chapter established July 2023 and invites UX mentors and hosts; no pricing or dated events on page.
- **Event backfill (2026-12-27):** Failed to load (ReadTimeout) on https://ladiesthatux.com/toronto/; no new fields filled.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear. Used alternate address https://www.ladiesthatux.com/toronto/.
- **Source:** https://ladiesthatux.com/toronto/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Tech x Women (Communitech)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.communitech.ca/programs/fierce-founders/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.communitech.ca/community/events/
  - platform: Luma
    url: https://luma.com/user/Communitech
career_stages:
  - founder
```
- **Note:** Fierce Founders / Tech x Women page describes Intensive Track for founders and builders toward $1M revenue; no pricing or dated events on page.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.communitech.ca/programs/fierce-founders/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/iwd2027?utm_campaign=iwd2027&utm_medium=website&utm_source=event_calendar (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Tech x Women (Communitech) says "Programs, funding and peer connections for women and non-binary founders." (`founder`). Source: https://www.communitech.ca/programs/fierce-founders/
- **Source:** https://www.communitech.ca/programs/fierce-founders/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women on Site (WOS)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.womenonsite.ca/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Chapter meetups"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenonsite.ca/events
  - platform: own-site
    url: https://www.womenonsite.ca/meetups
next_event:
  date: 2027-01-23
  url: https://www.womenonsite.ca/ticketed-events
  title: "Winter Gala"
socials:
  - https://www.instagram.com/women.on.site
  - https://www.linkedin.com/company/women-onsite/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.womenonsite.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.womenonsite.ca/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.womenonsite.ca/ticketed-events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.womenonsite.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### FutureHer (Adelois Consulting)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://adelois.com/futureher/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://adelois.com/events/?ical=1
career_stages:
  - student
  - early-career
```
- **Note:** Hybrid STEM mentorship and hands-on workshops for girls; no pricing or dated events on page.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://adelois.com/futureher/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: student, early-career.
- **Note:** Career stages (2026-12-29): FutureHer (Adelois Consulting) says "Our mentorship services are designed for girls and young women exploring STEM, university students" (`student`). Source: https://adelois.com/big-sister-services/
- **Note:** Career stages (2026-12-29): FutureHer (Adelois Consulting) says "Our mentorship services are designed for girls and young women exploring STEM, university students, recent graduates" (`early-career`). Source: https://adelois.com/big-sister-services/
- **Note:** Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state early-career.
- **Source:** https://adelois.com/big-sister-services/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### The Galhood (Toronto)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Guelph-Wellington Women in Networking (GWWIN)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.gwwin.ca/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "In-person networking events"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.gwwin.ca/event-list
socials:
  - https://www.facebook.com/GWINetworking
  - https://www.instagram.com/gwinetworking
  - https://www.linkedin.com/company/gwinetworking/
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.gwwin.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.gwwin.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Guelph-Wellington Women in Networking (GWWIN) says "is a community of women entrepreneurs" (`founder`). Source: https://www.gwwin.ca/
- **Source:** https://www.gwwin.ca/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### The Glow Collective (GLOW), Guelph
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.theglowcollectivehub.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "The GLOW Summit"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/glowcollectivehub
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.theglowcollectivehub.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): The Glow Collective (GLOW), Guelph says "The Glow Collective is for women in leadership and female entrepreneurs looking to grow personally and professionally" (`founder`). Source: https://www.theglowcollectivehub.com/why-we-glow
- **Source:** https://www.theglowcollectivehub.com/why-we-glow (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### All Women Entrepreneurship Circuit (AWEC Canada), Kingston
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.awecca.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Kingston Women Entrepreneurs Expo"
    schedule: {frequency: annual, session_length: "7 hours (9:00 AM – 4:00 PM)"}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-17
      title: "Second Annual Kingston Women Entrepreneurs Expo 2026"
      url: https://www.awecca.com/
      city: "Kingston"
event_platforms:
  - platform: own-site
    url: https://www.awecca.com/events
socials:
  - https://www.instagram.com/awec.ca
  - https://www.facebook.com/allwomenentrepreneurshipcircuit
  - https://www.linkedin.com/company/awec-all-women-entrepreneurship-circuit/
  - https://www.youtube.com/@AWECCanada
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.awecca.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.awecca.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): All Women Entrepreneurship Circuit (AWEC Canada), Kingston says "Empowering women entrepreneurs to thrive in business and life." (`founder`). Source: https://www.awecca.com/
- **Source:** https://www.awecca.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WISE Sudbury (Women in Science, Engineering, Trades and Technology)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://wisesudbury.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wisesudbury.com/events
socials:
  - https://www.facebook.com/WISESudbury
  - https://www.instagram.com/wisesudbury
  - https://www.linkedin.com/company/wise-sudbury/
  - https://x.com/WISEsudbury
```
- **Note:** Homepage describes social/outreach events and board/volunteer roles; no pricing or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wisesudbury.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://wisesudbury.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### EmpowHER Niagara (EmpowHER Niagara Business Club)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.empowherniagara.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Networking event ticket"
    kind: event-ticket
    amount: 55
    currency: CAD
    period: per-event
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-29
      title: "EmpowHER Niagara Networking Event"
      url: https://www.empowherniagara.com/
event_platforms:
  - platform: own-site
    url: https://www.empowherniagara.com/event
socials:
  - https://www.facebook.com/profile.php?id=61550572526293
  - https://www.instagram.com/empowherniagara
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.empowherniagara.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.empowherniagara.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): EmpowHER Niagara (EmpowHER Niagara Business Club) says "Empowering Business Owners to Thrive" (`founder`). Source: https://www.empowherniagara.com/
- **Source:** https://www.empowherniagara.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Future Black Female (FBF), St. Catharines
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.futureblackfemale.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.futureblackfemale.com/events
socials:
  - https://www.twitter.com/fblackfemale
  - https://www.instagram.com/fblackfemale
  - https://www.facebook.com/fblackfemale
  - https://www.linkedin.com/company/future-black-female/
career_stages:
  - founder
```
- **Note:** Homepage notes $500 scholarship for Black students going to Brock University; no membership fees or dated events on homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.futureblackfemale.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.futureblackfemale.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Future Black Female (FBF), St. Catharines says "to support Black women entrepreneurs in the Niagara Region" (`founder`). Source: https://www.futureblackfemale.com/programs
- **Note:** Career stages (2026-12-29): Future Black Female (FBF), St. Catharines also says "globe to social, political and economic opportunities for Black girls and young women (16-22 years)."; this audience wording (girls and school-age audiences) is recorded only as a note. Source: https://www.futureblackfemale.com/
- **Source:** https://www.futureblackfemale.com/programs (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### BVZ Women Who Build (Brampton Venture Zone by TMU)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.torontomu.ca/zone-learning/venture-zone-brampton/programming/bvzwomenwhobuild/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - founder
```
- **Note:** Event series for women entrepreneurs, founders, innovators and leaders; no pricing or dated 2026 events on page.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): BVZ Women Who Build (Brampton Venture Zone by TMU) says "event series supporting women tech founders" (`founder`). Source: https://www.torontomu.ca/zone-learning/venture-zone-brampton/programming/bvzwomenwhobuild/
- **Source:** https://www.torontomu.ca/zone-learning/venture-zone-brampton/programming/bvzwomenwhobuild/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WEtech Alliance — InnovateHER event series, Windsor
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.wetech-alliance.com/event/innovateher-art-ai-event/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "InnovateHER: Art & AI Event ticket"
    kind: event-ticket
    amount: 31.59
    currency: CAD
    period: per-event
    basis: observed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-01
      title: "InnovateHER: Art & AI Event (October 2026; exact day not stated on page)"
      url: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
      city: "Windsor"
event_platforms:
  - platform: own-site
    url: https://www.wetech-alliance.com/events/
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/wetech-alliance-8544424203
next_event:
  date: 2027-01-07
  url: https://www.wetech-alliance.com/event/we-spark-after-dark-networking-4/
  title: "WE-SPARK After Dark Networking"
socials:
  - https://www.facebook.com/WEtechAlliance
  - https://www.instagram.com/wetechalliance
  - https://www.twitter.com/WETECHALLIANCE
  - https://www.youtube.com/user/WetechAlliance
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.wetech-alliance.com/event/innovateher-art-ai-event/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://www.wetech-alliance.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.wetech-alliance.com/event/innovateher-art-ai-event/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): WEtech Alliance — InnovateHER event series, Windsor says "connect with a community of growth minded women and women-identifying entrepreneurs over small bites and refreshments" (`founder`). Source: https://www.wetech-alliance.com/event/innovateher-art-ai-event/
- **Source:** https://www.wetech-alliance.com/event/innovateher-art-ai-event/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### IEEE Hamilton Section — Women in Engineering (WIE)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://events.vtools.ieee.org/m/595031 (event-listing, verified_by: assistant)
```yaml
access:
  join_route: open
  selective: not-applicable
  waitlist: none
offer_schedules:
  - offer: "Online monthly meeting (last Thursday of each month)"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-26
      title: "IEEE Women in Engineering (WIE) Hamilton Section Monthly Meeting"
      url: https://events.vtools.ieee.org/m/595031
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Skipped because of robots.txt crawl-delay. No career stages added.

### Niagara Women in STEM (St. Catharines)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women Connect (Barrie), by Beyond Giving
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

---
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

## British Columbia (CA-BC)

### SCWIST (Society for Canadian Women in Science and Technology)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://scwist.ca/ , https://scwist.ca/get-involved/become-a-member/ , https://scwist.ca/events/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Discounted"
    kind: dues-tier
    amount: 25
    period: year
    includes: "Students, low income and part-time workers, unemployed and retired; currency not stated"
    basis: claimed
  - name: "Professional"
    kind: dues-tier
    amount: 80
    period: year
    includes: "Working professionals, including post-doctoral researchers and research assistants; currency not stated"
    basis: claimed
  - name: "Sustaining"
    kind: dues-tier
    amount: 150
    period: year
    includes: "Includes a tax-deductible donation of your choosing (minimum $70); currency not stated"
    basis: claimed
  - name: "Professional (3yr)"
    kind: dues-tier
    amount: 200
    period: one-time
    includes: "Three years, discounted rate for working professionals; currency not stated"
    basis: claimed
access:
  join_route: open
  selective: not-applicable
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://scwist.ca/events
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/scwist-8100918242
socials:
  - https://www.facebook.com/SCWIST
  - https://bsky.app/profile/scwist.bsky.social
  - https://www.linkedin.com/company/scwist/
  - https://www.instagram.com/scwist.canada
  - https://bsky.app/profile/scwist.ca
career_stages:
  - student
top_career_stage: student
```
- **Note:** The events page said "There are no upcoming events" and "0 events found" under past events on 2026-12-25. The homepage says "STEM Expo 2027" and "Register for free!", with no date shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://scwist.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://scwist.ca/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://scwist.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): SCWIST (Society for Canadian Women in Science and Technology) says "A membership for students, low income and part-time workers, unemployed & retired" (`student`). Source: https://scwist.ca/get-involved/become-a-member/
- **Note:** Career stages (2026-12-29): SCWIST (Society for Canadian Women in Science and Technology) also says "A membership for students, low income and part-time workers, unemployed & retired"; this audience wording (retired or unemployed workers) is recorded only as a note. Source: https://scwist.ca/get-involved/become-a-member/
- **Note:** Career stages (2026-12-29): SCWIST (Society for Canadian Women in Science and Technology) also says "learning experience designed for HR professionals and people leaders in STEM organizations who are working […]"; this audience wording (people leaders) is recorded only as a note. Source: https://scwist.ca/programs/
- **Source:** https://scwist.ca/get-involved/become-a-member/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### iWIST (Island Women in Science and Technology)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://www.iwist.ca/ , https://www.iwist.ca/events/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "AGM and Holiday Breakfast, member ticket"
    kind: event-ticket
    amount: 12
    period: per-event
    basis: claimed
  - name: "AGM and Holiday Breakfast, non-member ticket"
    kind: event-ticket
    amount: 55
    period: per-event
    basis: claimed
  - name: "Join iWIST and secure a member-priced ticket"
    kind: dues-tier
    amount: 87
    period: one-time
    includes: "Join iWIST and get a member-priced AGM ticket; currency not stated"
    basis: claimed
events_12m:
  count: 11
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-11
      title: "iWIST Annual General Meeting & Holiday Party"
      url: https://www.iwist.ca/events/2026-iwist-annual-general-meeting
      city: "Victoria"
    - date: 2026-10-14
      title: "Future Innovators: Empowering Women in STEM"
      url: https://www.iwist.ca/events/futureinnovators2026
      city: "Victoria"
    - date: 2026-08-11
      title: "iWIST presents Geeky Girls Patio Party 2026!"
      url: https://www.iwist.ca/events/geekygirlparty2026
      city: "Victoria"
    - date: 2026-06-25
      title: "iWIST Members Only Solstice Celebration"
      url: https://www.iwist.ca/events/membersonlyeventjune2026
      city: "Victoria"
    - date: 2026-05-29
      title: "Launching Your Canadian STEM Career"
      url: https://www.iwist.ca/events/
    - date: 2026-05-07
      title: "iWIST Book Club: Unlocking Leadership Mindtraps"
      url: https://www.iwist.ca/events/bookclubmay2026
    - date: 2026-04-23
      title: "iWIST Casual Drinks at Grad House"
      url: https://www.iwist.ca/events/casualdrinksapril2026
    - date: 2026-03-26
      title: "iWIST Book Club: Sand Talk"
      url: https://www.iwist.ca/events/https/bookclubmarch2026
    - date: 2026-02-10
      title: "iWIST Casual Drinks at Glo"
      url: https://www.iwist.ca/events/casualdrinksfeb2026
    - date: 2026-02-02
      title: "iWIST Book Club: Playing Big"
      url: https://www.iwist.ca/events/bookclubfeb2026
    - date: 2026-01-22
      title: "Lunch & Learn: When the Media Calls - Own your Story"
      url: https://www.iwist.ca/events/lunchlearnjan2026
event_platforms:
  - platform: own-site
    url: https://www.iwist.ca/events
socials:
  - https://www.facebook.com/iWISTVancouverIsland
  - https://www.instagram.com/iwist_org
  - https://www.linkedin.com/groups/4253390/
career_stages:
  - student
top_career_stage: student
```
- **Note:** Ticket prices are from the AGM listing; currency not stated. The October 14 event says "Register for free!". Count covers dated events listed on the events page from 2025-12-25 to 2026-12-25. The May 29 event link was not matched to its own page, so the listing URL is used.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.iwist.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.iwist.ca/events/2026-iwist-annual-general-meeting (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.iwist.ca/events/futureinnovators2026 (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.iwist.ca/events/geekygirlparty2026 (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.iwist.ca/events (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.iwist.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): iWIST (Island Women in Science and Technology) says "iWIST student members gain access to all personal benefits for a discounted price." (`student`). Source: https://www.iwist.ca/iwist-membership
- **Source:** https://www.iwist.ca/iwist-membership (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### ZILIUDI
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://ziliudi.io/ (official-site, verified_by: assistant; direct request returned 404, read through the page reader)
```yaml
price_tiers:
  - name: "AI Agent Architecture & Hands-On Workshop (Feb 28, 2026)"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Listed as Free; 100 spots, first come, first served"
    basis: claimed
events_12m:
  count: 4
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-04-11
      title: "Vibe Coding to Agentic AI Engineering"
      url: https://ziliudi.io/
    - date: 2026-03-20
      title: "Mastering the Tech Job Interview"
      url: https://ziliudi.io/
      city: "Vancouver"
    - date: 2026-02-28
      title: "AI Agent Architecture & Hands-On Workshop"
      url: https://ziliudi.io/
    - date: 2026-01-24
      title: "System Design Mock Interview"
      url: https://ziliudi.io/
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-Np0MT2r8jE2EJMR
socials:
  - https://www.youtube.com/@helloZiliudi
  - https://www.linkedin.com/company/ziliudi/
  - https://www.instagram.com/helloziliudi
```
- **Note:** "ZILIUDI operates through intentionally small circles of approximately 50 members each." Individual event links were not shown, so the homepage is used.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://luma.com/b1tamswd (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/ye1ueohw (event-listing, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://ziliudi.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.
- **Note:** Career stages (2026-12-29): ZILIUDI also says "technology industry, especially those navigating career transitions."; this audience wording (women in career transition) is recorded only as a note. Source: https://ziliudi.io/

### VanWIT (Vancouver Women in Technology)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://vanwit.ca/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.vanwit.ca/ (unreachable: SSLError); http://vanwit.ca/ (HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 403). No career stages added.

### Women in Product — Vancouver chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/vancouver/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - mid-career
top_career_stage: mid-career
```
- **Note:** Chapter page points to the newsletter for upcoming events; no prices, access terms or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/vancouver/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: mid-career.
- **Note:** Career stages (2026-12-29): Women in Product — Vancouver chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- **Source:** https://womenpm.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### WCT — British Columbia chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - early-career
  - senior
  - executive
top_career_stage: executive
```
- **Note:** National WCT homepage only; no BC chapter prices, access terms or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: early-career, senior, executive.
- **Note:** Career stages (2026-12-29): WCT — British Columbia chapter says "development program tailored to early career women" (`early-career`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): WCT — British Columbia chapter says "Tailored for mid-level managers" (`senior`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): WCT — British Columbia chapter says "The Pinnacle Project is for women in Director and VP roles aspiring to move into C-Suite roles" (`executive`). Source: https://wct-fct.com/programs/
- **Source:** https://wct-fct.com/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### IEEE Thompson Okanagan Section — Women in Engineering
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** http://www.okanagan.ieee.ca/ (official-site, verified_by: assistant)
- **Status:** The section homepage lists section-wide events and symposia, none identified as Women in Engineering events. No fields filled.
```yaml
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/e/pcb-design-soldering-workshop-tickets-2003442351003
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** http://www.okanagan.ieee.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### YYJ Tech Ladies
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`; Tech Ladies is on the terms-ban list).
- **Event backfill (2026-12-27):** terms-skip (no official URL in `candidates.md`, listed as `unverified`; Tech Ladies is on the terms-ban list). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped because of an existing terms or access restriction. Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (registry terms flag). No career stages added.

### PayTech Women — Vancouver Chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare 403 on paytechwomen.org). Not opened.
- **Event backfill (2026-12-27):** terms-skip (paytechwomen.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (paytechwomen.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (paytechwomen.org). No career stages added.

### WCE Vancouver (Women in Consulting Engineering)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://wcecanada.com/ , https://wcecanada.com/membership-vancouver/ , https://wcecanada.com/mentorship-vancouver/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "WCE Vancouver membership"
    kind: dues-tier
    amount: 0
    period: year
    includes: "\"There is no cost to become a member!\""
    basis: claimed
access:
  join_route: open
  selective: not-applicable
offer_schedules:
  - offer: "Mentorship: annual in-person fall event, annual virtual spring event"
    schedule: {frequency: annual}
  - offer: "Mentorship: quarterly group sessions (virtual or in person)"
    schedule: {frequency: quarterly}
  - offer: "Continual drop-in mentorship"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/18821494620
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/54689655423
socials:
  - https://www.instagram.com/wcevancouver
  - https://www.linkedin.com/company/wce-vancouver/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### DAWEG (Development and Advancement of Women in Engineering and Geosciences), Victoria
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://daweg.ca/ , https://daweg.ca/events/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Victoria meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-23
      title: "Breakfast meeting to celebrate International Women in Engineering Day"
      url: https://daweg.ca/events/
event_platforms:
  - platform: own-site
    url: https://daweg.ca/calendar/
  - platform: own-site
    url: https://daweg.ca/events/
```
- **Note:** Monthly schedule comes from the candidate row's earlier reading of the about page ("meet roughly once per month"), not re-read today.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://daweg.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Black Women Tech Hub (BWTH)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://bwbntechhub.com/ (official-site, verified_by: assistant; direct request returned 500, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes mentorship programs by career stage, a job board and events; no prices, access terms or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots HTTP 500) on https://bwbntechhub.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots HTTP 500). Other attempts: https://www.bwbntechhub.com/ (robots HTTP 500); http://bwbntechhub.com/ (robots HTTP 500); http://www.bwbntechhub.com/ (robots HTTP 500). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt HTTP 500). No career stages added.

### IEEE Victoria Section — Women in Engineering
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://r7.ieee.org/victoria-wie/ (official-site, verified_by: assistant; direct request failed, read through the page reader)
- **Status:** The page returned only a footer line through the page reader. No fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://r7.ieee.org/victoria-wie/events/
socials:
  - https://www.twitter.com/ieeewie
  - https://www.facebook.com/ieeewomeninengineering
  - https://www.instagram.com/ieeewie.exchange
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://r7.ieee.org/victoria-wie/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://r7.ieee.org/victoria-wie/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Ladies that UX — Vancouver chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/vancouver/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Chapter events"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/Ladies-that-UX/
```
- **Note:** "We host events about 6 times per year." Events are listed on Meetup, which was not opened (terms ban).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ladiesthatux.com/vancouver/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Official site could not be used (ReadTimeout). No career stages added.

### Megaphone Project
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.megaphoneproject.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Legacy Builder"
    kind: dues-tier
    amount: 947
    currency: CAD
    period: year
    includes: "Approximately $79/month, billed annually; excludes taxes"
    basis: claimed
  - name: "Founder Membership"
    kind: dues-tier
    amount: 89
    currency: CAD
    period: month
    includes: "Excludes taxes"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "Annual membership renews annually unless cancelled. Monthly memberships have a 3-month minimum commitment."
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: application
  selective: not-stated
offer_schedules:
  - offer: "Bi-weekly live sessions"
    schedule: {frequency: biweekly}
  - offer: "Regional pairing, monthly"
    schedule: {frequency: monthly}
event_platforms:
  - platform: own-site
    url: https://www.megaphoneproject.com/events
socials:
  - https://www.instagram.com/themegaphone.project
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.megaphoneproject.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.megaphoneproject.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Megaphone Project says "membership community for women entrepreneurs and women in business seeking real connection" (`founder`). Source: https://www.megaphoneproject.com/
- **Source:** https://www.megaphoneproject.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Nanaimo Women's Business Network (NWBN)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://www.nanaimowbn.com/ , https://www.nanaimowbn.com/events (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly themed events"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-16
      title: "Member Displays - Dec 2026"
      url: https://www.nanaimowbn.com/event-details-registration/member-displays-dec-2026
      city: "Nanaimo"
event_platforms:
  - platform: own-site
    url: https://www.nanaimowbn.com/events
cost_terms:
  refund_note: "Event tickets: full refund if cancelled more than 72 hours before the event; no refund within 72 hours. Cancel a reservation by emailing the organization."
career_stages:
  - founder
```
- **Note:** Paid membership with member-priced tickets; membership and ticket prices not shown. Upcoming: Marketing Lab (Jan 27, 2027) and IWD2027 (Mar 31, 2027), outside the 12-month window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city, cost_terms.
- **Source:** https://www.nanaimowbn.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://www.nanaimowbn.com/general-5 (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Nanaimo Women's Business Network (NWBN) says "The NWBN is dedicated to supporting community members, entrepreneurs, and business professionals in achieving their highest potential." (`founder`). Source: https://www.nanaimowbn.com/
- **Source:** https://www.nanaimowbn.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WeBC (Women's enterprise organization of BC)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://we-bc.ca/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Free SMART On-Demand Programs"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://we-bc.ca/events
next_event:
  date: 2027-01-27
  url: https://events.we-bc.ca/event/building-business-value-grow-a-business-thats-worth-more-and-relies-less-on-you/
  title: "Building Business Value: Grow a Business That’s Worth More and Relies Less on You"
socials:
  - https://www.instagram.com/thewebc
  - https://www.linkedin.com/company/thewebc/
  - https://www.youtube.com/@TheWeBC
  - https://www.facebook.com/TheWeBC
career_stages:
  - founder
```
- **Note:** Homepage lists free programs and info sessions ("REGISTER FREE", "ENROLL FREE") and a January 27 session, "Building Business Value", without a year. No dated events in the window could be confirmed.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://we-bc.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://we-bc.ca/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://we-bc.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): WeBC (Women's enterprise organization of BC) says "Supporting Women Entrepreneurs in BC" (`founder`). Source: https://we-bc.ca/
- **Source:** https://we-bc.ca/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Northern BC Women in Business Association
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://northernbcwib.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://northernbcwib.ca/events
socials:
  - https://www.facebook.com/189589550911886
  - https://www.instagram.com/northbc.wib
  - https://www.linkedin.com/company/northern-bc-women-in-business-association/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://northernbcwib.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://northernbcwib.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Resilient Women in Business (Nanaimo)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://resilientwomeninbusiness.com/home (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.ca/o/resilient-women-in-business-18411879244
career_stages:
  - founder
```
- **Note:** Homepage describes a membership and academy; prices not shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://resilientwomeninbusiness.eventbrite.ca (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Resilient Women in Business (Nanaimo) says "Resilient Women is a community of like-minded women entrepreneurs who are seek guidance" (`founder`). Source: https://resilientwomeninbusiness.com/about
- **Source:** https://resilientwomeninbusiness.com/about (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Kootenay Women in Business (KWIB)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Sources:** https://www.kootenaywomen.com/ , https://www.kootenaywomen.com/events (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Kootenay Connections (online)"
    schedule: {frequency: biweekly}
  - offer: "Kootenay Women Summit"
    schedule: {frequency: annual}
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-04
      title: "Know Your Worth Workshops & Retreats"
      url: https://www.kootenaywomen.com/events
    - date: 2026-10-22
      title: "Know Your Worth retreat (October 22-23, 2026)"
      url: https://www.kootenaywomen.com/events
event_platforms:
  - platform: own-site
    url: https://www.kootenaywomen.com/events
socials:
  - https://www.facebook.com/kootenaywomeninbusiness
  - https://www.instagram.com/kootenaywomeninbusiness
career_stages:
  - founder
```
- **Note:** Kootenay Connections says "Happens Twice Every Month", filed as `biweekly`.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.kootenaywomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.kootenaywomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Kootenay Women in Business (KWIB) says "Empowering Kootenay Women Entrepreneurs - Kootenay Women In Business" (`founder`). Source: https://www.kootenaywomen.com/
- **Source:** https://www.kootenaywomen.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Comox Valley Women's Business Network (CVWBN)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.cvwbn.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly program (2nd Wednesday of each month)"
    schedule: {frequency: monthly}
  - offer: "Winter 2027 Peer Mentorship"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "Starts mid-January; apply by December 31"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.cvwbn.org/events-calendar
  - platform: own-site
    url: https://www.cvwbn.org/upcoming-events
socials:
  - https://www.facebook.com/cvwbn
  - https://www.instagram.com/comoxvalleywbn
  - https://www.linkedin.com/company/comox-valley-women-business-network/
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.cvwbn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.cvwbn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Comox Valley Women's Business Network (CVWBN) says "Supporting Women Entrepreneurs in BC through Collaboration" (`founder`). Source: https://www.cvwbn.org/
- **Source:** https://www.cvwbn.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Vancouver Island Women Connect (VIWC)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.viwconnect.com/home (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual conference"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.viwconnect.com/event-list
socials:
  - https://www.facebook.com/viwconnect
  - https://www.instagram.com/viwconnect
career_stages:
  - founder
```
- **Note:** Listed events are upcoming in 2027 (Jan 10, Jan 29), outside the 12-month window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.viwconnect.com/home (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.viwconnect.com/home (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Vancouver Island Women Connect (VIWC) says "Membership is designed for women entrepreneurs" (`founder`). Source: https://www.viwconnect.com/membership
- **Source:** https://www.viwconnect.com/membership (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### BC Women's Business Network (BCWBN)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Failed to load (listed page returned 404; homepage returned 403). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.bcwomensbusinessnetwork.com/community/public; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://bcwomensbusinessnetwork.com/community/public (HTTP 404); http://www.bcwomensbusinessnetwork.com/community/public (HTTP 404); http://bcwomensbusinessnetwork.com/community/public (HTTP 404). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 404). No career stages added.

### Penticton Women in Business (PWIB)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.penticton.org/pentiction-women-in-business (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Business & Bites Luncheons"
    schedule: {frequency: not-stated, session_length: "11:30 AM - 1:00 PM"}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.penticton.org/events
career_stages:
  - senior
  - founder
top_career_stage: senior
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.penticton.org/pentiction-women-in-business (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: senior, founder.
- **Note:** Career stages (2026-12-29): Penticton Women in Business (PWIB) says "organization that brings together businesses of all sizes, non-profits, entrepreneurs, managers" (`senior`, `founder`). Source: https://www.penticton.org/who-we-are
- **Source:** https://www.penticton.org/who-we-are (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Langley Women's Business Network
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528 (event-listing, verified_by: assistant; direct request returned 403, read through the page reader)
```yaml
price_tiers:
  - name: "Holiday Open House admission (suggested donation)"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Suggested donation of $10, $25 or $50; currency not stated"
    basis: claimed
access:
  join_route: invite-only
  selective: not-stated
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-01
      title: "Langley Women's Business Network - Holiday Open House"
      url: https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528
```
- **Note:** `invite-only` comes from the earlier note on this row in `registry/candidates.md` (event page opened 2026-12-09 morning): "Event is exclusive to Langley Chamber members and invited guests." Not re-seen on 2026-12-25.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.langleychamber.com/events/details/langley-women-s-business-network-holiday-open-house-7528; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 403). No career stages added.

### Chilliwack Chamber Women's Leadership Collective
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.chilliwackchamber.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.chilliwackchamber.com/events/
career_stages:
  - founder
```
- **Note:** The homepage lists the Collective and shows a Women in Touch recap without a date. Other dated events on the page are chamber events, not attributed to the Collective.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.chilliwackchamber.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Chilliwack Chamber Women's Leadership Collective says "workshops to empower business owners and entrepreneurs." (`founder`). Source: https://www.chilliwackchamber.com/
- **Source:** https://www.chilliwackchamber.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Vernon Women in Business (VWIB)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Stem (Burnaby)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Workable Woman Community (Vancouver)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Sunshine Coast Business Women's Network
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Business – Pitt Meadows & Maple Ridge
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Science World — Girls and STEAM
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.scienceworld.ca/girls-and-steam/girls-and-steam-summit/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Girls and STEAM Summit"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
career_stages:
  - student
```
- **Note:** "9th annual" summit for girls; no summit date shown on the page.

---
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): Science World — Girls and STEAM says "FSL programs for grade 10-12 students." (`student`). Source: https://www.scienceworld.ca/join-our-team/
- **Source:** https://www.scienceworld.ca/join-our-team/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

## National and multi-province

### Women in Communications & Technology (WCT)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
cost_terms:
  refund_note: "Cancellation requires 14 days' notice on the monthly plan and 30 days' notice on the annual plan."
socials:
  - https://www.linkedin.com/company/518228/
career_stages:
  - early-career
  - senior
  - executive
top_career_stage: executive
```
- **Event backfill (2026-12-27):** Checked official public pages; added cost_terms.
- **Source:** https://wct-fct.com/membership/ (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: early-career, senior, executive.
- **Note:** Career stages (2026-12-29): Women in Communications & Technology (WCT) says "development program tailored to early career women" (`early-career`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): Women in Communications & Technology (WCT) says "Tailored for mid-level managers" (`senior`). Source: https://wct-fct.com/programs/
- **Note:** Career stages (2026-12-29): Women in Communications & Technology (WCT) says "The Pinnacle Project is for women in Director and VP roles aspiring to move into C-Suite roles" (`executive`). Source: https://wct-fct.com/programs/
- **Source:** https://wct-fct.com/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Canada Learning Code (Career Collective)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.canadalearningcode.ca/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://canadalearningcode.ca/ (unreachable: SSLError); http://www.canadalearningcode.ca/ (unreachable: ConnectionError); http://canadalearningcode.ca/ (unreachable: ConnectionError). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt ConnectionError). No career stages added.

### WiCyS Western Canada Affiliate
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/wicys-western-canada-affiliate/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
socials:
  - https://www.youtube.com/@wicyswesterncanada4523
  - https://www.instagram.com/wicys_westerncanada
  - https://www.twitter.com/CanadaWicys
```
- **Note:** Page lists WiCyS-wide conferences and career fairs, none tied to the Western Canada affiliate with a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.wicys.org/wicys-western-canada-affiliate/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicys.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.wicys.org/wicys-western-canada-affiliate/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Women in AI (WAI) Canada
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womeninai.co/canada (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/womeninai/
  - https://www.twitter.com/women_in_ai
  - https://www.facebook.com/womeninai
career_stages:
  - early-career
top_career_stage: early-career
```
- **Note:** Page describes the WaiMentorship Canada program and calls for mentors; no prices, dates or program structure details shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.womeninai.co/canada (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: early-career.
- **Note:** Career stages (2026-12-29): Women in AI (WAI) Canada says "assist those women who are already in their early career or aspire to be in a career in AI" (`early-career`). Source: https://www.womeninai.co/canada
- **Source:** https://www.womeninai.co/canada (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Women CyberSecurity Society (WCS2)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://womencybersecuritysociety.org/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  selective: not-stated
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/WomenCSSocietyInc
  - https://www.instagram.com/womencssociety
  - https://www.linkedin.com/company/women-cybersecurity-society-wcs2/
  - https://x.com/WomenCSSociety
  - https://www.youtube.com/@womenincybersecurity
```
- **Note:** Volunteer sign-up says "Someone from our team will review your application"; membership price not shown. Members get 30% off training programs.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://womencybersecuritysociety.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### CanWIT (Canadian Women in Technology)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Tech® Canada
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://women-in-tech.org/ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.twitter.com/WomenInTechOrg
  - https://www.linkedin.com/company/womenintechorg/
  - https://www.instagram.com/womenintechorg
  - https://www.facebook.com/WomenInTechorg
career_stages:
  - student
top_career_stage: student
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://women-in-tech.org/ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; added career_stages: student.
- **Note:** Career stages (2026-12-29): Women in Tech® Canada says "Whether you’re a seasoned professional, a student aspiring to enter the tech field" (`student`). Source: https://women-in-tech.org/ca/
- **Source:** https://women-in-tech.org/ca/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Femme Alliance Network (FAN)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.femmealliancenetwork.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.femmealliancenetwork.com/event-list
socials:
  - https://www.instagram.com/femmealliancenetwork
  - https://www.linkedin.com/company/femme-alliance-network/
  - https://www.youtube.com/@femmealliancenetwork
career_stages:
  - career-changer
```
- **Note:** Describes the Reinvention Lab mentorship and career cohort; no intake, size or dates shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.femmealliancenetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.femmealliancenetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: career-changer.
- **Note:** Career stages (2026-12-29): Femme Alliance Network (FAN) says "FAN supports women in transition - those navigating career change" (`career-changer`). Source: https://www.femmealliancenetwork.com/about-us
- **Source:** https://www.femmealliancenetwork.com/about-us (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women in Payments — Canadian chapter
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://womeninpayments.org/canada/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** "Canada 2027 Symposium – More details coming soon."
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womeninpayments.org/canada/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.
- **Note:** Career stages (2026-12-29): Women in Payments — Canadian chapter also says "This module is ideal for people leaders shaping the teams and talent strategies their organizations will need next."; this audience wording (people leaders) is recorded only as a note. Source: https://womeninpayments.org/leadership-collective-2027-cohort-4/

### CryptoChicks
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://cryptochicks.ca/ (official-site, verified_by: assistant; direct request returned 403, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Page reader showed dates May 14, 2026 and January 15, 2026 without clear event titles, so they were not counted.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://cryptochicks.ca/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Women Shaping Data + AI, Canada (Databricks User Groups)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://usergroups.databricks.com/events/details/databricks-user-groups-women-shaping-data-ai-canada-presents-women-shaping-data-ai-calgary-edition/ (event-listing, verified_by: assistant)
```yaml
price_tiers:
  - name: "Calgary Edition"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Listed as Free Edition"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-24
      title: "Women Shaping Data + AI Calgary Edition"
      url: https://usergroups.databricks.com/events/details/databricks-user-groups-women-shaping-data-ai-canada-presents-women-shaping-data-ai-calgary-edition/
      city: "Calgary"
event_platforms:
  - platform: own-site
    url: https://usergroups.databricks.com/events/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://usergroups.databricks.com/events/details/databricks-user-groups-women-shaping-data-ai-canada-presents-women-shaping-data-ai-calgary-edition/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### WomenHack
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://womenhack.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Candidate profile and event attendance"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Candidates attend free by invitation"
    basis: claimed
access:
  join_route: invite-only
  selective: not-stated
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://womenhack.com/events/
socials:
  - https://www.facebook.com/womenhack
  - https://www.instagram.com/womenhack
  - https://www.twitter.com/womenhack
  - https://www.linkedin.com/company/womenhack/
career_stages:
  - early-career
top_career_stage: early-career
```
- **Note:** Employer seats "from $495" are employer prices, not candidate prices. Listed events (Feb 16, Feb 23) show no year.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womenhack.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://womenhack.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: early-career.
- **Note:** Career stages (2026-12-29): WomenHack says "The WomenHack speed interview format is particularly well-suited for early-career women transitioning from education to the workforce" (`early-career`). Source: https://womenhack.com/girls-in-tech/
- **Source:** https://womenhack.com/girls-in-tech/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### BrainSTEM Alliance
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://brainstemalliance.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://brainstemalliance.com/calendar/
socials:
  - https://www.facebook.com/BrainStemAlliance
  - https://x.com/brainstemally
  - https://www.instagram.com/brainstemalliance
  - https://www.linkedin.com/company/brainstem-alliance/
```
- **Note:** Programs for girls and youth in STEM.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://brainstemalliance.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://brainstemalliance.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Black Kids Code (Girls)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://blackkidscode.com/programs/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "In-person workshops for girls aged 8-17"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Cost: FREE"
    basis: claimed
offer_schedules:
  - offer: "Monthly in-person workshops"
    schedule: {frequency: monthly}
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-12
      title: "Creative Coding Lab"
      url: https://blackkidscode.com/programs/
    - date: 2026-11-21
      title: "Python Unlocked"
      url: https://blackkidscode.com/programs/
    - date: 2026-10-24
      title: "In-person workshop (title not captured)"
      url: https://blackkidscode.com/programs/
event_platforms:
  - platform: own-site
    url: https://blackkidscode.com/workshops/
next_event:
  date: 2027-01-30
  url: https://blackkidscode.com/programs/artificial-intelligence-unleashed/
  title: "Artificial Intelligence Unleashed"
socials:
  - https://www.instagram.com/blackkidscode
  - https://www.facebook.com/blackkidscodegirls
  - https://www.twitter.com/blackkidscodeca
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://blackkidscode.com/programs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://blackkidscode.com/programs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.
- **Note:** Career stages (2026-12-29): Black Kids Code (Girls) also says "safe and encouraged—we empower girls to see themselves as future innovators"; this audience wording (girls and school-age audiences) is recorded only as a note. Source: https://blackkidscode.com/about-us/

### WiSPY (Women in Software & Python)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womeninsoftware.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-6rgWnnHYHjPCnX0
socials:
  - https://github.com/womeninsoftware
  - https://join.slack.com/t/womeninsoftwarepython/shared_invite/zt-2mpfxsvlg-_~of~nXCJcMOfylYvqgv1A
  - https://www.instagram.com/womeninsoftwarepython
  - https://www.twitter.com/womensoftwarepy
  - https://www.facebook.com/groups/womeninsoftwarepython
  - https://www.linkedin.com/groups/14431749/
  - https://discord.gg/eXPJSSHdsg
```
- **Note:** Events are linked on Luma; the Luma page was not opened this session.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** http://www.womeninsoftware.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 7 social accounts.
- **Source:** http://www.womeninsoftware.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### WomenTech Network
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womentech.net/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.womentech.net/women-in-tech-events
  - platform: own-site
    url: https://www.womentech.net/events
next_event:
  date: 2027-01-27
  url: https://www.womentech.net/events/careers-in-tech-stories-and-possibilities
  title: "Careers in Tech: Stories and Possibilities"
socials:
  - https://www.linkedin.com/company/womentech-network/
  - https://www.facebook.com/womentech.net
  - https://www.instagram.com/womentechnet
  - https://www.twitter.com/WomenTechNet
  - https://www.youtube.com/c/WomeninTech-Network
career_stages:
  - student
  - early-career
  - founder
  - career-changer
top_career_stage: early-career
```
- **Note:** Lists Professional, Founding and Executive memberships without prices on the homepage. Global Conference 2027 (May 18-21, 2027) is upcoming.

---
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.womentech.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.womentech.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student, early-career, founder, career-changer.
- **Note:** Career stages (2026-12-29): WomenTech Network says "For students, recent graduates and professionals facing job loss." (`student`, `early-career`). Source: https://www.womentech.net/women-in-tech-mentoring-platform
- **Note:** Career stages (2026-12-29): WomenTech Network says "whether you're a programmer, a hardware specialist, an entrepreneur" (`founder`). Source: https://www.womentech.net/
- **Note:** Career stages (2026-12-29): WomenTech Network says "Whether you're changing careers" (`career-changer`). Source: https://www.womentech.net/women-in-tech-mentoring-platform
- **Source:** https://www.womentech.net/women-in-tech-mentoring-platform (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)
- **Source:** https://www.womentech.net/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

## United States (US)

### NYC Fintech Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nycfintechwomen.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 0
    period: year
    includes: "'Free to join'; billing period not stated"
    basis: claimed
access:
  join_route: open
  selective: not-applicable
offer_schedules:
  - offer: "Annual Summit"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.nycfintechwomen.com/events.html
  - platform: Luma
    url: https://luma.com/nycfintechwomen
socials:
  - https://www.linkedin.com/company/nyc-fintech-women/
career_stages:
  - executive
  - founder
top_career_stage: executive
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.nycfintechwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.nycfintechwomen.com/events.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.nycfintechwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: executive, founder.
- **Note:** Career stages (2026-12-29): NYC Fintech Women says "Our events bring together founders, investors, and executives across every corner of financial services." (`executive`, `founder`). Source: https://www.nycfintechwomen.com/
- **Source:** https://www.nycfintechwomen.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Women in Security and Privacy (WISP)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wisporg.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wisporg.com/upcoming-events
  - platform: Luma
    url: https://luma.com/user/usr-KFPxn02L9vuFBVP
socials:
  - https://www.linkedin.com/company/women-in-security-and-privacy/
  - https://www.facebook.com/WISPFB
  - https://www.twitter.com/wisporg
  - https://www.instagram.com/wispsfbayarea
```
- **Note:** Homepage describes mentorship, events and workshops; no prices, access terms or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.wisporg.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/3svbqv18 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.wisporg.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### WiCyS NY Metro Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/event/financial-services-ai-security-forum/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
```
- **Note:** The listed page is a WiCyS event page showing WiCyS-wide conference navigation; no affiliate-specific prices or dated events captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.wicys.org/event/financial-services-ai-security-forum/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicys.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### getWITit (NY & NJ chapter)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://getwitit.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://getwitit.org/events
career_stages:
  - senior
top_career_stage: senior
```
- **Note:** Homepage describes mentorship programs, networking events and workshops; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://getwitit.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: senior.
- **Note:** Career stages (2026-12-29): getWITit (NY & NJ chapter) says "is designed for all people in tech who are ready to move from manager to strategic leader." (`senior`). Source: https://getwitit.org/catalyst-leadership-program
- **Source:** https://getwitit.org/catalyst-leadership-program (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Women In Product — New York City chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/new-york-city/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - mid-career
top_career_stage: mid-career
```
- **Note:** Chapter page points to the newsletter for upcoming events.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/new-york-city/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: mid-career.
- **Note:** Career stages (2026-12-29): Women In Product — New York City chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- **Note:** Career stages (2026-12-29): Women In Product — New York City chapter also says "and empower a global community of women product managers who build impactful products here in New York City."; this audience wording (product managers) is recorded only as a note. Source: https://womenpm.org/join-our-community/new-york-city/
- **Source:** https://womenpm.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Latinas in Tech — New York City chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 200, but the page body held only 'New York City'). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### New York Women's Chamber of Commerce (NYWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nywcc.org/home (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.nywcc.org/chamber-events
socials:
  - https://www.facebook.com/NYWomensCHAMBEROFCOMMERCE
  - https://www.twitter.com/NYWomensChamber
  - https://www.linkedin.com/company/ny-women%27s-chamber-of-commerce/
  - https://www.instagram.com/nywomenschamber
career_stages:
  - founder
```
- **Note:** Upcoming listings on Dec 29, 2026 and Jan 6, 2027 are outside the 12-month window. Mailing list described as weekly news.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.nywcc.org/home (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.nywcc.org/home (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): New York Women's Chamber of Commerce (NYWCC) says "Promoting, Connecting and Opening Doors for Women Entrepreneurs." (`founder`). Source: https://www.nywcc.org/home
- **Source:** https://www.nywcc.org/home (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Intrepid Museum — Girls in Science & Engineering Day
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://intrepidmuseum.org/2026-02-24/intrepid-museum-hosts-12th-annual-girls-science-engineering-day-saturday-march-14th (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Girls in Science & Engineering Day"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-03-14
      title: "12th Annual Girls in Science & Engineering Day"
      url: https://intrepidmuseum.org/2026-02-24/intrepid-museum-hosts-12th-annual-girls-science-engineering-day-saturday-march-14th
event_platforms:
  - platform: own-site
    url: https://intrepidmuseum.org/events/calendar
  - platform: own-site
    url: https://intrepidmuseum.org/events
```
- **Note:** Date read as March 14, 2026 from the post dated Feb 24, 2026.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://intrepidmuseum.org/2026-02-24/intrepid-museum-hosts-12th-annual-girls-science-engineering-day-saturday-march-14th (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://intrepidmuseum.org/events/calendar (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Data + Women NYC (Tableau User Group)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://usergroups.tableau.com/data-women-nyc/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Quarterly meetings"
    schedule: {frequency: quarterly}
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "Salesforce World Tour Eve Celebration"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-salesforce-world-tour-eve-celebration/
      city: "New York"
    - date: 2026-03-25
      title: "The (AI) Future of Tableau Public: Roadmap & Community Discussion"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-the-ai-future-of-tableau-public-roadmap-amp-community-discussion/
      city: "New York"
event_platforms:
  - platform: own-site
    url: https://usergroups.tableau.com/events/
```
- **Note:** Dates were shown in Spanish abbreviations ('2 dic 2026', '25 mar 2026').
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://usergroups.tableau.com/data-women-nyc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-salesforce-world-tour-eve-celebration/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-the-ai-future-of-tableau-public-roadmap-amp-community-discussion/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### WE NYC (Women Entrepreneurs NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://we.nyc/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Weekly sessions with women entrepreneurs"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://we.nyc/events/
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/women-entrepreneurs-nyc-we-nyc-8061499227
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/8061499227
next_event:
  date: 2027-01-11
  url: https://www.eventbrite.com/e/we-connect-we-nyc-orientation-mentorship-support-tickets-2001067009292
  title: "WE Connect: WE NYC Orientation & Mentorship Support"
socials:
  - https://www.facebook.com/groups/wenyc
career_stages:
  - founder
```
- **Note:** Homepage mentions free guides and tools and weekly sessions; no dated events in the window captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://we.nyc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://we.nyc/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.eventbrite.com/e/we-connect-we-nyc-orientation-mentorship-support-tickets-2005716690614 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://we.nyc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): WE NYC (Women Entrepreneurs NYC) says "WE support women entrepreneurs by connecting them to other SBS services." (`founder`). Source: https://we.nyc/
- **Source:** https://we.nyc/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### SheXTech NYC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### HERA (women's career-transition network)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women In Deep Tech (NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### NYC Women in Machine Learning & Data Science (NYC WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Software Engineering NYC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Cybersecurity — Cyberjutsu — NY
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women.NYC (NYC Economic Development Corporation)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (browser-verification page returned instead of content). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Girls Who Code
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlswhocode.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Programs"
    kind: program-fee
    amount: 0
    period: one-time
    includes: "'Girls Who Code programs are free'; period not stated"
    basis: claimed
outcomes_claimed:
  - claim: "Has served 860,000 girls, women, and nonbinary individuals (community's own claim)"
    kind: other
    as_of: 2026-12-25
    claimed_at: https://girlswhocode.com/
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/girlswhocode
  - https://www.youtube.com/user/GirlsWhoCode
  - https://www.facebook.com/GirlsWhoCode
  - https://www.twitter.com/girlswhocode
  - https://www.linkedin.com/school/girlswhocode/
career_stages:
  - student
  - early-career
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://girlswhocode.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: student, early-career.
- **Note:** Career stages (2026-12-29): Girls Who Code says "supporting college-aged students and early career professionals (18-25)" (`student`, `early-career`). Source: https://girlswhocode.com/programs
- **Note:** Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state early-career.
- **Source:** https://girlswhocode.com/programs (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Black Girls Code
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wearebgc.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://community.wearebgc.org/events
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/black-girls-code-2943822513
next_event:
  date: 2027-01-18
  url: https://community.wearebgc.org/events/315721
  title: "Activision | Play It Forward: MLK Day of Service"
socials:
  - https://www.youtube.com/user/BlackGirlsCode
  - https://www.instagram.com/blackgirlscode
  - https://www.linkedin.com/company/black-girls-code/
  - https://www.facebook.com/BlackGirlsCodeOrg
  - https://www.tiktok.com/@blackgirlscode
  - https://x.com/BlackGirlsCode
```
- **Note:** Homepage describes workshops and free coding lessons on YouTube; no dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://community.wearebgc.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://www.wearebgc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 6 social accounts.
- **Source:** https://www.wearebgc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Girls Inc. of New York City
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.girlsincnyc.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.girlsincnyc.org/events
socials:
  - https://www.instagram.com/girlsincnyc
  - https://www.linkedin.com/company/girlsincnyc/
  - https://www.facebook.com/girlsincnyc
  - https://www.youtube.com/@girls-inc-nyc
career_stages:
  - student
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.girlsincnyc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.girlsincnyc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): Girls Inc. of New York City says "movement to effect positive change with and for students." (`student`). Source: https://www.girlsincnyc.org/
- **Source:** https://www.girlsincnyc.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Queens Women's Chamber of Commerce (QWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://qwcc.nyc/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual awards and recognition programs"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://qwcc.nyc/events/
socials:
  - https://www.facebook.com/qwcc.nyc
  - https://www.instagram.com/qwcc__
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://qwcc.nyc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://qwcc.nyc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Queens Women's Chamber of Commerce (QWCC) says "Connecting Entrepreneurs to organizations, allies and the community to grow and strengthen their business!" (`founder`). Source: https://qwcc.nyc/
- **Source:** https://qwcc.nyc/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Lesbians Who Tech & Allies (LWT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://lwtsquad.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
career_stages:
  - senior
  - executive
top_career_stage: executive
```
- **Note:** Homepage promotes LWTSUMMIT, June 7-9, 2027 (upcoming), with ticket options shown at $2000, $3000 and $800*; currency not stated. Summit tickets are not recorded as tiers because the ticket types were not clear.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://lwtsquad.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: senior, executive.
- **Note:** Career stages (2026-12-29): Lesbians Who Tech & Allies (LWT) says "Join 200 executives for a curated three-day experience for senior leaders navigating AI strategy, organizational transformation, and executive growth." (`senior`, `executive`). Source: https://lwtsquad.com/lwtsummit-2027/
- **Source:** https://lwtsquad.com/lwtsummit-2027/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### AIANY Women in Architecture Committee — Girls Build!
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://calendar.aiany.org/2026/06/20/2026-girls-build/ (event-listing, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Girls Build!"
    schedule: {frequency: annual, session_length: "11:00 AM - 1:00 PM"}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-20
      title: "Girls Build! 2026"
      url: https://calendar.aiany.org/2026/06/20/2026-girls-build/
```
- **Note:** 5th annual event for girls aged 11-15.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Brooklyn Women's Business Center (BWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://brooklynwomen.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - founder
```
- **Note:** Page invites readers to register as a member of the center; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://brooklynwomen.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Brooklyn Women's Business Center (BWBC) says "At the Brooklyn Women’s Business Center our mission is to support business owners in overcoming challenges" (`founder`). Source: https://brooklynwomen.org/about/
- **Source:** https://brooklynwomen.org/about/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### BOC Women's Business Centers (BOC Network)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bocwbc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/boc_wbc
  - https://www.twitter.com/boc_wbc
  - https://www.facebook.com/bocwbc
  - https://www.linkedin.com/company/boc-wbc/
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.bocwbc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): BOC Women's Business Centers (BOC Network) says "educating and empowering underserved women entrepreneurs, the WBC contributes to the economic, cultural, and social vitality of our communities." (`founder`). Source: https://www.bocwbc.org/
- **Source:** https://www.bocwbc.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### She Means Business: Long Island
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### North Brooklyn Women Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Products by Women (Women in Product Hub)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://productsbywomen.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://productsbywomen.com/events
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://productsbywomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Women In Product — San Francisco chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/san-francisco/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - mid-career
top_career_stage: mid-career
```
- **Note:** Chapter page points to the newsletter for upcoming events.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/san-francisco/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: mid-career.
- **Note:** Career stages (2026-12-29): Women In Product — San Francisco chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- **Source:** https://womenpm.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### NAWBO San Francisco Bay Area chapter (NAWBO-SFBA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbo.org/events/category/chapter/san-francisco-bay-area (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://nawbo.org/events
next_event:
  date: 2027-01-05
  url: https://nawbo.org/event/ai-learning-lab-exploring-muse-ai-for-your-business-jan-2027/
  title: "AI Learning Lab: Exploring AI for Your Business (Jan 2027)"
career_stages:
  - student
  - founder
top_career_stage: student
```
- **Note:** Chapter events listing; no dated events in the window captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://nawbo.org/events/category/chapter/san-francisco-bay-area (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://nawbo.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student, founder.
- **Note:** Career stages (2026-12-29): NAWBO San Francisco Bay Area chapter (NAWBO-SFBA) says "For students or early-stage entrepreneurs" (`student`). Source: https://nawbo.org/membership
- **Note:** Career stages (2026-12-29): NAWBO San Francisco Bay Area chapter (NAWBO-SFBA) says "NAWBO seeks full participation in the organization by all business owners who support our mission to empower women entrepreneurs" (`founder`). Source: https://nawbo.org/about
- **Source:** https://nawbo.org/membership (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)
- **Source:** https://nawbo.org/about (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Techbridge Girls
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.techbridgegirls.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/techbridgegirls
  - https://www.instagram.com/techbridgegirls
  - https://www.twitter.com/techbridgegirls
  - https://www.linkedin.com/company/techbridge-girls/
  - https://www.youtube.com/channel/UCGiGb0ZXnHE8_CeahQhE1jQ
career_stages:
  - student
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.techbridgegirls.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): Techbridge Girls says "our work is specifically designed to reach those students who currently have the least access to opportunities in STEM" (`student`). Source: https://www.techbridgegirls.org/about-us/
- **Source:** https://www.techbridgegirls.org/about-us/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Silicon Valley Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://svwomenleaders.org/ (official-site, verified_by: assistant)
```yaml
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund' and 'View Receipt or Invoice'; terms not stated on the homepage; Members can notify Customer Services of cancellation at any time; cancellation takes effect at the end of the current subscription period."
  free_trial: not-stated
  expensable: receipts-only
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/womenleadersassociation
career_stages:
  - returner
```
- **Event backfill (2026-12-27):** Checked official public pages; added cost_terms.
- **Source:** https://svwomenleaders.org/subscriberagreement.html (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://svwomenleaders.org/questions.html (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: returner.
- **Note:** Career stages (2026-12-29): Silicon Valley Women Leaders Association says "Our career re-entry support, skill refresh programs and workshops teach South Bay returners to frame gaps as strengths" (`returner`). Source: https://svwomenleaders.org/schedule.html
- **Source:** https://svwomenleaders.org/schedule.html (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women in AI (San Francisco Luma calendar)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### CoCo Noir Labs
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### National Coalition of 100 Black Women — Oakland Bay Area Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### WiCyS Silicon Valley Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (direct request returned 404; page reader showed only a short description). No fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://www.wicyssiliconvalley.org/events
  - platform: Luma
    url: https://lu.ma/wicys_sv
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wicyssiliconvalley.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicyssiliconvalley.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### #LatinaGeeks — Silicon Valley Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinageeks.com/chapters/silicon-valley/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://latinageeks.com/events/
career_stages:
  - founder
```
- **Note:** Mentions the 2026 Latina Leaders in Tech: Essential Skills Cohort Program, without dates or size.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://latinageeks.com/chapters/silicon-valley/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): #LatinaGeeks — Silicon Valley Chapter says "networking events for Latina tech professionals and business owners." (`founder`). Source: https://latinageeks.com/about-us/
- **Source:** https://latinageeks.com/about-us/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### AI Snack Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://aisnackclub.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Yearly Membership"
    kind: dues-tier
    amount: 216
    period: year
    includes: "Shown with '20% off yearly' at $172.80/year; 14-day free trial; currency not stated"
    basis: claimed
  - name: "Monthly Membership"
    kind: dues-tier
    amount: 18
    period: month
    includes: "7-day free trial; currency not stated"
    basis: claimed
  - name: "I Can Expense This"
    kind: dues-tier
    amount: 500
    period: year
    includes: "For company Learning & Development budgets; 14-day free trial; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: stated
  refund_note: "Cancel anytime before the next billing cycle."
offer_schedules:
  - offer: "Weekly Bites live sessions (45-60 min)"
    schedule: {frequency: weekly, session_length: "45-60 min"}
  - offer: "Monthly Cohorts"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/aisnackclub
next_event:
  date: 2027-01-08
  url: https://luma.com/aisnack-308g
  title: "Monthly AI Ethics Round Table Discussion"
socials:
  - https://www.instagram.com/aisnackclub
  - https://aisnackbites.substack.com/
  - https://www.linkedin.com/company/aisnackclub/
  - https://aisnackclub.substack.com/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, cost_terms.
- **Source:** https://aisnackclub.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, cost_terms)
- **Source:** https://luma.com/aisnackclub (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://aisnackclub.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### WOMEN x AI (WxAI)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenxai.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Free membership"
    kind: dues-tier
    amount: 0
    period: year
    includes: "'Free membership for women shaping the future of AI'; period not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenxai.com/events
socials:
  - https://open.spotify.com/show/6z5zCQ3sfzRo8W1902Znhk
  - https://www.linkedin.com/company/women-x-ai/
  - https://www.instagram.com/women_x_ai
  - https://www.youtube.com/@WOMENxAI
  - https://www.pinterest.com/womenxai
  - https://x.com/Women_X_AI
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenxai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 6 social accounts.
- **Source:** https://www.womenxai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Women in Big Data (WiBD) — Bay Area chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womeninbigdata.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page describes a global mentoring program and 50 chapters; no Bay Area dated events captured.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.womeninbigdata.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Renaissance Women's Business Center (San Francisco SoMa)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rencenter.org/san-francisco-soma-wbc/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://rencenter.org/events/?ical=1
socials:
  - https://www.facebook.com/RenaissanceEntrepreneurshipCenter
  - https://www.twitter.com/RenCenter_
  - https://www.linkedin.com/company/renaissance-entrepreneurship-center/
  - https://www.instagram.com/rencenter
career_stages:
  - founder
```
- **Note:** Listed classes (Jan 12 and Feb 18, 2027) are upcoming, outside the 12-month window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://rencenter.org/san-francisco-soma-wbc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://rencenter.org/san-francisco-soma-wbc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Renaissance Women's Business Center (San Francisco SoMa) says "Our programs are open to all and are committed to welcoming entrepreneurs of every background, identity, and experience." (`founder`). Source: https://rencenter.org/san-francisco-soma-wbc/
- **Source:** https://rencenter.org/san-francisco-soma-wbc/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women's Networking Alliance (WNA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (robots.txt disallows all general agents: 'Disallow: /'). Not opened.
- **Event backfill (2026-12-27):** terms-skip (robots.txt disallows all general agents: 'Disallow: /'). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped because robots.txt disallows automated access. No socials added.
- **Career stages backfill (2026-12-29):** Skipped because of robots.txt. No career stages added.

### Self-eSTEM
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://selfestem.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
outcomes_claimed:
  - claim: "197 Innovators, 731 hours of programming (community's own claim)"
    kind: other
    as_of: 2026-12-25
    claimed_at: https://selfestem.org/
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/selfestem
  - https://www.linkedin.com/company/self-estem/
  - https://www.facebook.com/selfestemorg
  - https://www.twitter.com/selfestemorg
  - https://www.youtube.com/@selfestem
```
- **Note:** Page has an 'Apply To Join' link; what it applies to was not clear, so access is not recorded.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://selfestem.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Girls Inc. of the Island City
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.girlsincislandcity.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.girlsincislandcity.org/events
socials:
  - https://www.facebook.com/GirlsIncIslandCity
  - https://www.instagram.com/girlsinc.islandcity
  - https://www.linkedin.com/company/girls-inc.-of-the-island-city/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.girlsincislandcity.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.girlsincislandcity.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### ASIS International San Francisco Bay Area Chapter — Women in Security (WIS) Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Bay Area Women in Machine Learning & Data Science (Bay Area WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### EntrepreneuHER
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Business Women's Community (BWC) — Silicon Valley, Campbell Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women in Business & Tech – Silicon Valley
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Third Street Community Center — STEM for Latina Girls Initiative
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women Tech Council (WTC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womentechcouncil.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womentechcouncil.com/events/
socials:
  - https://www.facebook.com/WomenTechCouncil
  - https://www.twitter.com/womentechcncl
  - https://www.linkedin.com/company/women-tech-council/
  - https://www.youtube.com/user/WomenTechCncl
career_stages:
  - student
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Homepage lists programs including Girls in Tech Day and a Tech Innovator Series; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womentechcouncil.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://womentechcouncil.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student, executive, founder.
- **Note:** Career stages (2026-12-29): Women Tech Council (WTC) says "it brings together the innovators, executives, founders, educators, students, and community leaders shaping what’s next." (`student`, `executive`, `founder`). Source: https://womentechcouncil.com/
- **Source:** https://womentechcouncil.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### SheTech Explorer (Women Tech Council)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.shetechexplorer.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-03-02
  city: "Sandy"
  url: https://www.shetechexplorer.com/
  title: "Explorer Day"
socials:
  - https://www.facebook.com/shetechexplorer
career_stages:
  - student
```
- **Note:** Hands-on tech conference for high school girls; no date shown.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://www.shetechexplorer.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.shetechexplorer.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): SheTech Explorer (Women Tech Council) says "Free for all students" (`student`). Source: https://www.shetechexplorer.com/
- **Source:** https://www.shetechexplorer.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women's Business Center of Utah (WBCUtah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wbcutah.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/WBCUtah
  - https://www.instagram.com/wbcutah
  - https://www.linkedin.com/company/womens-business-center-utah/
career_stages:
  - founder
```
- **Note:** Homepage describes live in-person and virtual workshops. The '$0' figures on the page are impact counters (combined sales, funding accessed), not prices.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.wbcutah.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Women's Business Center of Utah (WBCUtah) says "makes it possible for women entrepreneurs to overcome barriers, gain confidence, and bring their ideas to life." (`founder`). Source: https://www.wbcutah.org/
- **Source:** https://www.wbcutah.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Code Adventure
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.codeadventure.net/ (official-site, verified_by: assistant; HTTP 404 status, page content returned)
```yaml
top_career_stage: student
price_tiers:
  - name: "June Camp 2026"
    kind: program-fee
    amount: 0
    period: one-time
    includes: "'Register — It's Free'; free summer coding camp for girls ages 13-18"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-24
      title: "June Camp 2026 (June 24-26, 2026, 9am-3pm)"
      url: https://www.codeadventure.net/
      city: "Lehi"
event_platforms:
  - platform: Zeffy
    url: https://www.zeffy.com/en-US/donation-form-v2/891e99c9-fdf2-40ac-8ed6-13068bf3098d
socials:
  - https://www.linkedin.com/company/code-adventure/
  - https://www.instagram.com/code.adventure
  - https://www.facebook.com/people/Code-Adventure/100090757657468
career_stages:
  - student
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.codeadventure.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.codeadventure.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; added career_stages: student.
- **Note:** Career stages (2026-12-29): Code Adventure says "Camp is free for every student." (`student`). Source: https://www.codeadventure.net/
- **Note:** Career stages (2026-12-29): Code Adventure also says "Inspiring the next generation of female coders through free, immersive coding camps for girls ages 13-18."; this audience wording (girls and school-age audiences) is recorded only as a note. Source: https://www.codeadventure.net/
- **Source:** https://www.codeadventure.net/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Latinas in Tech — Utah chapter (LiT UT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (page body held almost no text, by direct request and page reader). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### WiCyS Utah Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicysutah.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicysutah.org/general-5
  - platform: own-site
    url: https://www.wicysutah.org/projects-3
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wicysutah.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Utah Valley Chamber — Women's Business Network (WBN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thechamber.org/initiatives/womens-business-network/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://thechamber.org/resources/events/
next_event:
  date: 2027-04-13
  city: "Provo"
  url: https://thechamber.org/events/pillar-of-the-valley-2027/
  title: "Pillar of the Valley 2027"
```
- **Note:** Describes leadership events, workshops and members-only events; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://thechamber.org/initiatives/womens-business-network/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://thechamber.org/resources/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Ogden-Weber Chamber — Women in Business Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://members.ogdenweberchamber.com/events/calendar/
```
- **Note:** Shows a 2027 lunch schedule (January 26 onward), upcoming and outside the 12-month window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Women Who Go Utah
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Business in the City
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Utah County Women in Business (American Fork Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.americanforkchamber.org/women-in-business (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.americanforkchamber.org/calendar
career_stages:
  - senior
  - executive
  - founder
top_career_stage: executive
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.americanforkchamber.org/women-in-business (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: senior, executive, founder.
- **Note:** Career stages (2026-12-29): Utah County Women in Business (American Fork Chamber) says "an executive or manager developing your leadership skills" (`senior`, `executive`). Source: https://www.americanforkchamber.org/women-in-business
- **Note:** Career stages (2026-12-29): Utah County Women in Business (American Fork Chamber) says "Whether you are an entrepreneur building a new business" (`founder`). Source: https://www.americanforkchamber.org/women-in-business
- **Source:** https://www.americanforkchamber.org/women-in-business (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Cache Valley Women's Networking Group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Society of Women Engineers — Greater Salt Lake (GSL SWE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader said the site dropped the connection). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://gslswe.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.gslswe.org/ (unreachable: SSLError); http://gslswe.org/ (HTTP 409); http://www.gslswe.org/ (HTTP 409). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt HTTP 409). No career stages added.

### Wasatch Women's Business Alliance (WWBA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thewwba.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/e/the-gift-of-energy-medicine-tickets-43453130483
```
- **Note:** Latest dated meeting shown is March 6, 2025, before the 12-month window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://thewwba.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Davis Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://davischamberofcommerce.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chamber homepage; no Women in Business prices or dated events captured.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://davischamberofcommerce.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### The Point Chamber — North Utah County Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader returned 404). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.thepointchamber.com/women-in-business; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 404). No career stages added.

### The Point Chamber — Women's Business Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader returned 404). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.thepointchamber.com/womens-business-network; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (HTTP 404). No career stages added.

### Silicon Slopes Women in Leadership
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://community.siliconslopes.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.community.siliconslopes.com/ (unreachable: SSLError); http://community.siliconslopes.com/ (unreachable: ConnectionError); http://www.community.siliconslopes.com/ (unreachable: ConnectionError). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt ConnectionError). No career stages added.

### Women in Business Association (Logan)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Cache Valley Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://cachechamber.com/wib/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: http://business.cachechamber.com/events/calendar
career_stages:
  - returner
```
- **Note:** Mentions a WIB Inspired Series in March and April without a year.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://cachechamber.com/wib/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: returner.
- **Note:** Career stages (2026-12-29): Cache Valley Chamber — Women in Business says "for women returning to the workforce or to school following a career or academic break" (`returner`). Source: https://cachechamber.com/wib/
- **Source:** https://cachechamber.com/wib/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Murray Area Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://murraychamber.org/women-in-business/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Weekly Lunch & Learn"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Women Entrepreneurs LIFT
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women's Inspired Network (WIN Park City)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.winparkcity.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "WIN Monthly MeetUps (first Tuesday or Wednesday of every month, 5:45pm to 8pm)"
    schedule: {frequency: monthly, session_length: "5:45pm to 8pm"}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.winparkcity.com/winevents
socials:
  - https://www.instagram.com/winparkcity
  - https://www.facebook.com/womensinspirednetworkPC
```
- **Note:** Upcoming meetups listed for January to March (no year shown), outside the window or undated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.winparkcity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.winparkcity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Women in Management (Provo)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Duchesne County Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.duchesnechamber.org/women-in-business (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Quarterly meetings (February, May, August, November; 3rd Tuesday, 12:00 PM)"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.duchesnechamber.org/community-hub
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.duchesnechamber.org/women-in-business (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Duchesne County Chamber — Women in Business says "Whether you’re a business owner, professional, or simply looking to connect with other amazing women, you’re welcome here." (`founder`). Source: https://www.duchesnechamber.org/women-in-business
- **Source:** https://www.duchesnechamber.org/women-in-business (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Salt Lake Chamber — Business Women's Forum
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://slchamber.com/signature-programs/business-womens-forum/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Meeting"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://slchamber.com/events-programs/
next_event:
  date: 2027-01-26
  url: https://business.slchamber.com/events/details/business-women-s-forum-2026-from-buzzword-to-tool-how-women-business-leaders-are-actually-using-ai-15866?calendarMonth=2026-10-01
  title: "Generations of Generosity: How Giving Back Strengthens Businesses and Communities"
```
- **Note:** Page has a membership 'Application' link; whether joining is selective is not stated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://slchamber.com/signature-programs/business-womens-forum/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Wine Women & Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Women Entrepreneurs Realizing Opportunities for Capital (WeROC, Kinect Capital)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://kinectcapital.org/weroc/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://kinectcapital.org/events/?ical=1
career_stages:
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Describes a mentoring program ending in a pitch event; dated items shown are from September 2023, before the window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://kinectcapital.org/weroc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: executive, founder.
- **Note:** Career stages (2026-12-29): Women Entrepreneurs Realizing Opportunities for Capital (WeROC, Kinect Capital) says "mentoring program for women founders and CEOs to work on their capital raising pitch and strategic approach." (`executive`). Source: https://kinectcapital.org/weroc/
- **Note:** Career stages (2026-12-29): Women Entrepreneurs Realizing Opportunities for Capital (WeROC, Kinect Capital) says "Kinect Capital prioritizes its programs on empowering women and diverse founders with education" (`founder`). Source: https://kinectcapital.org/weroc/
- **Source:** https://kinectcapital.org/weroc/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Brazil-Utah Chamber — Women in Business (Women Entrepreneurs Board)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.brazilutahchamber.org/committees/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.brazilutahchamber.org/events
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.brazilutahchamber.org/committees/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Brazil-Utah Chamber — Women in Business (Women Entrepreneurs Board) says "Dedicated to supporting and empowering women entrepreneurs in the Brazilian business community through mentorship, networking, and specialized resources." (`founder`). Source: https://www.brazilutahchamber.org/committees/
- **Source:** https://www.brazilutahchamber.org/committees/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### International Women's Forum Utah (IWF Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://iwfutah.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://iwfutah.org/events
```
- **Note:** Page lists membership levels without prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://iwfutah.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Women Who Succeed
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenwhosucceed.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenwhosucceed.org/events/
socials:
  - https://www.instagram.com/wwsutah
career_stages:
  - student
  - executive
  - founder
```
- **Note:** Program for girls and young women; junior mentee application for 7th-10th graders.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenwhosucceed.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.womenwhosucceed.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: student, executive, founder.
- **Note:** Career stages (2026-12-29): Women Who Succeed says "If you are a female student in Utah ranging from 7th grade to a college senior" (`student`). Source: https://www.womenwhosucceed.org/
- **Note:** Career stages (2026-12-29): Women Who Succeed says "Our Women Who Succeed membership is comprised of CEOs, executives, entrepreneurs, philanthropists, filmmakers, artists, doctors, and community champions!" (`executive`, `founder`). Source: https://www.womenwhosucceed.org/mentee-program/
- **Note:** Career stages (2026-12-29): Existing top_career_stage (student) kept; the pages checked now also state executive.
- **Source:** https://www.womenwhosucceed.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://www.womenwhosucceed.org/mentee-program/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Womenpreneurs (Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenpreneursutah.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenpreneursutah.com/events
socials:
  - https://www.linkedin.com/company/womenpreneurs/
  - https://www.facebook.com/womenpreneursutah
  - https://www.instagram.com/womenpreneursutah
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenpreneursutah.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.womenpreneursutah.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Womenpreneurs (Utah) says "help women business owners access capital, community and support." (`founder`). Source: https://www.womenpreneursutah.com/
- **Source:** https://www.womenpreneursutah.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women's Leadership Institute (WLI Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.segoleadership.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/sego-leadership/
  - https://www.facebook.com/segoleadership
  - https://www.youtube.com/@womensleadershipinstitute9149
career_stages:
  - early-career
  - mid-career
  - senior
  - executive
  - returner
top_career_stage: executive
```
- **Note:** Leadership programs for women 'from emerging to the C-suite'.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.segoleadership.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: early-career, mid-career, senior, executive, returner.
- **Note:** Career stages (2026-12-29): Women's Leadership Institute (WLI Utah) says "Early in my career, building my foundation" (`early-career`). Source: https://www.segoleadership.org/programs/
- **Note:** Career stages (2026-12-29): Women's Leadership Institute (WLI Utah) says "Mid-career and ready to move up" (`mid-career`). Source: https://www.segoleadership.org/programs/
- **Note:** Career stages (2026-12-29): Women's Leadership Institute (WLI Utah) says "Senior leader with my eyes on the executive team" (`senior`). Source: https://www.segoleadership.org/programs/
- **Note:** Career stages (2026-12-29): Women's Leadership Institute (WLI Utah) says "Leadership programs designed for women at every level, from emerging to the C-suite." (`executive`). Source: https://www.segoleadership.org/
- **Note:** Career stages (2026-12-29): Women's Leadership Institute (WLI Utah) says "Returning to the workforce after a break" (`returner`). Source: https://www.segoleadership.org/programs/
- **Source:** https://www.segoleadership.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://www.segoleadership.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### South Valley Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.southvalleychamber.com/women-in-business/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.southvalleychamber.com/women-in-business/
  - platform: own-site
    url: https://business.southvalleychamber.com/events/calendar/?c=35
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.southvalleychamber.com/women-in-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### South Utah County Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Southern Utah Business Women Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Tech-Moms
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.tech-moms.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Tech-Moms cohort (nine-week course)"
    schedule: {frequency: cohort-based, session_length: "nine weeks"}
outcomes_claimed:
  - claim: "63% pursued additional education, 61% accepted a new position, 58% received a pay increase (as of Sept 2026 Annual Report; community's own claim)"
    kind: other
    as_of: 2026-12-25
    claimed_at: https://www.tech-moms.org/
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.tech-moms.org/events
socials:
  - https://www.facebook.com/techmomsorg
  - https://www.instagram.com/tech.moms
  - https://www.linkedin.com/company/tech-moms/
  - https://www.youtube.com/channel/UCniVkeAXmOmCG0KXzUj_Gag
career_stages:
  - career-changer
  - returner
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.tech-moms.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.tech-moms.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: career-changer, returner.
- **Note:** Career stages (2026-12-29): Tech-Moms says "Tech-Moms is dedicated to helping individuals transition into tech and achieve long-term success in their careers." (`career-changer`). Source: https://www.tech-moms.org/
- **Note:** Career stages (2026-12-29): Tech-Moms says "Get support for career re-entry with our 2-part online course" (`returner`). Source: https://www.tech-moms.org/tech-moms
- **Source:** https://www.tech-moms.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://www.tech-moms.org/tech-moms (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Utah Women in Tech (WIT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wit.irenes-ventures.com/ (official-site, verified_by: assistant; HTTP 404 status, page content returned)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wit.irenes-ventures.com/events
career_stages:
  - founder
  - returner
```
- **Note:** Page title reads 'WITT — Women in Tech Throughline, Utah'.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wit.irenes-ventures.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder, returner.
- **Note:** Career stages (2026-12-29): Utah Women in Tech (WIT) says "A local hub for women professionals, individual contributors, entrepreneurs" (`founder`). Source: https://wit.irenes-ventures.com/
- **Note:** Career stages (2026-12-29): Utah Women in Tech (WIT) says "returning to the workforce after a break" (`returner`). Source: https://wit.irenes-ventures.com/
- **Source:** https://wit.irenes-ventures.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Utah Women's Forum
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.utahwomensforum.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.utahwomensforum.org/events
```
- **Note:** Shows '2026-27 Member Nominations'; selection process not described.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.utahwomensforum.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Utah Women's Networking Group (UTWNG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: ReadTimeout) on https://www.utwng.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear. Used alternate address http://www.utwng.com/.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Tooele Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (direct request failed; page reader returned only the footer). No fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://business.tooelechamber.com/events/calendar/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.tooelechamber.com/women-in-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### ChamberWest — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.chamberwest.com/women-in-business-networking-and-events/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual events"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Facebook Events
    url: https://www.facebook.com/events/3178095069147718?active_tab=about
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.chamberwest.com/women-in-business-networking-and-events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): ChamberWest — Women in Business says "Through personalized business advising and educational programs, they support the success and sustainability of women-owned businesses across Utah." (`founder`). Source: https://www.chamberwest.com/women-in-business-networking-and-events/
- **Source:** https://www.chamberwest.com/women-in-business-networking-and-events/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### HER Collective Utah
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.hercollectiveut.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly networking"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.hercollectiveut.com/her-upcoming-events/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.hercollectiveut.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Salt Lake City Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://slcwomenleaders.org/ (official-site, verified_by: assistant)
```yaml
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund'; terms not stated on the homepage; Members can give notice of cancellation at any time; it takes effect at the end of the current subscription period."
  free_trial: not-stated
  expensable: not-stated
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/womenleadersassociation
career_stages:
  - founder
  - returner
```
- **Event backfill (2026-12-27):** Checked official public pages; added cost_terms.
- **Source:** https://slcwomenleaders.org/subscriberagreement.html (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://slcwomenleaders.org/questions.html (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder, returner.
- **Note:** Career stages (2026-12-29): Salt Lake City Women Leaders Association says "Professional-development and networking association for working women and women business owners" (`founder`). Source: https://slcwomenleaders.org/questions.html
- **Note:** Career stages (2026-12-29): Salt Lake City Women Leaders Association says "We provide career re-entry support" (`returner`). Source: https://slcwomenleaders.org/schedule.html
- **Source:** https://slcwomenleaders.org/questions.html (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://slcwomenleaders.org/schedule.html (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women's Executive Alliance (WEA, Utah Pacific Islander Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### AI, Her Way
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Utah SWENext
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Salt Lake City Women in Machine Learning and Data Science (SLC WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### WiCyS Western Washington Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/wicys-western-washington-affiliate-2/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
```
- **Note:** Page lists WiCyS-wide conferences; no affiliate-specific dated events captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.wicys.org/wicys-western-washington-affiliate-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicys.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Latinas in Tech — Seattle chapter (LiT Seattle)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinasintech.org/chapter/seattle (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter events are pointed to a Facebook group and LinkedIn page, which were not opened.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Women in Data Science Puget Sound (WiDS Puget Sound)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/widsps2026 (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "STANDARD TICKETS"
    kind: event-ticket
    amount: 125
    period: per-event
    includes: "Admission to the full day of talks and panels; currency not stated"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-05-08
      title: "Women in Data Science Puget Sound 2026 Conference"
      url: https://luma.com/widsps2026
      city: "Mercer Island"
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-SVvfg1pk03wBg1G
socials:
  - https://www.youtube.com/@diversityindatascience
  - https://www.linkedin.com/company/diversity-in-data-science/
```
- **Note:** Page says registration is closed and "Our events are open to all, regardless of gender."
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://luma.com/widsps2026 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/widsps2026 (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Seattle Women's Network (SWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.seattlewomensnetwork.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly gatherings"
    schedule: {frequency: monthly}
  - offer: "Signature galas and summits (flagship experiences)"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.seattlewomensnetwork.com/events
career_stages:
  - founder
```
- **Note:** No dated events or prices listed on the homepage. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.seattlewomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Seattle Women's Network (SWN) says "Annual flagship experiences, from the Diwali Glow-Up Gala to Momentum, our summit for female entrepreneurs." (`founder`). Source: https://www.seattlewomensnetwork.com/
- **Source:** https://www.seattlewomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### The SWELL (Seattle women entrepreneurs leading and lifting)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://swellincubator.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Thursday Drop-in"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Every Thursday, 9:30 to 11:30 AM, at SURF Incubator"
    basis: claimed
offer_schedules:
  - offer: "Thursday Drop-in"
    schedule: {frequency: weekly}
  - offer: "Rhythm Accelerator"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "Eight working weeks, Monday and Friday sessions by video"
      intake: "Applications by December 29, 2026; cohort starts Monday, January 11, 2027"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://swellincubator.com/events
  - platform: Luma
    url: https://luma.com/calendar/cal-TfOAX83yUAxlmUc
  - platform: Luma
    url: https://luma.com/theswell-7ty7
  - platform: Luma
    url: https://luma.com/theswell-3o1j
next_event:
  date: 2027-01-05
  city: "Seattle"
  url: https://luma.com/theswell-7ty7
  title: "Fundraising for the Rest of Us: Ask Me Anything"
socials:
  - https://www.instagram.com/swellincubator
  - https://www.linkedin.com/company/143002366/
  - https://www.facebook.com/1276163402249893
  - https://www.youtube.com/channel/UClm5Vs_B1X82jsnlCiiJc4g
career_stages:
  - founder
```
- **Note:** Membership tiers "Rise" and "Belong" are named, with no prices shown. The Women in Tech Regatta week, March 22 to 26, 2027, is outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://swellincubator.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://swellincubator.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://swellincubator.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): The SWELL (Seattle women entrepreneurs leading and lifting) says "A community for women founders in Seattle" (`founder`). Source: https://swellincubator.com/
- **Source:** https://swellincubator.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### TiE Seattle — TiE Women Entrepreneur's Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://seattle.tie.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://seattle.tie.org/events/
  - platform: own-site
    url: https://seattle.tie.org/past-events/
```
- **Note:** Homepage shows no prices, access terms or dated events for TiE Women. A footer line reads "only 59$," with no stated item, so it is not recorded as a price.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://seattle.tie.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### The CEO Society
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ceosocietyseattle.com/ (official-site, verified_by: assistant; HTTP 404 status, page content returned)
```yaml
offer_schedules:
  - offer: "Monthly networking and workshops (Seattle and Tacoma)"
    schedule: {frequency: monthly}
  - offer: "Monthly virtual coffee and coworking (first Friday of every month, Zoom)"
    schedule: {frequency: monthly}
  - offer: "Quarterly networking soirees"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://ceosocietyseattle.com/the-society-calendar
socials:
  - https://www.instagram.com/ceosocietyseattle
career_stages:
  - founder
```
- **Note:** Page says guests can "register as a guest for our next meeting"; no prices shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ceosocietyseattle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://ceosocietyseattle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): The CEO Society says "Seattle Women's Networking for Founders" (`founder`). Source: https://ceosocietyseattle.com/
- **Source:** https://ceosocietyseattle.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women in Cloud (WIC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenincloud.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Free digital network"
    kind: dues-tier
    amount: 0
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womenincloud.com/upcoming-events/
socials:
  - https://www.linkedin.com/company/women-in-cloud/
  - https://www.twitter.com/globalwic
  - https://www.facebook.com/womenincloud
career_stages:
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Confidence Circle membership is offered with no price shown. Summit and awards pages are named without dates on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://womenincloud.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://womenincloud.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: executive, founder.
- **Note:** Career stages (2026-12-29): Women in Cloud (WIC) says "Women In Cloud is a global network of 150,000 Women Tech Founders, Executives" (`executive`, `founder`). Source: https://womenincloud.com/
- **Source:** https://womenincloud.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Ada Developers Academy
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://adadevelopersacademy.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Cohort-based software developer training"
    kind: program-fee
    amount: 0
    includes: "Tuition-free, cohort-based coding school"
    basis: claimed
offer_schedules:
  - offer: "Cohort-based software developer training"
    schedule: {frequency: cohort-based}
outcomes_claimed:
  - claim: "1200+ graduates, 96% graduation rate, 201% average post-grad salary change (community's own claim)"
    kind: other
    as_of: 2026-12-25
    claimed_at: https://adadevelopersacademy.org/
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/adadevelopers
  - https://www.linkedin.com/company/3518909/
  - https://www.instagram.com/adadevacademy
  - https://x.com/adaacademy
career_stages:
  - student
top_career_stage: student
```
- **Note:** Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://adadevelopersacademy.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: student.
- **Note:** Career stages (2026-12-29): Ada Developers Academy says "For students" (`student`). Source: https://adadevelopersacademy.org/
- **Source:** https://adadevelopersacademy.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### STEM Like a Girl
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://stemlikeagirl.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Workshop"
    kind: program-fee
    amount: 30
    includes: "Shown on most workshop listings; currency not stated"
    basis: claimed
  - name: "3rd Annual Innovation Day at OMSI"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://stemlikeagirl.org/upcoming-events/
cost_terms:
  refund_note: "Request cancellation at least 14 days before the workshop for a full refund or transfer; no refunds within 14 days."
socials:
  - https://www.facebook.com/stemlikeagirl
  - https://www.instagram.com/stemlikeagirl_org
  - https://www.linkedin.com/company/stem-like-a-girl/
```
- **Note:** Audience is 3rd-5th grade girls with a parent or caregiver. Listed 2027 workshops (for example 4.18.27 and 4.25.27) are outside the events window. The Innovation Day listing shows both "5.23.27" and "Sunday, May 31st", so no date is recorded.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://stemlikeagirl.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://stemlikeagirl.org/faqs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://stemlikeagirl.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Washington Center for Women in Business (WCWB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wcwb.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "One-on-one business advising"
    kind: program-fee
    amount: 0
    includes: "No cost and no up-front commitment"
    basis: claimed
  - name: "Intro to Business course"
    kind: program-fee
    amount: 0
    includes: "Free self-paced course"
    basis: claimed
offer_schedules:
  - offer: "Recorded webinars"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wcwb.org/events/
socials:
  - https://www.instagram.com/wcwb_wa
  - https://www.facebook.com/WBCWash
  - https://www.linkedin.com/company/washingtoncenterforwomeninbusiness/
career_stages:
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Page says BEST is a paid course package with scholarships available; its price is not shown. Quick Startup: E-Commerce Accelerator is covered by a $2,500 scholarship for selected businesses (currency not stated).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wcwb.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.wcwb.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: executive, founder.
- **Note:** Career stages (2026-12-29): Washington Center for Women in Business (WCWB) says "Peer advisory for women presidents and CEOs" (`executive`). Source: https://www.wcwb.org/
- **Note:** Career stages (2026-12-29): Washington Center for Women in Business (WCWB) says "to empower entrepreneurs to succeed in business" (`founder`). Source: https://www.wcwb.org/
- **Source:** https://www.wcwb.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Ladies that UX — Seattle chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/seattle/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: open
  selective: not-applicable
offer_schedules:
  - offer: "Monthly book club"
    schedule: {frequency: monthly}
  - offer: "Mentorship program"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/ladiesthatuxsea
  - https://join.slack.com/t/ltuxseattle/shared_invite/zt-1g3zaoew6-kcnSJIt~B8hivU5zv_thgA
  - https://www.linkedin.com/company/ladies-that-ux-seattle/
  - https://www.youtube.com/@ladiesthatuxseattle
```
- **Note:** Page says "Our events are open to everyone." Upcoming events are pointed to a Meetup page, which was not opened.
- **Event backfill (2026-12-27):** Failed to load (ReadTimeout) on https://ladiesthatux.com/seattle/; no new fields filled.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ladiesthatux.com/seattle/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Official site could not be used (ReadTimeout). No career stages added.

### Hexagon UX — Seattle chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.hexagonux.com/seattle (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Chapter events"
    schedule: {frequency: quarterly}
  - offer: "Seattle Mentorship Program"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "3-month program"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/hexagonuxseattle
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.hexagonux.com/seattle (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Young Women Empowered (Y-WE) — Y-WE Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Washington Women's Business Center (Business Impact NW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### HERMVMT
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Seattle Women in Machine Learning and Data Science (Seattle WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Ladies in Seattle Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Bold Women In Business Redmond Networking
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### eWomenNetwork — Greater Seattle Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Seattle Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://seattlewomenleaders.org/ (official-site, verified_by: assistant; direct request failed, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/womenleadersassociation
career_stages:
  - founder
  - returner
```
- **Note:** Page is mostly daily news articles; no prices, access terms or dated community events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://seattlewomenleaders.org/questions.html (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder, returner.
- **Note:** Career stages (2026-12-29): Seattle Women Leaders Association says "Professional-development and networking association for working women and women business owners" (`founder`). Source: https://seattlewomenleaders.org/questions.html
- **Note:** Career stages (2026-12-29): Seattle Women Leaders Association says "We provide career re-entry support, skill refresh programs and workshops on framing gaps as strengths in resumes and interviews." (`returner`). Source: https://seattlewomenleaders.org/schedule.html
- **Source:** https://seattlewomenleaders.org/questions.html (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://seattlewomenleaders.org/schedule.html (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Bellevue Chamber — Women's Leadership Conference
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.bellevuechamber.org/news/equipped-to-rise-empowered-to-elevate-highlights-from-the-2026-womens-leadership-conference (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.bellevuechamber.org/events/
  - platform: own-site
    url: https://www.bellevuechamber.org/events/?CalendarView=1
cost_terms:
  refund_note: "Event registrations: email the chamber's events address at least 24 hours before the event to cancel for a refund or, for members, a credit."
```
- **Note:** Recap of the 2026 Women's Leadership Conference, posted February 26, 2026; the conference date itself is not stated ("On Tuesday"), so it is not counted.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.bellevuechamber.org/news/equipped-to-rise-empowered-to-elevate-highlights-from-the-2026-womens-leadership-conference (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.bellevuechamber.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.bellevuechamber.org/event-policy (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.
- **Note:** Career stages (2026-12-29): Bellevue Chamber — Women's Leadership Conference also says "Built for Rising Leaders"; this audience wording (rising leaders) is recorded only as a note. Source: https://www.bellevuechamber.org/newexecutives

### The Riveter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Female Founders Alliance
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### NEW Women's Business Center (NEW-WBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.new-wbc.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "Remote webinars and on-demand courses"
    kind: program-fee
    amount: 0
    includes: "Free remote webinars and registrations for on-demand courses for members"
    basis: claimed
offer_schedules:
  - offer: "On-demand courses"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Upcoming events listed are in January 2027, outside the events window. Testimonials ignored.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.new-wbc.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Official site could not be used (robots.txt HTTP 403). No career stages added.

### Seattle AWIS (Association for Women in Science, Seattle chapter)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://seattleawis.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly Events Series"
    kind: event-ticket
    amount: 0
    period: per-event
    basis: claimed
offer_schedules:
  - offer: "Monthly Events Series"
    schedule: {frequency: monthly}
  - offer: "Group Mentoring Program"
    program_structure:
      pairing: group
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://seattleawis.org/events/
  - platform: own-site
    url: https://seattleawis.org/past-events/
next_event:
  date: 2027-01-20
  city: "Seattle"
  url: https://seattleawis.org/event/alternative-careers-in-science-panel-discussion-with-science-professionals/
  title: "Alternative Careers in Science – Panel Discussion with Science Professionals"
socials:
  - https://www.facebook.com/SeattleAWIS
  - https://www.linkedin.com/company/28184903/
  - https://www.twitter.com/seattleawis
```
- **Note:** Page says the monthly events series is free and "Events are open to all!" Dated events are on a calendar that was not opened.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://seattleawis.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://seattleawis.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://seattleawis.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### AAUW Seattle Branch — Tech Trek
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://aauw-seattle.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-19
      title: "Holiday Meeting honoring our Tech Trek campers (register for free by Dec. 11)"
      url: https://aauw-seattle.org/calendar/filter-by/event/278/2026/12/19
event_platforms:
  - platform: own-site
    url: https://aauw-seattle.org/calendar
  - platform: Luma
    url: https://luma.com/user/equity
```
- **Note:** Advocacy Day with AAUW WA, January 25, 2027, is outside the events window. The December 19 date is shown without a year; the calendar link gives 2026.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://aauw-seattle.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/4pc1ael5 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Rooftop Global
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rooftop.global/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/rooftopglobal/
  - https://rooftopviews.substack.com/
```
- **Note:** Page describes local events, learning cohorts and founder and funder events, with no dates or prices. Event announcements go out on LinkedIn, which was not opened.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://rooftop.global/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Bloom Society (PNW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.bloomsocietypnw.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-09
      title: "Bloom Society Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/bloom-society-sisterhood-gathering-1
      city: "Ruston"
    - date: 2026-11-10
      title: "November Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/november-sisterhood-gathering
      city: "Tacoma"
    - date: 2026-12-08
      title: "December Sisterhood Gathering"
      url: https://www.bloomsocietypnw.com/event-details/december-sisterhood-gathering
      city: "Tacoma"
event_platforms:
  - platform: own-site
    url: https://www.bloomsocietypnw.com/events-1
socials:
  - https://www.instagram.com/bloomsocietypnw
  - https://www.facebook.com/bloomsocietypnw
```
- **Note:** A "Load More" control suggests more events may be listed.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.bloomsocietypnw.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.bloomsocietypnw.com/event-details/bloom-society-sisterhood-gathering-1 (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.bloomsocietypnw.com/event-details/november-sisterhood-gathering (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.bloomsocietypnw.com/event-details/december-sisterhood-gathering (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.bloomsocietypnw.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; no explicit career stage recorded.

### Eastside EntrepreneuHERs and SnoCo EntrepreneuHERs
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.entrepreneuhers.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly networking meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.entrepreneuhers.com/events
socials:
  - https://www.instagram.com/eastsideentrepreneuhers.com
career_stages:
  - founder
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.entrepreneuhers.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.entrepreneuhers.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Eastside EntrepreneuHERs and SnoCo EntrepreneuHERs says "Connecting women-owned businesses and female solopreneurs on Seattle's Eastside through networking, growth opportunities, and community support." (`founder`). Source: https://www.entrepreneuhers.com/
- **Source:** https://www.entrepreneuhers.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### WEbiz Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.webizcollective.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.webizcollective.com/events
next_event:
  date: 2027-01-06
  url: https://www.webizcollective.com/events/member-meetup-2027-t2abe
  title: "Monthly member meetup"
socials:
  - https://www.instagram.com/webizcollective
  - https://www.facebook.com/groups/1843960979120132
career_stages:
  - founder
```
- **Note:** Membership is offered with no price shown. Some events are reserved for members, with free and discounted access for members; others are open to the public.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.webizcollective.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.webizcollective.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.webizcollective.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 3 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): WEbiz Collective says "dynamic community for women entrepreneurs offering events, networking, and support in the Puget Sound and Eastside areas." (`founder`). Source: https://www.webizcollective.com/
- **Source:** https://www.webizcollective.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Sunbeam Seattle (Hack Club)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Key4Women (Washington Secretary of State)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Center for Women & Enterprise (CWE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://cweonline.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://cweonline.org/about-us/events
next_event:
  date: 2027-04-29
  url: https://cweonline.org/events/celebrating-women-who-lift-up-the-world-fundraiser-2026-2
  title: "Celebrating Women Who Lift Up the World Fundraiser 2027"
socials:
  - https://www.facebook.com/CenterforWomenandEnterprise
  - https://www.linkedin.com/company/center-for-women-&-enterprise/
  - https://www.youtube.com/user/CWETalk
  - https://www.instagram.com/cwetalk
  - https://www.twitter.com/CWEtalk
career_stages:
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Homepage lists "The Business Summit 2026" and the "Celebrating Women Who Lift Up the World 2027 Gala" without dates.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://cweonline.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://cweonline.org/about-us/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://cweonline.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: executive, founder.
- **Note:** Career stages (2026-12-29): Center for Women & Enterprise (CWE) says "As a community of entrepreneurs, corporate executives, and economic development thought leaders" (`executive`). Source: https://cweonline.org/
- **Note:** Career stages (2026-12-29): Center for Women & Enterprise (CWE) says "Join a supportive network of fellow rural and agricultural business owners." (`founder`). Source: https://cweonline.org/build-your-business/rural-programs
- **Source:** https://cweonline.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)
- **Source:** https://cweonline.org/build-your-business/rural-programs (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women Entrepreneurs Boston (WE BOS), City of Boston
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.boston.gov/departments/womens-advancement/women-entrepreneurs-boston (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.boston.gov/events
career_stages:
  - founder
```
- **Note:** Page lists "2026 WEBOS Summit Details" with session times but no summit date; "2026 Events" says there are no related events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.boston.gov/departments/womens-advancement/women-entrepreneurs-boston (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Women Entrepreneurs Boston (WE BOS), City of Boston says "Supporting Every Woman Entrepreneur's Journey At Women Entrepreneurs Boston (WE BOS), we believe in the power of inclusive entrepreneurship." (`founder`). Source: https://www.boston.gov/departments/womens-advancement/women-entrepreneurs-boston
- **Source:** https://www.boston.gov/departments/womens-advancement/women-entrepreneurs-boston (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Greater Boston Chamber of Commerce — Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bostonchamber.com/networks/womens-network/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://bostonchamber.com/event/calendar/
  - platform: own-site
    url: https://bostonchamber.com/event/calendar/?_upcoming=upcoming&_topic_filter=chamber-foundation
socials:
  - https://www.twitter.com/bosbizwomen
  - https://www.instagram.com/bosbizwomen
career_stages:
  - senior
  - executive
  - founder
top_career_stage: executive
```
- **Note:** Page describes Women's Network events and the annual Pinnacle Awards; the 2027 Pinnacle Awards Luncheon (January 29, 2027) is outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://bostonchamber.com/networks/womens-network/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://bostonchamber.com/networks/womens-network/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: senior, executive, founder.
- **Note:** Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "Join us for a transformative professional development experience where managers learn practical leadership tools from a CIA‑trained facilitator" (`senior`). Source: https://bostonchamber.com/networks/womens-network/
- **Note:** Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "networking program for highly talented senior executives from New England who have the interest and experience to be considered" (`executive`). Source: https://bostonchamber.com/networks/womens-network/
- **Note:** Career stages (2026-12-29): Greater Boston Chamber of Commerce — Women's Network says "We offer a variety of events for local businesses & entrepreneurs, including seminars, trainings, & networking opportunities." (`founder`). Source: https://bostonchamber.com/event/
- **Source:** https://bostonchamber.com/networks/womens-network/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)
- **Source:** https://bostonchamber.com/event/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Boston Business Women (BBW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bostonbusinesswomen.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
offer_schedules:
  - offer: "Weekly Business Support Sessions for Members"
    schedule: {frequency: weekly}
  - offer: "Quarterly Marketing Strategy Calls (VIP Only)"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - founder
```
- **Note:** Page claims "We host hundreds of events each year" (community's own claim); no dated events or prices shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://bostonbusinesswomen.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Boston Business Women (BBW) says "Boston Business Women cultivates growth for female entrepreneurs through networking, events, workshops, and our membership program." (`founder`). Source: https://bostonbusinesswomen.com/
- **Source:** https://bostonbusinesswomen.com/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### MassRobotics Women and Women in Robotics — Boston Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.massrobotics.org/women-in-robotics/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.massrobotics.org/events/
```
- **Note:** Page describes the Boston chapter and the high school girls Jumpstart Program; no dated chapter events or prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.massrobotics.org/women-in-robotics/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### MassRobotics Jumpstart Fellowship
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.massrobotics.org/stem/jumpstart-fellowship/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Jumpstart Fellowship"
    schedule: {frequency: annual}
    program_structure:
      duration: "January to May, weekly on Saturdays at the MassRobotics facility in Boston"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.massrobotics.org/events/
```
- **Note:** Audience is diverse Massachusetts high school girls. The program includes a paid summer internship; no fee is stated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.massrobotics.org/stem/jumpstart-fellowship/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Science Club for Girls (SCFG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.scienceclubforgirls.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Audience is girls and gender-expansive youth. No prices or dated events on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### WIB-Greater Boston (Women In Bio)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Greater-Boston.aspx (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-08
  url: https://engage.womeninbio.org/EventDetail?EventKey=NA010827
  title: "WIB-National: Power Connect – Exclusive Members-Only Speed Networking"
socials:
  - https://www.linkedin.com/showcase/wib-greater-boston/
career_stages:
  - student
  - executive
  - founder
top_career_stage: executive
```
- **Note:** "WIB-Greater Boston: Holiday Party 2026" is listed under latest news without a date. Upcoming events listed are in January and February 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Greater-Boston.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Greater-Boston.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; added career_stages: student, executive, founder.
- **Note:** Career stages (2026-12-29): WIB-Greater Boston (Women In Bio) says "Join our vibrant community of entrepreneurs, leaders, business development professionals, investors, scientists, students" (`student`). Source: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx?hkey=24765db6-ad32-4868-8725-0008074a4141
- **Note:** Career stages (2026-12-29): WIB-Greater Boston (Women In Bio) says "Executive Women In Bio (EWIB) is the life science community’s pre-eminent resource for executive women." (`executive`). Source: https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Greater-Boston.aspx
- **Note:** Career stages (2026-12-29): WIB-Greater Boston (Women In Bio) says "Join our vibrant community of entrepreneurs" (`founder`). Source: https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx?hkey=24765db6-ad32-4868-8725-0008074a4141
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Membership/Membership-Benefits.aspx?hkey=24765db6-ad32-4868-8725-0008074a4141 (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Greater-Boston.aspx (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### MASS AWIS (Association for Women in Science, Massachusetts chapter)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.massawis.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.massawis.org/events
socials:
  - https://www.instagram.com/mass_awis
  - https://www.facebook.com/MassachusettsAWIS
  - https://x.com/MASSAWIS
  - https://www.linkedin.com/company/massawis/
```
- **Note:** Homepage has an events calendar link; no dated events or prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.massawis.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.massawis.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Latinas in Tech — Boston chapter (LiT Boston)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinasintech.org/chapter/boston (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter says to follow LinkedIn and Instagram for upcoming events; those were not opened.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Women In Product — Boston chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/boston/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
career_stages:
  - mid-career
top_career_stage: mid-career
```
- **Note:** Chapter page points to the newsletter for upcoming events; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/boston/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: mid-career.
- **Note:** Career stages (2026-12-29): Women In Product — Boston chapter says "An 8-week leadership program for mid-career women in product" (`mid-career`). Source: https://womenpm.org/programs/
- **Source:** https://womenpm.org/programs/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages, top_career_stage)

### Cambridge Women's Commission — Women's Entrepreneurship Network (WEN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.cambridgema.gov/departments/womenscommission (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.cambridgema.gov/citycalendar
  - platform: own-site
    url: https://www.cambridgema.gov/Departments/womenscommission/Calendar?start=20261228
```
- **Note:** Page does not mention the Women's Entrepreneurship Network (WEN). It lists Cambridge Girls in Sports Night, a free event, with a day but no month or year visible, so it is not counted.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.cambridgema.gov/departments/womenscommission (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### Startup Boston — She Builds Boston
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.startupbos.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.startupbos.org/directory/events
next_event:
  date: 2027-01-11
  city: "Boston"
  url: https://luma.com/oaqdtmbe
  title: "Cofounder Matching: Meet Your Future Founding Team"
career_stages:
  - founder
```
- **Note:** Homepage does not mention She Builds Boston; it describes the annual Startup Boston Week conference without a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.startupbos.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/oaqdtmbe (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; added career_stages: founder.
- **Note:** Career stages (2026-12-29): Startup Boston — She Builds Boston says "resources to help founders and teams start and scale their companies." (`founder`). Source: https://www.startupbos.org/
- **Source:** https://www.startupbos.org/ (official-site, verified_by: assistant; checked 2026-12-29; supports: career_stages)

### Women X Foundation
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/dd29yl9o (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Boston AI Impact Summit 2026 session ticket"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free to attend; each themed session needs a separate free ticket"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-11
      title: "Boston AI Impact Summit 2026"
      url: https://luma.com/dd29yl9o
      city: "Boston"
event_platforms:
  - platform: Luma
    url: https://luma.com/dd29yl9o
socials:
  - https://www.instagram.com/womenx_official
  - https://www.linkedin.com/company/womenx-foundation/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://luma.com/dd29yl9o (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/dd29yl9o (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 1 official public page; no explicit career stage recorded.

### Girlstart
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlstart.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girlstart.org/news-events/event-calendar/
next_event:
  date: 2027-01-12
  url: https://girlstart.org/event/dallas-tx-stem-night-garcia-west-dallas-stem-school/
  title: "Dallas, TX: STEM Night @ Garcia West Dallas STEM School"
socials:
  - https://www.facebook.com/girlstart
  - https://www.twitter.com/girlstart
  - https://www.instagram.com/iheartgirlstart
  - https://www.youtube.com/channel/UCFI2SuwVcTNgqgHVXftkIhA
  - https://www.linkedin.com/company/girlstart/
```
- **Note:** Audience is girls in STEM. Amounts shown ($150, $100, $75, $50, monthly) are donation options, not prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://girlstart.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://girlstart.org/news-events/event-calendar/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://girlstart.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 4 official public pages; no explicit career stage recorded.

### SWE Boston (Society of Women Engineers, Boston section)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on SWE affiliate sites). Not opened.
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.
- **Career stages backfill (2026-12-29):** Skipped (swe.org). No career stages added.

### WiDS Cambridge
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.widscambridge.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-03-05
  city: "Cambridge"
  url: https://www.widscambridge.org/
  title: "WiDS Cambridge 2027"
socials:
  - https://www.twitter.com/CambridgeWids
  - https://www.instagram.com/wids.cam
  - https://www.linkedin.com/groups/12199876/
```
- **Note:** WiDS Cambridge 2027 is Friday, March 5, 2027, outside the events window. The 2026 conference date is not shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://www.widscambridge.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.widscambridge.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)
- **Career stages backfill (2026-12-29):** Checked 2 official public pages; no explicit career stage recorded.

### Boston Women in Machine Learning and Data Science (Boston WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Metro Boston Data Ladies
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.
- **Career stages backfill (2026-12-29):** Skipped (no official URL in the registry). No career stages added.

### Womenx Innovators
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Female Founders of Boston
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Cambridge Women Business Accelerator Meetup Group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Austin Women in Technology (AWT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://awtaustin.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://awtaustin.org/events
next_event:
  date: 2027-01-26
  city: "Austin"
  url: https://awtaustin.org/event-6969395
  title: "January Tactic Tuesday"
socials:
  - https://www.facebook.com/austinwomenintechnology
  - https://www.linkedin.com/company/austinwomenintechnology/
  - https://www.youtube.com/@austinwomenintechnology9862
  - https://www.instagram.com/atxwomenintech
```
- **Note:** Upcoming events listed are in January 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://awtaustin.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://awtaustin.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NAWBO Austin chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbo.org/events/category/chapter/austin (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly luncheon meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nawbo.org/events
next_event:
  date: 2027-01-05
  url: https://nawbo.org/event/ai-learning-lab-exploring-muse-ai-for-your-business-jan-2027/
  title: "AI Learning Lab: Exploring AI for Your Business (Jan 2027)"
```
- **Note:** The listed monthly luncheon is January 13, 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://nawbo.org/events/category/chapter/austin (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://nawbo.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### She Means Business (Foundation for Better Business, Austin)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.austinchamber.com/events/she-means-business-conference-building-a-buzzworthy-business (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-03-06
      title: "She Means Business conference: Building a Buzzworthy Business (members-only)"
      url: https://www.austinchamber.com/events/she-means-business-conference-building-a-buzzworthy-business
event_platforms:
  - platform: own-site
    url: https://www.austinchamber.com/events
```
- **Note:** Described as a yearlong leadership and entrepreneurship community, with up to 125 women leaders in 2026. Membership is "affordably priced"; no amount shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.austinchamber.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Austin Women in Tech Impactors Network (WGU)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.austinchamber.com/events/austin-women-in-tech-impactors-network-meeting-fireside-chat (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Network meeting"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Free Event | Lunch Provided'"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-04-09
      title: "Austin Women in Tech Impactors Network meeting (fireside chat)"
      url: https://www.austinchamber.com/events/austin-women-in-tech-impactors-network-meeting-fireside-chat
      city: "Austin"
event_platforms:
  - platform: own-site
    url: https://www.austinchamber.com/events
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.austinchamber.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.austinchamber.com/events/austin-women-in-tech-impactors-network-meeting-fireside-chat (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Luminary
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.weareluminary.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: open
  selective: not-applicable
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.weareluminary.com/events
  - platform: Tickettailor
    url: https://www.tickettailor.com/events/luminary
socials:
  - https://www.facebook.com/weareluminary
  - https://www.linkedin.com/company/weareluminary/
  - https://www.instagram.com/weareluminary
  - https://www.youtube.com/@weareluminary
```
- **Note:** Page says "There's no application, no gatekeeping" and "No Applications". Memberships are offered with no prices shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.weareluminary.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.weareluminary.com/faq (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.weareluminary.com/home (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Austin Women in Machine Learning & Data Science (Austin WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women in Data Science and AI – ATX
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WiCyS Austin
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women in AI + Security + Data Governance (Austin)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women In Product — Austin chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/austin/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page gives a welcome and chapter leads only; no prices, access terms or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/austin/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Georgetown Chamber — Women in Business Alliance (Georgetown, Texas)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672 (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
offer_schedules:
  - offer: "Women in Business Alliance meeting (second Thursday of each month)"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-10
      title: "Women In Business Alliance - Dec 10, 2026"
      url: https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672
```
- **Note:** Page calls it "an exclusive, members-only program" for Chamber members. Fees/Admission gives no amount; attendees were asked to bring a wrapped gift valued at $25 for the gift exchange (currency not stated).
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.georgetownchamber.org/events/details/wib-women-in-business-alliance-9672; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Texas Girls Collaborative Project
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.txgcp.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/txgcp/
  - https://www.facebook.com/TxGCP
  - https://www.instagram.com/txgcp
  - https://bsky.app/profile/txgcp.bsky.social
```
- **Note:** Page says TxGCP "has been on a temporary hiatus. Activities will return in 2027." Audience is educators and advocates for women and girls in STEM.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.txgcp.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Round Rock Womens Networking Group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Austin Women Software Engineers
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Colorado Women's Chamber of Commerce (CWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://cwcc.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly peer groups"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://cwcc.org/events-programs/
  - platform: own-site
    url: https://members.cwcc.org/events
socials:
  - https://www.facebook.com/ColoradoWomensChamber
  - https://www.twitter.com/cowomenschamber
  - https://www.linkedin.com/company/colorado-women's-chamber-of-commerce/
  - https://www.youtube.com/user/CWCC1624
```
- **Note:** Membership levels mention discounted pricing on programs and networking events; no amounts shown. Dated items on the homepage are news posts.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://cwcc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://cwcc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Colorado Business Women (CBW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.coloradobizwomen.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly luncheon events in Denver"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.coloradobizwomen.com/resource_redirect/landing_pages/2152038635
socials:
  - https://www.facebook.com/groups/coloradobusinesswomen
  - https://www.instagram.com/coloradobizwomen
  - https://www.linkedin.com/company/coloradobusinesswomen-cbw/
```
- **Note:** Page shows "Join Our Free Trial" with no terms. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.coloradobizwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.coloradobizwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Mi Casa Women's Business Center (Mi Casa Resource Center)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://micasaresourcecenter.org/business-pathways/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://micasaresourcecenter.org/calendar
socials:
  - https://www.facebook.com/MiCasaResourceCenter
  - https://www.instagram.com/micasaresourcecenter
  - https://www.linkedin.com/school/mi-casa-resource-center/
  - https://www.twitter.com/micasacolorado
  - https://www.youtube.com/channel/UC-dXP0lSSo-K3jDeyy3NpUw
```
- **Note:** Amounts shown are funding figures, not prices. No dated events on the page. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://micasaresourcecenter.org/business-pathways/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://micasaresourcecenter.org/business-pathways/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girls Inc. of Metro Denver — Eureka!
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlsincdenver.org/eureka (official-site, verified_by: assistant)
```yaml
top_career_stage: student
access:
  join_route: application
offer_schedules:
  - offer: "Eureka! program"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "Intensive five-year STEM program for girls ages 12-18"
  - offer: "Monthly Teen-Saturday activities (school year)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/girlsincdenver
```
- **Note:** Page says girls "are eligible to apply to join Eureka!" through an interest form, and programming is "for low to no cost"; no amount shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://girlsincdenver.org/eureka (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### South Metro Denver Chamber — Women in Business Program
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.bestchamber.com/women-in-business.html (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Morning Momentum (monthly)"
    schedule: {frequency: monthly}
  - offer: "Convo & Cocktails (monthly)"
    schedule: {frequency: monthly}
  - offer: "Annual Women in Business Conference (September)"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.bestchamber.com/smdcevents.html
  - platform: own-site
    url: https://web.bestchamber.com/events?oe=true
```
- **Note:** Page says "MEN ARE ALWAYS INVITED!" The annual conference is a ticketed event; no price shown. No dated events listed.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.bestchamber.com/women-in-business.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Boulder Chamber — Business Women's Leadership Group (BWLG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
price_tiers:
  - name: "BWLG Women's Night of Connection, members"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free for members"
    basis: claimed
  - name: "BWLG Women's Night of Connection, non-members"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Vendor table"
    kind: add-on
    amount: 250
    period: per-event
    includes: "2 attendee tickets included; currency not stated"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "BWLG Women's Night of Connection 2026"
      url: https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website
```
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.boulderchamber.com/events-calendar/Details/bwlg-women-s-night-of-connection-1573136?sourceTypeId=Website; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Women R.I.S.E. (Women Rising In Success & Entrepreneurship)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenrise.co/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly mingle"
    schedule: {frequency: monthly}
  - offer: "Weekly coworking hour"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenrise.co/events
socials:
  - https://www.instagram.com/women.r.i.s.e
  - https://www.facebook.com/groups/1775947259504512
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenrise.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.womenrise.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women In Product — Denver chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/denver/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter for upcoming events; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/denver/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Colorado Technology Association — Women in Technology (WIT-CO) and the WIT Conference
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://coloradotechnology.org/wit-conference/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-09
      title: "2026 WIT Conference"
      url: https://coloradotechnology.org/wit-conference/
      city: "Denver"
event_platforms:
  - platform: own-site
    url: https://members.coloradotechnology.org/eventscalendar
```
- **Note:** Registration is closed. The ticket prices section describes the 2021 conference and shows no 2026 prices, so no price is recorded.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://coloradotechnology.org/wit-conference/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.

### SCORE Denver & WY — Women's Networking Group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.score.org/co/denver-wy/denver-wy-scores-womens-networking-group/ (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
offer_schedules:
  - offer: "Women's Networking Group quarterly meeting"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page says a sponsor is hosting the 2026 quarterly events and providing food and beverages; no price stated. Testimonials ignored.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://www.score.org/co/denver-wy/denver-wy-scores-womens-networking-group/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Denver Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://denverwomenleaders.org/schedule.html (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Professional Membership"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Sale price; 'Price returns to $399/year'; currency not stated"
    basis: claimed
  - name: "Featured Membership"
    kind: dues-tier
    amount: 495
    period: year
    includes: "Currency not stated"
    basis: claimed
  - name: "Events-Only"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Events only (12 monthly sessions); currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly Women Rising and HerWealth sessions"
    schedule: {frequency: monthly}
  - offer: "Weekly Success Clinics"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
cost_terms:
  refund_note: "Members can give notice of cancellation at any time; it takes effect at the end of the current subscription period."
```
- **Note:** Page says "You will LOVE It or Your Money Back"; no refund window stated. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added cost_terms.
- **Source:** https://denverwomenleaders.org/subscriberagreement.html (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Latinas in Tech — Denver chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/zufxausw (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-lWU0EB8iqJjyIrc
next_event:
  date: 2026-12-31
  city: "Denver"
  url: https://luma.com/3yse5c9l
  title: "Fever Dream: NYE at Urban Cowboy"
socials:
  - https://www.instagram.com/latinasintechdenver
  - https://www.tiktok.com/@latinasintechdenver
  - https://www.linkedin.com/company/latinas-in-tech-denver/
```
- **Note:** The listed event, "Celebración de la Mujer", is dated Wednesday, March 27 (page text says 2024; event data gives 2024-03-28 UTC), outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://luma.com/zufxausw (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/denver?k=p (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/zufxausw (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in AI Colorado
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women&TECH Colorado
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women in Tech Colorado
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women in Big Data — Denver chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Girl Develop It Boulder/Denver
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### LIFT – Women of CSA Colorado
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WITI Denver
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Carolina Women+ in Tech — Raleigh chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://carolinawomenintech.org/raleigh-women-in-tech-carolina-women-in-tech-raleigh/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page mentions membership options and lists the leadership team; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://carolinawomenintech.org/raleigh-women-in-tech-carolina-women-in-tech-raleigh/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women's Business Center of North Carolina (WBCNC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://theinstitutenc.org/cepe/wbcnc (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://theinstitutenc.org/calendar/
```
- **Note:** Upcoming events are listed in a client portal, which was not opened. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://theinstitutenc.org/cepe/wbcnc (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women In Networking (WIN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://win-nc.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.youtube.com/channel/UCNLXcjScdHDg-NMI2B941rA
  - https://www.facebook.com/WINNetworking
  - https://www.linkedin.com/company/women-in-networking/
```
- **Note:** Page lists chapters and says visitors can attend a meeting; no prices or dated events shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://win-nc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Durham Women in Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### NC Women in Machine Learning and Data Science
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women In Bio — RTP chapter (WIB-RTP)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026 (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Holiday Celebration, members"
    kind: event-ticket
    amount: 30
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Holiday Celebration, non-members"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-10
      title: "WIB-RTP: Holiday Celebration"
      url: https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026
      city: "Holly Springs"
```
- **Note:** Page links a refund policy; its terms were not read.
- **Event backfill (2026-12-27):** Checked official public pages; added event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Events/Event_Display.aspx?EventKey=RT121026 (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Chapel Hill-Carrboro Chamber — Women's Networking
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.carolinachamber.org/women-networking-events/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women's networking events (quarterly: two evening seminars and socials, two workday luncheons each year)"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.carolinachamber.org/chamber-hosted-events-calendar
  - platform: own-site
    url: https://business.carolinachamber.org/calendar/
```
- **Note:** The 2026 series lists Wednesday, March 18, Wednesday, May 13, a summer seminar and social, and a November 2026 luncheon, but no individual event links or full dates for all, so none are counted.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.carolinachamber.org/women-networking-events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Chapel Hill-Carrboro Women CONNECT
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### 100 Women Who Give a Hoot
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Cary Chamber of Commerce — Business of Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Triangle Women in STEM (TriWiSTEM)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### FoundHER & FundHER
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/6q91k5l2 (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "February FoundHER and FundHER Lunch ticket"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "Currency not stated"
    basis: claimed
access:
  join_route: application
offer_schedules:
  - offer: "Monthly founder lunches"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/6q91k5l2
next_event:
  date: 2027-01-13
  city: "Los Angeles"
  url: https://luma.com/cvl624hl
  title: "Reset, Refocus & Rise Los Angeles FoundHER & FundHER Lunch"
socials:
  - https://www.instagram.com/foundherandfundher
  - https://www.youtube.com/@FoundHERFundHER
  - https://www.tiktok.com/@foundherandfundher
```
- **Note:** Registration says "Approval Required" and "Your registration is subject to host approval." The listed lunch is in February 2027, outside the events window. Events are "intentionally limited in size"; no capacity number shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://luma.com/6q91k5l2 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/femalefounderandfunder?k=c (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/6q91k5l2 (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### PACE Women's Business Center (Los Angeles)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://pacelabdc.org/pacewbc/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://pacelabdc.org/community-events/
  - platform: own-site
    url: https://pacelabdc.org/calendar/
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/pace-womens-business-center-12158612658
socials:
  - https://www.facebook.com/PACELABusiness
  - https://www.twitter.com/PACELABUSINESS
  - https://www.instagram.com/pacebusinessdevelopmentcenter
```
- **Note:** Amounts shown are program funding figures, not prices. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://pacelabdc.org/pacewbc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://pacelabdc.org/contact/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NEW Women's Business Center (New Economics for Women)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.new-wbc.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "Remote webinars and on-demand courses"
    kind: program-fee
    amount: 0
    includes: "Free remote webinars and registrations for on-demand courses for members"
    basis: claimed
offer_schedules:
  - offer: "On-demand courses"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Same site as the earlier row "NEW Women's Business Center (NEW-WBC)". Upcoming events listed are in January 2027, outside the events window.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.new-wbc.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### API SBC Women's Business Center
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.apisbp.org/about-us (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.apisbp.org/events
socials:
  - https://www.facebook.com/APISBP
  - https://www.twitter.com/apisbp
```
- **Note:** Page describes Women's Business Center services in 11 languages; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.apisbp.org/about-us (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.apisbp.org/about-us (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### California Women's Business Centers Network (CA WBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://californiawbc.org/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
price_tiers:
  - name: "Women's Business Center services"
    kind: program-fee
    amount: 0
    includes: "'21 centers · No-cost services'; no-cost business advising and training"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** California Women's Economic Summit 2027 (May 20-21, 2027) and listed January 2027 events are outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Vermont Slauson Women's Business Center
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Pasadena Women's Business Center
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### SWE Los Angeles (Society of Women Engineers, Los Angeles section)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on SWE affiliate sites). Not opened.
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.

### LA Women in Tech (a Lean In Circle)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag: Lean In / leanin.org bans automated access). Not opened.
- **Event backfill (2026-12-27):** terms-skip (leanin.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (leanin.org). Site not opened.

### YWCA Glendale & Pasadena — TechGYRLS
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ywcagp.org/techgyrls (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://ywcagp.org/events
```
- **Note:** Audience is girls, with coding and robotics camps tailored toward girls in grades 3-8. Registering students for the 2026-2027 school year and the Winter 2026 semester; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ywcagp.org/techgyrls (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Chicagoland Chamber of Commerce — Women's Business Council
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.chicagolandchamber.org/womens-business-council/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.chicagolandchamber.org/events/
```
- **Note:** Page describes networking and mentorship programs; no prices or dated council events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.chicagolandchamber.org/womens-business-council/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### FemCity — Chicago chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://femcity.com/chicago (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Local Membership"
    kind: dues-tier
    amount: 15.99
    currency: USD
    period: month
    includes: "Free 30-day trial, then $15.99/month USD; events included"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
  refund_note: "Cancel in the FemCity account at least 72 hours before renewal."
offer_schedules:
  - offer: "Monthly chapter events"
    schedule: {frequency: monthly}
  - offer: "Online programming (every Monday)"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://femcity.com/events-1
  - platform: own-site
    url: https://femcity.com/chicago
socials:
  - https://www.facebook.com/groups/femcitychicago
```
- **Note:** Trial can be cancelled from the dashboard at least 72 hours before it ends. No dated events listed.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://femcity.com/chicago (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://femcity.com/online-memberships (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://femcity.com/chicago (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girls Set Go
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlssetgo.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Tech Bootcamp"
    schedule: {frequency: cohort-based}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Audience is girls in grades 7-12. Fall 2026 Tech Bootcamp announced without dates. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### WiDS Chicago
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://widschicago.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Event ticket"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Ticket Cost: Free!'"
    basis: claimed
offer_schedules:
  - offer: "Annual in-person event"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-27
      title: "WiDS Chicago event (October 27, 2026)"
      url: https://widschicago.org/
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/women-in-data-science-chicago-18485710470
socials:
  - https://www.linkedin.com/groups/14649018/
  - https://www.instagram.com/widschicago
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://widschicago.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://widschicago.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Built: Innovators in Tech & AI
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Meetup bans automated access). Not opened.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/women-ai-innovation/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/women-ai-innovation/ (event-listing, verified_by: none; checked 2026-12-25; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### Women's Business Development Center (WBDC), Chicago
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader returned 307). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.wbdc.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women in Technology (WIT), Atlanta
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.mywit.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 0
    includes: "'No membership fees required.'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://mywit.org/events/
socials:
  - https://www.facebook.com/WIT.GA
  - https://www.instagram.com/witatl
```
- **Note:** Listed forum is January 20, 2027, outside the events window. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.mywit.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://mywit.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Atlanta Women in AI
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.atlantawomeninai.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly meeting admission"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly meetings (Alpharetta)"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-12
      title: "The Rise of the AI-Enabled Facilitator (next meeting)"
      url: https://www.atlantawomeninai.com/
event_platforms:
  - platform: TicketSpice
    url: https://beckyberrycoach.ticketspice.com/atlanta-women-in-ai-november-12-2026-meeting
socials:
  - https://www.linkedin.com/company/atlanta-women-in-ai/
```
- **Note:** Amounts $25, $50 and $100 are donation options, not prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.atlantawomeninai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://atlantawomeninai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ACE Women's Business Center Atlanta
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://aceloans.org/wbc-atlanta/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  capacity: 30
offer_schedules:
  - offer: "Monthly Coffee Power Hour"
    schedule: {frequency: monthly}
  - offer: "On-demand webinars"
    schedule: {frequency: on-demand}
  - offer: "Women-Owned Small Business Cohort Series"
    schedule: {frequency: annual}
  - offer: "ACE Annual Speed Coaching"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://aceloans.org/wbc-atlanta/
socials:
  - https://www.facebook.com/ACEWBCATL
  - https://www.instagram.com/acewbc
```
- **Note:** Launch HER: From Vision to LLC: selected participants get guidance "at no cost"; "Space is limited to 30 participants." Listed events are in January 2027, outside the events window. A "Bi-Annual" series is named; its meaning (twice a year or every two years) is not stated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://aceloans.org/wbc-atlanta/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://aceloans.org/wbc-atlanta/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Cobb Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://cobbwomen.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Networking meeting ticket"
    kind: event-ticket
    amount: 18
    period: per-event
    includes: "Marietta, Smyrna, Roswell and Austell networking; currency not stated"
    basis: claimed
  - name: "Growth Group - Online Networking ticket"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Content Creation Day ticket"
    kind: event-ticket
    amount: 97
    period: per-event
    includes: "Currency not stated"
    basis: claimed
access:
  waitlist: sometimes
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://cobbwomen.com/all-events/
next_event:
  date: 2027-01-11
  city: "Marietta"
  url: https://cobbwomen.com/event/marietta-2027-01/
  title: "Marietta Networking"
cost_terms:
  refund_note: "Meeting cancellations requested 48 hours ahead receive a credit valid for 180 days; send the cancellation request to the organization. No refunds less than 2 days before the meeting."
socials:
  - https://www.facebook.com/groups/cobbwomen
  - https://www.facebook.com/groups/406252262049548
  - https://www.instagram.com/cobbwomen
```
- **Note:** Listed events are in January 2027, outside the events window. Insider members get a meeting discount and priority registration; non-members register from the 1st of the month. Page says "Occasionally, we do fill up and have to start a waitlist."
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, cost_terms.
- **Source:** https://cobbwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event, cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://cobbwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ATL Femtech Salon
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/ATLFemtechSalon (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "ATL Femtech Salon ticket"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/ATLFemtechSalon
```
- **Note:** The listed event is a past event dated 2022-12-08, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://luma.com/ATLFemtechSalon (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in Technology (WIT), DC area
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenintechnology.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/11190298/
  - https://www.youtube.com/channel/UCyrSZ8ZHdmwjNSKChdkgTXA
  - https://www.facebook.com/WITWomenDC
  - https://www.twitter.com/WITWomen
  - https://www.instagram.com/wit_washington_dc
```
- **Note:** Listed Mentor Protege session is January 12, 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.womenintechnology.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### STEM for Her
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.stemforher.org/programs (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/STEMforHer
  - https://www.twitter.com/stemforher
  - https://www.instagram.com/stemforher
  - https://www.linkedin.com/company/stem-for-her/
  - https://www.youtube.com/@stemforher
```
- **Note:** Audience is girls and young women in STEM. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.stemforher.org/programs (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Agora Initiative
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/r32bv71i (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Agora Spring Showcase 2026 ticket"
    kind: event-ticket
    amount: 300
    period: per-event
    includes: "Currency not stated"
    basis: claimed
access:
  join_route: application
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-05-13
      title: "Agora Spring Showcase 2026"
      url: https://luma.com/r32bv71i
      city: "Washington, DC"
event_platforms:
  - platform: Luma
    url: https://luma.com/r32bv71i
next_event:
  date: 2026-12-29
  city: "Washington, DC"
  url: https://luma.com/reading-4pam
  title: "WRITING RHYTHMS DC PARTY"
```
- **Note:** Registration shows "Request to Join".
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://luma.com/r32bv71i (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://luma.com/dc?k=p (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### FemCity — Washington, DC chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://femcity.com/washington-dc (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Local Membership"
    kind: dues-tier
    amount: 15.99
    currency: USD
    period: month
    includes: "Free 30-day trial, then $15.99/month USD"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
  refund_note: "Cancel in the FemCity account at least 72 hours before renewal."
offer_schedules:
  - offer: "Monthly chapter events"
    schedule: {frequency: monthly}
  - offer: "Virtual programming (Mondays)"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://femcity.com/events-1
```
- **Note:** Page says chapter events are designed for members. Trial can be cancelled at least 72 hours before it ends.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://femcity.com/washington-dc (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://femcity.com/online-memberships (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women and Gender eXpansive Coders DC (WGXC DC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Meetup bans automated access). Not opened.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/women-and-gender-expansive-coders-dc-wgxc-dc/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/women-and-gender-expansive-coders-dc-wgxc-dc/ (event-listing, verified_by: none; checked 2026-12-25; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### WiCyS Los Angeles Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/organizer/wicys-los-angeles/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
socials:
  - https://www.facebook.com/wicys
  - https://www.twitter.com/WiCySorg
  - https://www.instagram.com/wicysorg
  - https://www.linkedin.com/company/women-in-cybersecurity-wicys/
```
- **Note:** Page lists WiCyS-wide conferences; no affiliate-specific dated events or prices captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.wicys.org/organizer/wicys-los-angeles/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicys.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.wicys.org/organizer/wicys-los-angeles/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### #LatinaGeeks — Los Angeles Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinageeks.com/chapters/los-angeles/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-06-04
      title: "Unlocking Your Digital Assistant | Simple Tools for Work & Everyday Life"
      url: https://latinageeks.com/event/unlocking-your-digital-assistant-for-work-and-life/?event_date=2026-06-04
    - date: 2026-07-10
      title: "2026 #LatinaGeeks Day Celebration: Los Angeles"
      url: https://latinageeks.com/event/2026-latinageeks-day-celebration-los-angeles/?event_date=2026-07-10
      city: "Pomona"
    - date: 2026-12-16
      title: "Money Moves 2027: Own Your Worth, Build Your Wealth"
      url: https://latinageeks.com/event/money-moves-2027-financial-empowerment/?event_date=2026-12-16
event_platforms:
  - platform: own-site
    url: https://latinageeks.com/events/
```
- **Note:** January 2027 events are outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://latinageeks.com/chapters/los-angeles/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://latinageeks.com/event/2026-latinageeks-day-celebration-los-angeles/?event_date=2026-07-10 (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Latinas in Tech — Los Angeles chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinasintech.org/chapter/los-angeles (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page describes past events at host companies; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### No Code Girl
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/t8h0130t (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-20
      title: "No Code Girl: November Coworking Session (IRL)"
      url: https://luma.com/t8h0130t
      city: "Santa Monica"
event_platforms:
  - platform: Luma
    url: https://luma.com/t8h0130t
next_event:
  date: 2027-01-09
  city: "Santa Monica"
  url: https://luma.com/mfjh2irx
  title: "No Code Girl: Sunset & Vision Set (Plan Your 2027)"
socials:
  - https://www.instagram.com/nocodegirl
```
- **Note:** Registration shows "Request to Join". No ticket price shown. Describes itself as a community for girls building with AI.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city.
- **Source:** https://luma.com/t8h0130t (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://luma.com/nocodegirl?k=c (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/t8h0130t (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### Black Women's Network (BWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://blackwomensnetwork.net/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly meetup ticket (December 12, 2026 holiday brunch)"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "Brunch, entertainment, shopping, raffle; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly meet-up (second Saturday)"
    schedule: {frequency: monthly}
  - offer: "Annual Networking Forum (4th Saturday in October)"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-12
      title: "BWN's Sparkle Sis Holiday Brunch & Bazaar (monthly meetup)"
      url: https://blackwomensnetwork.net/
      city: "Inglewood"
event_platforms:
  - platform: own-site
    url: https://blackwomensnetwork.net/calendar
socials:
  - https://www.instagram.com/blackwomensnetwork
  - https://www.facebook.com/blackwomensnetwork
  - https://www.youtube.com/@blackwomensnetwork4477
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://blackwomensnetwork.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://blackwomensnetwork.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Society of Cyberjutsu — SoCal Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WiCyS Chicago Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/wicys-chicago-affiliate/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wicys.org/events/
next_event:
  date: 2027-01-07
  url: https://www.wicys.org/event/webinar-reskilling-cybersecurity-roles-and-teams-in-the-ai-era/
  title: "Webinar | Reskilling Cybersecurity Roles and Teams in the AI Era"
socials:
  - https://www.linkedin.com/company/women-in-cybersecurity-wicys-chicago/
```
- **Note:** Page lists WiCyS-wide conferences; no affiliate-specific dated events or prices captured.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.wicys.org/wicys-chicago-affiliate/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wicys.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.wicys.org/wicys-chicago-affiliate/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Evanston Chamber of Commerce — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.evchamber.com/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage does not mention Women in Business. It describes a monthly Coffee & Connections series for 2027; no prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Chicago Women in AI
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://chicagowomeninai.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Joining"
    kind: dues-tier
    amount: 0
    includes: "'joining is currently FREE'"
    basis: claimed
  - name: "Community meetups and open workshops"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Currently free to attend; registration required via Luma"
    basis: claimed
access:
  join_route: application
  selective: selective
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://chicagowomeninai.com/events
  - platform: Luma
    url: https://luma.com/i6w40xyc
  - platform: Luma
    url: https://luma.com/eeabpepi
next_event:
  date: 2027-01-21
  url: https://luma.com/i6w40xyc
  title: "Chicago Women in AI Presents Loop Her In: Build with Lovable"
socials:
  - https://www.instagram.com/chicagowomeninai
  - https://www.linkedin.com/company/chicago-women-in-ai/
```
- **Note:** Member Hub: "Apply through the application form on this page. Once approved by our team...". Listed event is January 21, 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://chicagowomeninai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/i6w40xyc (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://chicagowomeninai.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Womxn Built
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460 (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Workshop, Standard"
    kind: program-fee
    amount: 99
    includes: "Sliding-scale tuition; currency not stated"
    basis: claimed
  - name: "Workshop, REDUCED"
    kind: program-fee
    amount: 79
    includes: "20% off; currency not stated"
    basis: claimed
  - name: "Workshop, ACCESS"
    kind: program-fee
    amount: 59
    includes: "40% off; currency not stated"
    basis: claimed
access:
  capacity: 10
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/119382501431
next_event:
  date: 2027-01-16
  city: "Chicago"
  url: https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460
  title: "Build Your Tech Portfolio: Create & Publish Your First Project"
```
- **Note:** "Each workshop is limited to 10 students." The listed workshop is Saturday, January 16, 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.eventbrite.com/e/build-your-tech-portfolio-create-publish-your-first-project-tickets-2005605640460 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Latinas in Tech — Chicago chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinasintech.org/chapter/chicago (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page describes networking, mentoring and career advancement; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### The Latina Speaking Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.latinaspeakingnetwork.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Hermanas community"
    kind: dues-tier
    amount: 0
    includes: "'FREE hermanas community'"
    basis: claimed
offer_schedules:
  - offer: "Group coaching cohort"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "Cohort begins September 2026; virtual sessions September 18, October 16 and November 13, 2026"
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-18
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
    - date: 2026-10-16
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
    - date: 2026-11-13
      title: "Virtual group coaching session"
      url: https://www.latinaspeakingnetwork.com/
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/cc/the-latina-speaking-network-4756393/
socials:
  - https://www.tiktok.com/@latinaspeakingnetwork
```
- **Note:** Group coaching price not shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.latinaspeakingnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.latinaspeakingnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Tech Women of ATL
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.techwomenofatl.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.techwomenofatl.com/events
cost_terms:
  refund_note: "Monthly membership can be canceled at any time; no refunds or prorated credits for the current billing period."
socials:
  - https://discord.gg/facSN4YAUT
  - https://discord.gg/BGN48bh7hG
  - https://www.linkedin.com/company/tech-women-of-atl/
  - https://www.instagram.com/techwomenofatl
```
- **Note:** Page describes educational events, workshops and programs; no prices or dated events shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.techwomenofatl.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.techwomenofatl.com/forward (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.techwomenofatl.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Gwinnett Chamber — Gwinnett Leadership Organization for Women (GLOW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://gwinnettchamber.org/glow/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://web.gwinnettchamber.org/events
  - platform: own-site
    url: https://web.gwinnettchamber.org/events?OE=True
```
- **Note:** Dates shown (December 4, October 26, October 1, June 17, 2026) sit beside related articles and are not confirmed as event dates, so none are counted. Dollar amounts are sponsorship levels, not prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://gwinnettchamber.org/glow/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Atlanta Tech Village — Women + Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://atlantatechvillage.com/programs/women-and-tech (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://atlantatechvillage.com/events
next_event:
  date: 2027-01-19
  url: https://atlantatechvillage.com/events/pitch-practice-atv-sylvan-20270119
  title: "Pitch Practice- ATV Sylvan"
```
- **Note:** Page says "No upcoming events related to this program." Village membership is by application ("Apply for Membership"); no price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://atlantatechvillage.com/programs/women-and-tech (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://atlantatechvillage.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### ElevateHER Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://elevatehernetwork.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://elevatehernetwork.org/events/
socials:
  - https://www.instagram.com/elevateher_ai_
  - https://www.linkedin.com/company/elevateher-network/
```
- **Note:** ElevateHER AI Summit listed as Saturday March 28th, 10am to 3pm, with no year, so it is not counted. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://elevatehernetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://elevatehernetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Greater Perimeter Chamber — Women's Business Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://business.greaterperimeterchamber.com/events/details/women-s-business-network-lunch-the-strategic-power-of-no-16739 (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-02-12
      title: "Women's Business Network Lunch | The Strategic Power of 'No'"
      url: https://business.greaterperimeterchamber.com/events/details/women-s-business-network-lunch-the-strategic-power-of-no-16739
```
- **Note:** Fees/Admission section lists sponsorship benefits, not a ticket price.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.greaterperimeterchamber.com/events/details/women-s-business-network-lunch-the-strategic-power-of-no-16739; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Black Women in Data (BWD)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.blackwomenindata.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Foundation"
    kind: dues-tier
    amount: 0
    includes: "Free"
    basis: claimed
  - name: "Blueprint"
    kind: dues-tier
    amount: 20
    period: month
    includes: "Currency not stated"
    basis: claimed
  - name: "Legacy"
    kind: dues-tier
    amount: 60
    period: month
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/blackwomenindata/
```
- **Note:** Summit 2026 and Summit 2027 are linked without dates on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.blackwomenindata.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Chamber ALX — Professional Women's Network (PWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thechamberalx.com/program/professional-womens-network (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Coffee & Connections, member ticket"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Coffee & Connections, prospective member ticket"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Coffee & Connections"
    schedule: {frequency: quarterly}
  - offer: "Women's Leadership Forum (every March)"
    schedule: {frequency: annual}
  - offer: "Year-end celebration"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://thechamberalx.com/programs-events
next_event:
  date: 2027-01-28
  city: "Alexandria"
  url: https://web.alexchamber.com/events/The-Chamber-ALX-s-Professional-Women-s-Network-January-Coffee-Connections-9232/details
  title: "COFFEE & CONNECTIONS"
```
- **Note:** The listed Coffee & Connections is January 28, 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://thechamberalx.com/program/professional-womens-network (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Entreprenista (Entreprenista League)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.entreprenista.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.entreprenista.com/events
  - platform: Luma
    url: https://luma.com/user/entreprenista
next_event:
  date: 2027-01-07
  city: "Atlanta"
  url: https://luma.com/xkozj06l
  title: "Local Meetup in Atlanta, GA!"
socials:
  - https://www.instagram.com/entreprenistas
  - https://www.facebook.com/entreprenistas
  - https://www.tiktok.com/@entreprenista
  - https://www.youtube.com/@entreprenistas
  - https://www.linkedin.com/company/entreprenistas/
  - https://www.twitter.com/2entreprenistas
```
- **Note:** Upcoming events listed are in January 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.entreprenista.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/xkozj06l (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 6 social accounts.
- **Source:** https://www.entreprenista.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Cyber Ladies
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.cyberladies.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-10
      title: "Cyber Ladies & WIIT Happy Hour (Washington, DC)"
      url: https://www.cyberladies.org/
      city: "Washington, DC"
    - date: 2026-12-02
      title: "Cyber Ladies Holiday Reception (Washington, DC)"
      url: https://www.cyberladies.org/
      city: "Washington, DC"
event_platforms:
  - platform: own-site
    url: https://www.cyberladies.org/events
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.cyberladies.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Audacious AF (Audacious AI Friends)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.audaciousaf.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.audaciousaf.com/events
  - platform: Luma
    url: https://luma.com/audaciousaf
  - platform: Luma
    url: https://luma.com/user/audaciousaf
next_event:
  date: 2027-01-07
  city: "New York"
  url: https://luma.com/audacious-wuz3
  title: "January New Member Kick Off"
socials:
  - https://www.instagram.com/audacious.af
  - https://www.linkedin.com/company/audacious-af/
```
- **Note:** Page describes small workshops, salons and meetups in NYC and membership; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.audaciousaf.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/audacious-wuz3 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/audaciousaf (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.audaciousaf.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### 3percentclub
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.3percentclub.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "AI classes"
    kind: program-fee
    amount: 0
    includes: "Free, hands-on AI classes in NYC and online"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.3percentclub.org/calendar
  - platform: own-site
    url: https://www.3percentclub.org/events
  - platform: Luma
    url: https://luma.com/3percentclub
  - platform: Luma
    url: https://luma.com/9971y3ja
socials:
  - https://www.instagram.com/3pctclub
  - https://www.linkedin.com/company/3percentclub/
  - https://discord.gg/xaSmPpAPcp
```
- **Note:** Winter 2027 AI Fellowship is named; no dates shown. Hackathon recap is from October 2026, without an event date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.3percentclub.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.3percentclub.org/calendar (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.3percentclub.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Defining AI (WDAI)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womendefiningai.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Quarterly AI strategy sessions"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Zeffy
    url: https://www.zeffy.com/en-US/donation-form/donate-to-enable-more-accessible-ai-learning-for-everyone
cost_terms:
  refund_note: "Cancel membership at any time through account settings or by contacting the organization; access continues until the end of the current billing period."
socials:
  - https://www.linkedin.com/company/women-defining-ai/
  - https://www.twitter.com/womendefiningai
  - https://www.instagram.com/womendefiningai
```
- **Note:** A testimonial says membership is "just $10/month"; testimonials are not used, and no price is stated elsewhere on the page, so no price is recorded.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.womendefiningai.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.womendefiningai.org/terms (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.womendefiningai.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Willa
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.joinwilla.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Annual membership"
    kind: dues-tier
    amount: 299
    period: year
    includes: "Live events, workshops, replay vault, member directory and introductions; free for 14 days; currency not stated"
    basis: claimed
  - name: "Quarterly membership"
    kind: dues-tier
    amount: 99
    includes: "Billed per quarter; price_period has no quarter value; live events, workshops and replay vault; free for 7 days; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "Cancel any time before the trial ends and pay nothing. No refunds after a paid period begins."
  free_trial: yes
  expensable: not-stated
offer_schedules:
  - offer: "Replay vault"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.joinwilla.com/events
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.joinwilla.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Table Stakes Media
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://tablestakesmedia.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-28
      title: "AI Table Stakes: Women's Executive Dinner"
      url: https://tablestakesmedia.com/
event_platforms:
  - platform: own-site
    url: https://tablestakesmedia.com/events
  - platform: Luma
    url: https://luma.com/tablestakes
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://tablestakesmedia.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://tablestakesmedia.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.

### Her Tech Community
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified (no site of its own found)`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### United Women in Business (UWIB, United Women in Business Foundation)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.uwibfoundation.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.uwibfoundation.org/events
socials:
  - https://www.instagram.com/uwibfoundation
  - https://www.facebook.com/UWIBFoundation
  - https://www.twitter.com/UWIBfoundation
  - https://www.linkedin.com/company/3145613/
```
- **Note:** Homepage highlights 2027 Board of Director Elections; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.uwibfoundation.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.uwibfoundation.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Society of Women Engineers — New York (SWE New York)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on SWE affiliate sites). Not opened.
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.

### Staten Island Chamber of Commerce — Leading Ladies Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.sichamber.com/leadingladies (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  selective: selective
  capacity: 12
offer_schedules:
  - offer: "Leading Ladies Collective"
    schedule: {frequency: monthly}
    program_structure:
      duration: "Once per month, in person, for six months"
      cohort_size: 12
      meeting_frequency: monthly
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.sichamber.com/events
  - platform: own-site
    url: https://www.sichamber.com/events/bota-supper-club-grand-opening-ribbon-cutting
```
- **Note:** Program selects twelve Staten Island women business owners. "Applications that pass the initial screening will be evaluated based on selection criteria." Applications for 2027 are open until 12/27/2026. No price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.sichamber.com/leadingladies (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.sichamber.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Suffolk County Women's Business Enterprise Coalition (SCWBEC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://scwbec.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly Meeting"
    schedule: {frequency: monthly}
  - offer: "Annual Holiday Breakfast"
    schedule: {frequency: annual}
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://scwbec.org/event/
socials:
  - https://www.facebook.com/scwbec
  - https://www.linkedin.com/company/scwbec/
  - https://www.instagram.com/scwbec
  - https://www.youtube.com/@scwbec653
  - https://www.tiktok.com/@scwbec
```
- **Note:** No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://scwbec.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://scwbec.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Long Island Female Entrepreneurs (LIFE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified (no site of its own found)`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Ladies That UX NYC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Creative Women Entrepreneurs (NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.sampoppshoots.com/creative-women-entrepreneurs-events-and-community-in-nyc (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/creativesnyc/
```
- **Note:** Page describes an NYC community for women running creative businesses; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.sampoppshoots.com/creative-women-entrepreneurs-events-and-community-in-nyc (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Sisters Female Founders
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://femsf.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  selective: selective
price_tiers:
  - name: "Workshops"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free for members, always"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://femsf.com/events
```
- **Note:** Members-only community. "We review: Every Monday, a real person reads every application." Membership price not shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://femsf.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women Tech Meetup
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womentechmeetup.beehiiv.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Regular monthly event in San Francisco"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page is a newsletter archive; post dates are newsletter dates, not event dates, so no events are counted.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Powered by Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://poweredbywomen.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Starter"
    kind: dues-tier
    amount: 0
    includes: "For the founder just getting started"
    basis: claimed
  - name: "Growth"
    kind: dues-tier
    amount: 39
    period: month
    includes: "Billed monthly; currency not stated"
    basis: claimed
  - name: "Scale"
    kind: dues-tier
    amount: 99
    period: month
    includes: "Billed monthly; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Power Partner Circles (virtual)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://poweredbywomen.com/events/
next_event:
  date: 2026-12-27
  city: "Denver"
  url: https://poweredbywomen.com/events/matcha-meetup-denver-entrepreneur-speed-networking-roulette-denver-cp24ck4fj1/
  title: "Matcha + Meetup: Denver | Entrepreneur Speed Networking Roulette"
cost_terms:
  refund_note: "Members may cancel their membership at any time."
```
- **Note:** Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, cost_terms.
- **Source:** https://poweredbywomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://poweredbywomen.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Source:** https://poweredbywomen.com/terms/ (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.

### Girls Make Games (GMG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.girlsmakegames.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "GMG Workshops"
    kind: program-fee
    amount: 0
    includes: "'Pre-register for Free GMG Workshops'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.youtube.com/@GirlsMakeGames
  - https://www.facebook.com/girlsmakegames
  - https://www.instagram.com/girlsmakegames
  - https://www.linkedin.com/company/girls-make-games/
  - https://medium.com/@girlsmakegames
```
- **Note:** Summer camps run 3 weeks; camp prices not shown. Audience is girls.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.girlsmakegames.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### coderGirls
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://codergirls.wixsite.com/home (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://codergirls.wixsite.com/home/workshops
socials:
  - https://www.facebook.com/codergirls
  - https://www.twitter.com/coderGirls_
  - https://www.instagram.com/codergirls_
```
- **Note:** Audience is female K-12 students. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://codergirls.wixsite.com/home (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://codergirls.wixsite.com/home (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### San Francisco Chamber of Commerce — Spark Conference
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://sfchamber.com/spark-conference-2025/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Spark Conference"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://sfchamber.com/events/
  - platform: own-site
    url: https://business.sfchamber.com/events/calendar/
```
- **Note:** Page recaps the 8th annual Spark Conference without a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://sfchamber.com/spark-conference-2025/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### She Leads AI
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://sheleadsai.ai/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Social Saturday"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Weekly gathering at no cost for all women"
    basis: claimed
  - name: "The SLAI Effect (email)"
    kind: dues-tier
    amount: 0
    includes: "At no cost"
    basis: claimed
offer_schedules:
  - offer: "Social Saturday"
    schedule: {frequency: weekly}
  - offer: "Annual conference"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://sheleadsai.ai/events/
next_event:
  date: 2026-12-30
  url: https://sheleadsai.ai/society/
  title: "The Build, Launch, Scale Lab - Get Clarity Before You Build"
socials:
  - https://www.linkedin.com/company/she-leads-ai-official/
  - https://www.facebook.com/SheLeadsAI
  - https://www.youtube.com/@SheLeadsAI
  - https://www.instagram.com/she_leads_ai
```
- **Note:** Membership (She Leads AI Society) price not shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://sheleadsai.ai/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://sheleadsai.ai/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://sheleadsai.ai/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women&TECH — Utah chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenandtech.carrd.co/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Joining and attending"
    kind: dues-tier
    amount: 0
    includes: "'Women&TECH is free to join and free to show up'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://lu.ma/womenandtech
socials:
  - https://www.linkedin.com/company/womenandtech/
  - https://www.instagram.com/womenandtechhq
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womenandtech.carrd.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://womenandtech.carrd.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ladies that UX — Salt Lake City chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/salt-lake-city/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page shows no prices, schedule or dated events.
- **Event backfill (2026-12-27):** Failed to load (ReadTimeout) on https://ladiesthatux.com/salt-lake-city/; no new fields filled.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### BioHive — Women in Technology & Science (WITS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.biohive.com/programs/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.biohive.com/events/
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/u/0?cid=Y181NThmOWZkNDA1OWZhMzU5MjgxNjQxMTk1YmQ3MzNiZGUxNzc5YjQwNjczNzk4ZjA1ZTQ2OTdlYzdlOWRkNzBmQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/ical/c_558f9fd4059fa359281641195bd733bde1779b40673798f05e4697ec7e9dd70f%40group.calendar.google.com/public/basic.ics
  - platform: Luma
    url: https://luma.com/biohive
next_event:
  date: 2027-01-27
  city: "South Salt Lake"
  url: https://luma.com/biohive-puov
  title: "Founder Fellowship"
```
- **Note:** Programs page does not name Women in Technology & Science (WITS) in the extracted text. Newsletter is bi-weekly. No prices or dated WITS events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.biohive.com/programs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.biohive.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/biohive (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### GeekGirlCon
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://geekgirlcon.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "GeekGirlCon convention"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-24
      title: "GeekGirlCon '26 (October 24 & 25, 2026, Seattle Convention Center)"
      url: https://geekgirlcon.com/
      city: "Seattle"
socials:
  - https://www.facebook.com/geekgirlcon
  - https://www.instagram.com/geekgirlcon
  - https://bsky.app/profile/geekgirlcon.bsky.social
  - https://www.twitch.tv/geekgirlcon
  - https://www.youtube.com/channel/UCoIvEKM8Z904qdU9LQ8fszg
```
- **Note:** 2026 passes are available; no pass prices shown on the homepage.
- **Event backfill (2026-12-27):** Checked official public pages; added event city.
- **Source:** https://geekgirlcon.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://geekgirlcon.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WIB-Seattle (Women In Bio)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Seattle.aspx (official-site, verified_by: assistant)
```yaml
top_career_stage: executive
offer_schedules:
  - offer: "Executive Mentorship Programs (eMAPS)"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "Each cohort meets for a year"
      intake: "Program begins in May"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-08
  url: https://engage.womeninbio.org/EventDetail?EventKey=NA010827
  title: "WIB-National: Power Connect – Exclusive Members-Only Speed Networking"
socials:
  - https://www.linkedin.com/showcase/wib-seattle/
```
- **Note:** eMAPS is for "emerging executives (directors), VPs, and C-level executives". Upcoming events listed are in January and February 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Seattle.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Seattle.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### RISE2GETHER
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.rise2gether.co/ (official-site, verified_by: assistant)
```yaml
access:
  waitlist: not-stated
offer_schedules:
  - offer: "Leadership Program (small-cohort mentorship)"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "6-month in-person cohort"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.rise2gether.co/event
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/u/2?cid=Y18xZjM4NmIzNjZhOWEzODZjYzEwMGE0YTJkYTkxM2U1NWQyNTUxMGU4NjA2YmM3N2ZmNmFiZmU5NjIxMWQzZDkxQGdyb3VwLmNhbGVuZGFyLmdvb2dsZS5jb20
socials:
  - https://www.linkedin.com/company/rise2gether/
  - https://www.youtube.com/@rise2gether_npo
  - https://www.instagram.com/rise2gether.co
```
- **Note:** "Our in-person and online cohorts are fully booked. Applications are now closed." Asian Women Summit 2026 is named without a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.rise2gether.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.rise2gether.co/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ASIS International Puget Sound Chapter — Women in Security (WIS) Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://asispugetsound.com/Women_in_Security (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://asispugetsound.com/meetinginfo.php
```
- **Note:** Committee page describes goals and mentorship; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://asispugetsound.com/Women_in_Security (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Her Workplace
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.herworkplace.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Connect"
    kind: dues-tier
    amount: 250
    period: year
    includes: "Payment plans available; monthly mentorship; currency not stated"
    basis: claimed
  - name: "Rise"
    kind: dues-tier
    amount: 480
    period: year
    includes: "Payment plans available; twice-monthly mentorship; currency not stated"
    basis: claimed
  - name: "Lead"
    kind: dues-tier
    amount: 1200
    period: year
    includes: "Payment plans available; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: stated
access:
  join_route: application
offer_schedules:
  - offer: "Mentorship cohort"
    schedule: {frequency: cohort-based}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.herworkplace.com/events
  - platform: Luma
    url: https://luma.com/herworkplace
next_event:
  date: 2027-03-05
  city: "New York City"
  url: https://www.herworkplace.com/elevatehersummit
  title: "The Mentor Summit"
socials:
  - https://www.instagram.com/herworkplace
  - https://www.linkedin.com/company/herworkplace/
  - https://www.tiktok.com/@herworkplace
```
- **Note:** Page says members can "pay your own way or expense it through your company's L&D budget." "For women 5–15 years into their careers." DEC Cohort applications close DEC 11 (year not stated).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.herworkplace.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://www.herworkplace.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.herworkplace.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### PNW Female Founders in Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### South Asian Women Entrepreneurs (SAWE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Seattle Female Founders
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://seattlefemalefounders.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.seattlefemalefounders.org/ (unreachable: SSLError); http://seattlefemalefounders.org/ (unreachable: ConnectionError); http://www.seattlefemalefounders.org/ (unreachable: ConnectionError). No socials added.

### YWCA Seattle King Snohomish — Femme2STEM
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://www.ywcaworks.org/programs/femme2stem; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Utah Hispanic Chamber of Commerce — Latinas in business events
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://utahhcc.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/utah-hispanic-chamber-of-commerce-63896203273
```
- **Note:** Homepage does not describe Latinas in business events. Dollar amounts shown are sponsorship or advertising rates and economic statistics, not community prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://utahhcc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in Information Security - Puget Sound (WISPS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WEST (Women in the Enterprise of Science and Technology)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.westorg.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.westorg.org/upcoming-events
  - platform: own-site
    url: https://www.westorg.org/past-events
socials:
  - https://www.linkedin.com/groups/2689034/
  - https://www.twitter.com/WESTorg
```
- **Note:** Page claims "over 40 annual events, attracting 3,500 participants" (community's own claim); no dated events or prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.westorg.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.westorg.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Of Color Entrepreneurs (WOCE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.woce.us/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Cohort program"
    schedule: {frequency: cohort-based}
  - offer: "Monthly peer meetings"
    schedule: {frequency: monthly}
outcomes_claimed:
  - claim: "67% of cohort companies experienced a revenue increase last year; $19.2M in revenue contributed to the local economy by cohort companies last year (community's own claim)"
    kind: business-growth
    as_of: 2026-12-25
    claimed_at: https://www.woce.us/
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/woce_boston
  - https://www.linkedin.com/company/women-of-color-entrepreneurs/
```
- **Note:** Page says "Apply to Our Cohort Program". No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.woce.us/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ladies that UX — Boston chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/boston/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/user/usr-WvT0MjA6Hc73MBw
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/17450046215
socials:
  - https://www.instagram.com/ladiesthatux_boston
  - https://join.slack.com/t/ladiesthatuxboston/shared_invite/zt-4jch5494j-S73eY3SPfs9a2c_yDcENzg
  - https://www.linkedin.com/company/ladies-that-ux-boston/
```
- **Note:** Chapter page shows no prices, schedule or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ladiesthatux.com/boston/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ladiesthatux.com/boston/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### MKTG WMN
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.mktgwmn.com/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 90
    includes: "Shown as '$90 / quarter'; billed per quarter; price_period has no quarter value; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly coffee chats"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women's Business League (WBL) — Boston and Massachusetts chapters
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womensbusinessleague.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "WBL Monday Morning Meeting"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womensbusinessleague.com/events
next_event:
  date: 2027-01-04
  url: https://womensbusinessleague.com/event/wbl-monday-morning-meeting-11/
  title: "WBL Monday Morning Meeting"
socials:
  - https://www.facebook.com/womensbusinessleague
  - https://www.instagram.com/womensbusinessleague
  - https://www.linkedin.com/company/womensbusinessleague/
```
- **Note:** Listed events (January and February 2027) are outside the events window: Monday Morning Meeting and Visitor Day free, "New Year, New Connections!" $55.00 - $69.00 (currency not stated). Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://womensbusinessleague.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://womensbusinessleague.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### North Shore Women Connect (NSWC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.northshorewomenconnect.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meetings and Monthly Monday Mixers"
    schedule: {frequency: monthly}
  - offer: "Annual Scholarship Dinner"
    schedule: {frequency: annual}
  - offer: "Annual Membership Fair"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-28
      title: "Monthly Monday Mixer - December 28, 2026"
      url: https://www.northshorewomenconnect.org/event-6813654
      city: "Middleton"
event_platforms:
  - platform: own-site
    url: https://www.northshorewomenconnect.org/events
  - platform: own-site
    url: https://www.northshorewomenconnect.org/Calendar
next_event:
  date: 2026-12-28
  url: https://www.northshorewomenconnect.org/event-6813654
  title: "Monthly Monday Mixer - December 28, 2026"
socials:
  - https://www.instagram.com/northshorewomenconnect
```
- **Note:** Other listed events are in 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.northshorewomenconnect.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://www.northshorewomenconnect.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.northshorewomenconnect.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### South Shore Women's Business Network (SSWBN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://sswbn.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://sswbn.org/events/
```
- **Note:** Listed items dated December 31, 2026 are labelled "TEMPLATE - COPY to CREATE EVENT", so they are not counted as events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://sswbn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### WBG Connects (Women's Business Group Connects)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wbgconnects.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wbgconnects.org/upcoming-events
socials:
  - https://www.instagram.com/wbgconnects
  - https://www.linkedin.com/company/womensbusinessgroupconnects/
```
- **Note:** Listed event "Events 2027 Kick Off Meeting" is January 11, 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wbgconnects.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.wbgconnects.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### International Women's Forum Massachusetts (IWF/MA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.iwfma.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
top_career_stage: executive
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Described as a community of top women leaders. Listed events are in 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.iwfma.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### HUMN
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/humn (official-site, verified_by: assistant)
```yaml
top_career_stage: early-career
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/humn
```
- **Note:** Describes itself as "a founder circle for Gen Z women students and recent grads in Boston building for-profit startups"; recorded as early-career from "recent grads". Calendar shows no dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://luma.com/humn (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women in AI Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womeninai.club/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/womeninaiorg
cost_terms:
  refund_note: "Cancel by emailing the organization; cancellation takes effect at the end of the current billing cycle."
socials:
  - https://www.linkedin.com/company/women-in-ai-club/
  - https://www.instagram.com/womeninaiorg
```
- **Note:** Page describes a global network for women in AI; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://womeninai.club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://womeninai.club/membership (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://womeninai.club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### HerSpace Community
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Ladies that UX — Austin chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/austin/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/ladiesthatuxaustin
  - https://www.linkedin.com/company/ladies-that-ux-austin/
```
- **Note:** Chapter page shows no prices, schedule or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ladiesthatux.com/austin/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Creative Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://creativecollectiveatx.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/creativecollectiveatx
  - platform: own-site
    url: https://creativecollectiveatx.com/events
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/appointments/schedules/AcZssZ1EoU-ZedexmH7QME-lhC-lM4DyNvzhMpDQz_19_WX-vUS7yKlKInnzuAmP04M5cqozsuSMzht6
next_event:
  date: 2027-01-04
  city: "Austin"
  url: https://luma.com/m5aflk41
  title: "Community Coworking"
socials:
  - https://www.instagram.com/creativecollectiveatx
```
- **Note:** Page describes a community space and events calendar for women founders; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://creativecollectiveatx.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://creativecollectiveatx.com/membership (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/creativecollectiveatx (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://creativecollectiveatx.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Latina Foundation — Jefas on the Move
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thelatinafoundation.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.thelatinafoundation.org/events
```
- **Note:** Page describes community, development and entrepreneurship programs; Jefas on the Move is not named in the extracted text. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.thelatinafoundation.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Ladies Who Launch
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ladieswholaunch.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
  - offer: "Annual grant program"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ladieswholaunch.org/events
socials:
  - https://www.linkedin.com/company/lwlglobal/
  - https://www.instagram.com/lwlglobal
  - https://www.youtube.com/channel/UCEDF-5Xk4U0GT7xmFZDMLoA
```
- **Note:** Page mentions free access to business tools; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ladieswholaunch.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.ladieswholaunch.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women + AI
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://quietlyahead.substack.com/about (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly Dinner Table Digest"
    schedule: {frequency: monthly}
  - offer: "Weekly guided conversations in the chat"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://quietlyahead.substack.com/
```
- **Note:** Page says a February 2026 cafe gathering sold out with a waitlist; no exact date. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://quietlyahead.substack.com/about (official-social, verified_by: none; checked 2026-12-25; supports: socials)

### Austin Indian Women in Business (AIWB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.aiwbcommunity.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-08-02
      title: "AIWB Utsav Mela Event 2026 (listed as '2th AUG')"
      url: https://www.aiwbcommunity.com/
    - date: 2026-08-15
      title: "AIWB Utsav Mela Event 2026-Day2- 15th AUG"
      url: https://www.aiwbcommunity.com/
    - date: 2026-10-04
      title: "AIWB Utsav Mela Event 2026- 4th Oct"
      url: https://www.aiwbcommunity.com/
event_platforms:
  - platform: own-site
    url: https://www.aiwbcommunity.com/event
socials:
  - https://www.linkedin.com/company/austin-indian-women-in-business-non-profit-organization/
  - https://www.youtube.com/@AIWBcommunity
  - https://www.facebook.com/profile.php?id=61558018701524
  - https://www.instagram.com/austin_indian_womeninbusiness
```
- **Note:** Event titles are listed as shown; no separate event links found.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.aiwbcommunity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.aiwbcommunity.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Hispanic Women's Network of Texas — Austin Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.hwnt.org/austin/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page gives a short description of Austin only; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.hwnt.org/austin/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Texas Women in Business — Austin Chapter (TWIB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.texaswomeninbusiness.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.texaswomeninbusiness.org/events
socials:
  - https://www.facebook.com/texaswomeninbusiness
  - https://www.instagram.com/twibatx
```
- **Note:** Page shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.texaswomeninbusiness.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.texaswomeninbusiness.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### DivInc — Women in Tech Accelerator
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://divinc.org/active-accelerators/women-in-tech (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Women in Tech Accelerator"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "10-week program, including two in-person weeks in Austin, Texas"
      intake: "Begins September 21st, 2026; applications closed Friday, September 4"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Applications are closed. No price or equity terms shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Her Texas
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader showed the domain now serves an unrelated gambling site). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Official site could not be used (the recorded address now shows a parked, default or unrelated site). Other attempts: https://northridgeautowrecking.com/about (HTTP 404). No socials added.

### Asian Women in Tech Austin
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Ladies Who Vibe Code: Austin
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Lone Star Women's Alliance (LSWA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://lonestarwoman.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Lotería Night ticket"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "Per person for 10 rounds; pre-registration required; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Annual Gala & Awards Ceremony"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-15
      title: "Lotería Night — Win Plants!"
      url: https://lonestarwoman.org/
      city: "San Antonio"
event_platforms:
  - platform: own-site
    url: https://lonestarwoman.org/events
socials:
  - https://www.facebook.com/lonestarwomensalliance
  - https://www.instagram.com/lonestarwomensalliance
  - https://www.linkedin.com/company/lonestarwomensalliance/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://lonestarwoman.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://lonestarwoman.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Texas Business Women — Austin local organization (Texas Business Women of Austin)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.tbwconnect.com/austin-lo (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Local membership"
    kind: dues-tier
    amount: 50
    period: year
    includes: "Attend two meetings for free, then $50 per year in addition to State Membership; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
offer_schedules:
  - offer: "Business meeting (4th Tuesday of each month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.tbwconnect.com/events898
  - platform: Meetup
    url: http://www.meetup.com/Texas-Business-Women-of-Austin/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.tbwconnect.com/austin-lo (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Austin Latinas Unidas (ALU)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.austinlatinasunidas.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.austinlatinasunidas.com/events
```
- **Note:** Homepage shows no prices, schedules or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.austinlatinasunidas.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Cedar Park Chamber — Women's Connection
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.cedarparkchamber.org/womens-connection/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** The $250 amount is a session sponsorship, not a participant price. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Greater Austin Asian Chamber of Commerce — GAACC Women's Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://austinasianchamber.org/womens-club/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Women's Club event, Associate Members and non-members"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "Currency not stated"
    basis: claimed
  - name: "Women's Club event, paid Premier, Executive, Professional and Individual members and Community Partners"
    kind: event-ticket
    amount: 0
    period: per-event
    basis: claimed
offer_schedules:
  - offer: "Women's Club meetup (every second Tuesday of the month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://members.austinasianchamber.org/events
```
- **Note:** Page calls it a 'bi-monthly member meetup' but also says it 'meets on every second Tuesday of the month', so monthly is recorded. No dated events listed.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://austinasianchamber.org/womens-club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Bold Women In Business - Austin Networking
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Professional Women of Williamson County (PWOW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.pwownetwork.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly luncheons (last Wednesday of most months)"
    schedule: {frequency: monthly}
  - offer: "Quarterly networking events"
    schedule: {frequency: quarterly}
  - offer: "Annual Scholarship Luncheon"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.pwownetwork.org/events
socials:
  - https://www.facebook.com/PWOWTX
  - https://www.linkedin.com/company/professional-women-of-williamson-county/
  - https://www.instagram.com/pwowtx
```
- **Note:** Members get member pricing on lunches; no amounts shown. Listed luncheon is January 27, 2027, outside the events window. Scholarship totals are awards given, not prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.pwownetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.pwownetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Alliance of Professional Women (APW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://apwcolorado.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly Networking Luncheons"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://apwcolorado.org/our-events/
socials:
  - https://www.facebook.com/apwcolorado
  - https://www.linkedin.com/company/alliance-of-professional-women/
  - https://www.instagram.com/apwcolorado
  - https://www.youtube.com/channel/UCYxPvO2y4zx87TlzPgJWF7A
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://apwcolorado.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://apwcolorado.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Business and Professional Women of Colorado (BPW Colorado)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.bpwcolorado.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-28
      title: "NFBPWC Environment & Sustainable Development Committee (Zoom)"
      url: https://www.bpwcolorado.org/event-6942412
event_platforms:
  - platform: own-site
    url: https://www.bpwcolorado.org/Events
socials:
  - https://www.facebook.com/BPWColorado
  - https://www.linkedin.com/company/bpwcolorado/
```
- **Note:** The January 29, 2027 lunch and learn is outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.bpwcolorado.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.bpwcolorado.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Denver chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/denver-654 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Listed chapter events are in January and February 2027, outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/denver-654 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### ILLUME Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.illume-collective.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly events"
    schedule: {frequency: monthly}
  - offer: "Annual gala"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.illume-collective.com/upcoming-events
socials:
  - https://www.instagram.com/illumecollective.co
```
- **Note:** Page says some experiences are 'included in Membership' (valued at over $700, and Mentorship VIP Day valued at $1000); no membership price shown. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.illume-collective.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.illume-collective.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Nova — Denver and Boulder Constellations
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thenovaglobal.com/denver-nova-constellation/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Constellation gatherings (two to three times a month)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://thenovaglobal.com/events/
next_event:
  date: 2026-12-28
  url: https://thenovaglobal.com/event/circle-28553238/
  title: "Weekly Soul Call"
```
- **Note:** Members gather two to three times a month; no vocabulary value matches, so irregular is recorded. 'The Nova Experience, live and free, January 14th, 2027' and other January 2027 events (Free - $25.00) are outside the events window. Joining is by application ('Apply Now').
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://thenovaglobal.com/denver-nova-constellation/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://thenovaglobal.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Golden Women in Business (GWiB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.goldenwomeninbusiness.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.goldenwomeninbusiness.com/events
socials:
  - https://www.facebook.com/GoldenWomenInBusiness
  - https://www.instagram.com/goldenwomeninbusiness
  - https://www.facebook.com/groups/goldenwomeninbusiness
```
- **Note:** Homepage shows navigation and membership links only; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.goldenwomeninbusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.goldenwomeninbusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Business Women's Connection
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://businesswomensconnection.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  capacity: 25
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** 'We limit our membership to only 25 women'. Page says it never asks for money up front; no price shown. It says meetings moved online after Covid-19 disruptions; the sentence is cut off.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Greater Arvada Chamber — Inspiring Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://arvadachamber.org/inspiringwomen/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Inspiring Women meetings (three times a month)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.arvadachamber.org/calendar
```
- **Note:** Meets three times a month (1st and 3rd Tuesday, plus 4th Tuesday); no vocabulary value matches, so irregular is recorded.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://arvadachamber.org/chamber-events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Mountain Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.mountainwomeninbusiness.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly networking meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.mountainwomeninbusiness.com/events
socials:
  - https://www.facebook.com/mountainwomeninbusiness
  - https://www.instagram.com/mountainwomeninbusiness
  - https://www.linkedin.com/company/mountain-women-in-business/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.mountainwomeninbusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.mountainwomeninbusiness.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women, Work, & Calling — Professional Women's Network (PWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenworkandcalling.com/in-colorado (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Spring small group"
    kind: program-fee
    amount: 0
    includes: "Groups are free"
    basis: claimed
offer_schedules:
  - offer: "Small groups (5-6 weeks)"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "5-6 weeks"
      intake: "Spring 2027, week of February 15th through late March"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenworkandcalling.com/webinars-26
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenworkandcalling.com/in-colorado (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### SHE Leads Group — Colorado region
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.sheleadsgroup.com/womens-leads-groups/colorado-region/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Chapter meetings (twice a month)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** 'Each chapter meets only twice a month on the 1st & 3rd or 2nd & 4th days of the week. We do not meet every other week.' No vocabulary value matches twice a month, so irregular is recorded. Chapters are organized so a business category is not already occupied by a member.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Parker Chamber — Women's Forum
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.parkerchamber.com/wf/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Women's Forum event"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Women's Forum events are free'"
    basis: claimed
offer_schedules:
  - offer: "Women's Forum (3rd Wednesday of each month, skips June)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.parkerchamber.com/wf/
  - platform: own-site
    url: https://business.parkerchamber.com/events/calendarcatgid/Chamber-Events-6
```
- **Note:** Guests who are not chamber members may visit but are asked to join the chamber after their first visit.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.parkerchamber.com/wf/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in Cleantech and Sustainability (WCS) — Colorado Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenincleantechsustainability.org/colorado-chapter/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenincleantechsustainability.org/events/
  - platform: Luma
    url: https://luma.com/user/womencleantech
  - platform: Luma
    url: https://luma.com/wcs
  - platform: Google Calendar
    url: https://calendar.google.com/calendar?cid=d29tZW5jbGVhbnRlY2hzdXN0YWluYWJpbGl0eS5vcmdfNDBra3I1OG5yZXZvOG41b2pwdnFmbm45Y29AZ3JvdXAuY2FsZW5kYXIuZ29vZ2xlLmNvbQ
next_event:
  date: 2027-01-08
  url: https://luma.com/kbg6gitg
  title: "Monthly Virtual Networking (Members Only)"
```
- **Note:** Page names FoundHER in Climate 2026, 2026 Reverse Pitch and 2026 Pitch Competition without dates. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.womenincleantechsustainability.org/colorado-chapter/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/kbg6gitg (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://www.womenincleantechsustainability.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### The Women in Programmatic Network (TWIPN) — Denver
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thewomeninprogrammaticnetwork.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Network signup"
    kind: dues-tier
    amount: 0
    includes: "'The network is free to sign up'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.thewomeninprogrammaticnetwork.com/events-calendar
socials:
  - https://www.linkedin.com/company/women-in-programmatic/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.thewomeninprogrammaticnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.thewomeninprogrammaticnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### HOPE2Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://hope2women.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Free webinars"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://hope2women.org/events
socials:
  - https://www.instagram.com/hopetowomen
  - https://www.tiktok.com/@hope2women_
```
- **Note:** Page mentions free webinars and free and low-cost advising at Women's Business Centers. HOPE2Women Founder Summit 2026 is named without a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://hope2women.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://hope2women.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Diamante Latina
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.diamantelatina.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.tiktok.com/@diamantelatina
  - https://www.instagram.com/diamantelatinaco
  - https://www.facebook.com/profile.php?id=61562082745232
  - https://www.youtube.com/@DiamanteLatinaCo
```
- **Note:** Spanish-language homepage lists encuentros (gatherings) and a calendar link; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.diamantelatina.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Asian Girls Ignite (AGI)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.asiangirlsignite.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.asiangirlsignite.org/events
next_event:
  date: 2027-01-24
  url: https://www.asiangirlsignite.org/events/community-climb-behind-the-routes
  title: "Community Climb: Behind the Routes"
socials:
  - https://www.facebook.com/asiangirlsignite
  - https://www.instagram.com/asiangirlsignite
  - https://www.youtube.com/channel/UCxeWKwk-MXeAr5spTcD9uog
```
- **Note:** Audience is AANHPI girls and gender-expansive youth in grades 6-12. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.asiangirlsignite.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.asiangirlsignite.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.asiangirlsignite.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ladies that UX — Denver chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/denver/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/ladies-40512746903
socials:
  - https://www.facebook.com/groups/ladiesthatuxdenver
```
- **Note:** Chapter page shows no prices, schedule or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.eventbrite.com/cc/ladies-that-ux-denver-337839?utm-campaign=social&utm-content=attendeeshare&utm-medium=discovery&utm-term=odclsxcollection&utm-source=cp&aff=odclsxcollection (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear. Used alternate address https://www.ladiesthatux.com/denver/.
- **Source:** https://ladiesthatux.com/denver/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### YWCA Boulder County — STEM E3
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ywcaboulder.org/stem (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Audience is middle school girls, primarily girls of color in sixth through eighth grade. Sessions for the 2026-2027 school year are being planned; no dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Stronger Together Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.leslieboyce.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Slack community"
    kind: dues-tier
    amount: 0
    includes: "'free slack community'"
    basis: claimed
offer_schedules:
  - offer: "Weekly newsletter"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://join.slack.com/t/strongertogether-den/shared_invite/zt-486aqcrhe-PATRO8wM7JCxd82Gtav48g
```
- **Note:** The listed URL is leslieboyce.com. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.leslieboyce.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WESOS Denver
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (robots.txt disallows all paths: Disallow: /). Not opened.
- **Event backfill (2026-12-27):** terms-skip (wesosnetwork.com). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (wesosnetwork.com). Site not opened.

### Triangle Women's Network (TWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.trianglewomensnetwork.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.trianglewomensnetwork.com/calendar
cost_terms:
  refund_note: "Monthly and annual memberships continue until canceled."
socials:
  - https://www.facebook.com/groups/TriangleWomensNetwork
  - https://www.youtube.com/@TriangleWomensNetwork
  - https://www.instagram.com/trianglewomensnetwork
  - https://www.linkedin.com/company/trianglewomensnetwork/
```
- **Note:** Page describes monthly themes and a monthly newsletter; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.trianglewomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.trianglewomensnetwork.com/join (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.trianglewomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Entrepreneur Network (WEN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womensentrepreneurnetwork.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Joining"
    kind: dues-tier
    amount: 0
    includes: "'Free to join. Paid levels start at $9/month.'; currency not stated"
    basis: claimed
  - name: "WEN Round Tables"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free through the end of 2027"
    basis: claimed
offer_schedules:
  - offer: "WEN Round Tables (monthly, on Zoom)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/WomensEntrepreneurNetwork
  - https://www.instagram.com/womensentrepreneurnetwork
  - https://www.linkedin.com/company/womens-entrepreneur-network/
  - https://www.youtube.com/channel/UCyIQpjzYu87IKYPiqfEmaDg
```
- **Note:** Page invites readers to 'Join the founding waitlist'; waitlist status otherwise not stated.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://womensentrepreneurnetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### BPW/Triangle
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bpwraleigh.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://bpwraleigh.org/BPW_Triangle_Registration
socials:
  - https://www.facebook.com/BPWtriangle
  - https://www.linkedin.com/company/11560336/
  - https://www.instagram.com/bpwtriangle
```
- **Note:** Page shows a student membership link and the executive board; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://bpwraleigh.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://bpwraleigh.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Business Owners Network of the Triangle (WBON)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wbontriangle.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Monthly luncheons (second Tuesday of each month)"
    schedule: {frequency: monthly}
  - offer: "Quarterly charitable events"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wbontriangle.com/events/?ical=1
  - platform: own-site
    url: https://wbontriangle.com/events-2/
socials:
  - https://www.facebook.com/groups/WBONcary
  - https://www.instagram.com/wbontriangle
  - https://www.linkedin.com/groups/4160082/
```
- **Note:** 'Fill out your application now.' Nonmembers may attend luncheons by paying the nonmember lunch meeting cost; no amount shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wbontriangle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://wbontriangle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NAWBO Greater Raleigh chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbo-raleigh.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nawbo-raleigh.org/meetinginfo.php
next_event:
  date: 2027-01-28
  city: "Raleigh"
  url: http://www.ncsuclub.com
  title: "Unlocking Business Growth Through LinkedIn"
socials:
  - https://www.instagram.com/nawbo_gr
  - https://www.twitter.com/NAWBO_GR
  - https://www.facebook.com/NAWBOGreaterRaleigh
```
- **Note:** Homepage shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://nawbo-raleigh.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://nawbo-raleigh.org/meetinginfo.php (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://nawbo-raleigh.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Startup Women NC (SWNC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.startupwomennc.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Annual Membership"
    kind: dues-tier
    amount: 222
    period: year
    includes: "Currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Weekly digital calls"
    schedule: {frequency: weekly}
  - offer: "Weekly digest"
    schedule: {frequency: weekly}
  - offer: "Monthly roundup"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/startupwomennc
socials:
  - https://www.linkedin.com/company/startup-women-nc/
  - https://www.instagram.com/startupwomennc
  - https://www.youtube.com/@startupwomennc
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.startupwomennc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.startupwomennc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Raleigh Professional Women's Forum (RPWF)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rpwf.net/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly luncheons"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://rpwf.net/events/
  - platform: own-site
    url: https://rpwf.net/events/?past_events=1
next_event:
  date: 2027-01-14
  url: https://rpwf.net/event/jan-14-luncheon-lights-phone-action/
  title: "Jan. 14 2027 Luncheon: New Year, New Visibility: Lights, Phone, Action!"
socials:
  - https://www.facebook.com/raleighprofwf
  - https://www.linkedin.com/company/rpwf/
```
- **Note:** Listed luncheons are in January, February and March 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://rpwf.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://rpwf.net/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://rpwf.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Applying AI (WAAI) — North Carolina
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/waaiprograms (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "All Access"
    kind: dues-tier
    amount: 0
    includes: "Shown as Free"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/waaiprograms
socials:
  - https://www.instagram.com/women_applying_ai
  - https://www.youtube.com/@WomenApplyingAI
  - https://www.linkedin.com/company/women-applying-ai/
```
- **Note:** Listed events are in January 2027, outside the events window. Page says 'Programs for members only.'
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://luma.com/waaiprograms (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://luma.com/waaiprograms (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women In Product — Raleigh-Durham chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/raleigh-durham/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter for upcoming events; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/raleigh-durham/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Data + Women North Carolina (Tableau User Group)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://usergroups.tableau.com/data-women-north-carolina/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 4
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-07-28
      title: "Ice Cream Social with Data + Women NC"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-ice-cream-social-with-data-women-nc/
      city: "Cary"
    - date: 2026-08-20
      title: "Design Your Next Career Move: From Curiosity to Action"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-design-your-next-career-move-from-curiosity-to-action/
    - date: 2026-09-30
      title: "From Stuck to Standout: A Job Search Evening"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-from-stuck-to-standout-a-job-search-evening/
      city: "Raleigh"
    - date: 2026-12-02
      title: "Data in Good Company: A Year-End Celebration"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-data-in-good-company-a-year-end-celebration/cohost-data-women-north-carolina
      city: "Cary"
event_platforms:
  - platform: own-site
    url: https://usergroups.tableau.com/events/
socials:
  - https://www.linkedin.com/company/data-women-north-carolina/
```
- **Note:** Dates are shown in Spanish abbreviations (jul, ago, sept, dic).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://usergroups.tableau.com/data-women-north-carolina/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-ice-cream-social-with-data-women-nc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-from-stuck-to-standout-a-job-search-evening/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://usergroups.tableau.com/events/details/tableau-data-women-north-carolina-presents-data-in-good-company-a-year-end-celebration/cohost-data-women-north-carolina/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://usergroups.tableau.com/data-women-north-carolina/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Her Spark
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.herspark.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/hersparkorg
  - https://www.facebook.com/HerSparkOrg
  - https://www.linkedin.com/company/her-spark-org/
  - https://www.twitter.com/HerSparkOrg
  - https://www.youtube.com/channel/UCqrOeBnOvxi2qYJoufbjANQ
```
- **Note:** Audience is teenage and high school girls. Page says it holds events year round; no dates or prices shown. States '70% of girls who entered Her Spark thought a career in STEM wasn't right for them' (community's own claim).
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.herspark.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NC TECH — Lean In Circles and Women in Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nctech.org/talent/women-in-tech.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.nctech.org/talent/women-in-tech.html
  - platform: own-site
    url: https://www.nctech.org/events/index.html
```
- **Note:** Page describes NC TECH Lean In Circles for peer mentorship. The Lean In site itself was not opened. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.nctech.org/talent/women-in-tech.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (Lean In). Site not opened.

### Triangle Women Entrepreneurs
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://trianglewomenentrepreneurs.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page shows only a short description; no prices or dated events.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://trianglewomenentrepreneurs.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Unruly Women Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader said the site dropped the connection). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://unrulywomencollective.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.unrulywomencollective.com/ (unreachable: SSLError); http://unrulywomencollective.com/ (HTTP 409); http://www.unrulywomencollective.com/ (unreachable: ConnectionError). No socials added.

### Wake County Women Business Owners Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.wakecountywbon.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://wakecountywbon.org/ (unreachable: SSLError); http://www.wakecountywbon.org/ (unreachable: ConnectionError); http://wakecountywbon.org/ (unreachable: ConnectionError). No socials added.

### Tri-County Women In Business (Greater Durham Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://members.durhamchamber.org/groups/grouproster/2016-women-in-business-118 (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page is a group roster titled '2016 Women In Business' with a short description; no prices or dated events.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://members.durhamchamber.org/groups/grouproster/2016-women-in-business-118; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Women's Collaborative Business Network — RDU Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Raleigh Women In Marketing
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/raleighwomeninmarketing (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Luma calendar page showed no event listings in the extracted text.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Castle Rock Chamber — Women of Influence
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://castlerock.org/women-of-influence/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women of Influence quarterly luncheons"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://castlerock.org/women-of-influence/
  - platform: own-site
    url: https://business.castlerock.org/events/calendar/2027-01-01?q=women&c=25
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://castlerock.org/women-of-influence/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Longmont Area Chamber — Connecting Longmont Area Women (CLAW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
price_tiers:
  - name: "Group membership, Longmont Chamber members"
    kind: dues-tier
    amount: 100
    period: year
    includes: "Additional membership fee; first visit free; currency not stated"
    basis: claimed
  - name: "Group membership, non-members"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
offer_schedules:
  - offer: "Women's networking group (2nd and 4th Wednesdays)"
    schedule: {frequency: irregular}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-07-22
      title: "LACC Women's Group, Networking Group"
      url: https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website
```
- **Note:** Meets twice each month; no vocabulary value matches, so irregular is recorded. Open to members and non-members.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://my.longmontchamber.org/calendar/Details/women-s-group-networking-group-1674547?sourceTypeId=Website; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### WOW — Women of the Workforce
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (page body was empty; page reader got an empty page that needs JavaScript). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Business and Professional Women Boulder (BPW Boulder)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified (directory link ... returned 404 on 2026-12-20)`).
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.bpwcolorado.org/business-and-professional-women-boulder; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://bpwcolorado.org/business-and-professional-women-boulder (HTTP 404); http://www.bpwcolorado.org/business-and-professional-women-boulder (HTTP 404); http://bpwcolorado.org/business-and-professional-women-boulder (HTTP 404). No socials added.

### Greater Raleigh Chamber — Chamber Professional Women's Luncheon
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://web.raleighchamber.org/events/Chamber-Professional-Womens-Luncheon-Lead-BOLDly-Part-2-Ownership-2958/details (official-site, verified_by: assistant; direct request returned a loading page, read through the page reader)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-01-29
      title: "Chamber Professional Women's Luncheon - Lead BOLDly, Part 2: Ownership"
      url: https://web.raleighchamber.org/events/Chamber-Professional-Womens-Luncheon-Lead-BOLDly-Part-2-Ownership-2958/details
```
- **Note:** Event is sold out. Page mentions Women's Leadership Conference 2026 on March 17 without a ticket price.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### The Successful Business Women (SBW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thesuccessfulbusinesswomen.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Facebook Events
    url: https://www.facebook.com/events/829803365726030
```
- **Note:** Lists 'Wednesday, Nov 4' with '(Last one of 2026!)' but no year on the date itself, so it is not counted. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.thesuccessfulbusinesswomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Triangle Women Entrepreneurs — A Lean In Circle
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag: Lean In / leanin.org bans automated access). Not opened.
- **Event backfill (2026-12-27):** terms-skip (leanin.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (leanin.org). Site not opened.

### Women's Enterprise Development Center (WEDC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wedcbiz.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-09-15
      title: "Laboratorio para el Crecimiento Emprendedor (Westchester)"
      url: https://wedcbiz.org/
    - date: 2026-09-29
      title: "Entrepreneur Growth Lab (Westchester)"
      url: https://wedcbiz.org/
event_platforms:
  - platform: own-site
    url: https://wedcbiz.org/events/
  - platform: own-site
    url: https://wedcbiz.org/entrepreneur/webinars/
next_event:
  date: 2027-01-05
  url: https://wedcbiz.org/event/talents-into-side-hustle/
  title: "Ready to Turn Your Talents into a Side Hustle?"
socials:
  - https://www.facebook.com/WEDCbiz
  - https://www.twitter.com/wedcbiz
  - https://www.linkedin.com/company/women's-enterprise-development-center-inc/
  - https://www.instagram.com/wedcbiz
```
- **Note:** January and March 2027 programs are outside the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://wedcbiz.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://wedcbiz.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://wedcbiz.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Business Council of Westchester — Women in Business Council
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thebcw.org/membership/bcw-councils/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Council meetings"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://web.thebcw.org/events/
  - platform: own-site
    url: https://web.thebcw.org/atlas/calendar
```
- **Note:** 'Each council meets quarterly either in person or on Zoom.' No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://thebcw.org/membership/bcw-councils/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### New Rochelle Club, NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nrc-nanbpwc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nrc-nanbpwc.org/events
socials:
  - https://www.facebook.com/groups/nrcbpw
  - https://www.instagram.com/nrcnanbpwc
```
- **Note:** Homepage shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://nrc-nanbpwc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://nrc-nanbpwc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NANBPWC clubs in the Bronx and Westchester (Bronx Club, Williamsbridge Club, Westchester County Club)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/westchesternanbpwcinc
```
- **Note:** District clubs page; no prices or dated events for these clubs.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Westchester chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/726 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/EWomenNetwork-Westchester-101386264555488
```
- **Note:** Chapter page shows network-wide items; PLATINUM Summit 2027 is outside the events window. No chapter prices or dated chapter events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/726 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.ewomennetwork.com/chapters/726 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WEN (Women Entrepreneurs' Network – Westchester)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Wednesday Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wednesdaywomen.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wednesdaywomen.org/events
  - platform: own-site
    url: https://www.wednesdaywomen.org/events/past-events
cost_terms:
  refund_note: "Cancel by emailing the organization at least 10 days before the renewal date; late cancellations are not refunded."
socials:
  - https://www.linkedin.com/company/wednesday-women/
```
- **Note:** Page describes dinners, coffee gatherings and online conversations, and a weekly spotlight; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.wednesdaywomen.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wednesdaywomen.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.wednesdaywomen.org/terms-of-service (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.wednesdaywomen.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Thursday Women of Westchester
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/j8cwf7fl (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Event ticket"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-17
      title: "Thursday Women of Westchester (past event, Dobbs Ferry)"
      url: https://luma.com/j8cwf7fl
      city: "Dobbs Ferry"
event_platforms:
  - platform: Luma
    url: https://luma.com/j8cwf7fl
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://luma.com/j8cwf7fl (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Marin Women at Work (Marin & Sonoma Women at Work)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.marinwomenatwork.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.marinwomenatwork.com/events
socials:
  - https://www.facebook.com/marinwomenatwork
  - https://www.instagram.com/marinwomenatwork
  - https://www.youtube.com/channel/UC0ciPGqwyF7Jja0xt7lp4ew
```
- **Note:** Homepage shows resource posts; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.marinwomenatwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.marinwomenatwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NEWofMarin (Networking Entrepreneurial Women of Marin)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.newofmarin.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/NewofMarin
  - https://www.linkedin.com/company/newofmarin/
  - https://www.youtube.com/@newofmarin7323
```
- **Note:** Listed meetings are in January through April 2027, outside the events window. 'Early Bird Pricing Ends One Week Before the Event' is shown without an amount.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.newofmarin.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Peninsula Women's Business Connections (PWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://pwbconnections.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Weekly Zoom meetings (Thursday mornings)"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://pwbconnections.com/events/
  - platform: Meetup
    url: https://www.meetup.com/peninsulabizconnections-com/
socials:
  - https://www.facebook.com/PWBConnections
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://pwbconnections.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://pwbconnections.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Professional BusinessWomen of California (PBWC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://pbwc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Dated items are news posts, not events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women Entrepreneurs Launch (WELA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thewela.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "WE Mix Happy Hour ('every other First Tuesday of the Month')"
    schedule: {frequency: irregular}
  - offer: "Monthly events"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.thewela.com/past-events/
  - platform: own-site
    url: https://www.thewela.com/upcoming-events/
socials:
  - https://www.facebook.com/WomenEntrepreneursLaunch
  - https://www.instagram.com/the_wela
```
- **Note:** The WE Mix wording is ambiguous, so irregular is recorded. A 'Free Lunch Workshop' is named without a date. Calendar says 'No event found!'
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.thewela.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.thewela.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ABWA Cities by the Bay Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.abwacitiesbythebay.org (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.abwacitiesbythebay.org/events
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.abwacitiesbythebay.org (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Berkeley BPW Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bpwcal.org/berkeley-club/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Club meetings (4th Monday of the month, Zoom)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://bpwcal.org/events-listing/
```
- **Note:** Membership application form for 2026-2027 is linked; no price shown. Dated items are past club news.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://bpwcal.org/berkeley-club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### AnewAmerica Women's Business Center – Oakland
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 404 Page not found, by direct request and page reader). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.anewamerica.org/anewamerica-womens-business-center-oakland; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://anewamerica.org/anewamerica-womens-business-center-oakland (HTTP 404); http://www.anewamerica.org/anewamerica-womens-business-center-oakland (HTTP 404); http://anewamerica.org/anewamerica-womens-business-center-oakland (HTTP 404). No socials added.

### Marin Women in Branding
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/8wekxcdb (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-14
      title: "Marin Women in Branding backyard hang"
      url: https://luma.com/8wekxcdb
event_platforms:
  - platform: Luma
    url: https://luma.com/user/mojobranding
```
- **Note:** Registration shows 'Request to Join'. Event start is 2026-10-15 00:30 UTC, which is October 14, 2026 in Pacific time. No ticket price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://luma.com/8wekxcdb (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### NAWBO New York City (NAWBO NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbonyc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page mixes NAWBO NYC text with unrelated gambling content. Only the NAWBO NYC text was used; it shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### New York Women in Business (NYWIB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nywib.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page mentions free expert mentoring through SCORE NYC and alliance members. No prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://nywib.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### The NY Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thenynetwork.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://thenynetwork.com/events/
next_event:
  date: 2027-01-13
  city: "New York"
  url: https://thenynetwork.com/event/champagne-breakfast-2027/
  title: "Champagne Breakfast"
socials:
  - https://www.facebook.com/theNYnetwork
```
- **Note:** A testimonial says meetings are twice a month; testimonials are not used, so no schedule is recorded. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://thenynetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://thenynetwork.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://thenynetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Forum of New York
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womensforumny.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/WomensForumNY
  - https://www.twitter.com/WomensForumNY
  - https://www.instagram.com/womensforumnewyork
  - https://www.linkedin.com/company/womens-forum-of-new-york/
```
- **Note:** Amounts $25 to $100 appear to be donation options. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.womensforumny.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NextUp — New York region
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nextupisnow.org/regions/new-york/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.nextupisnow.org/events/
  - platform: own-site
    url: https://www.nextupisnow.org/events/event-calendar/
socials:
  - https://www.linkedin.com/company/new-new-york-metro-region/
```
- **Note:** Listed member orientations are in 2027, outside the events window; some are marked Free.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.nextupisnow.org/regions/new-york/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.nextupisnow.org/for-members/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.nextupisnow.org/regions/new-york/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Business and Professional Women of New York (NFBPWC/NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nfbpwc.org/New-York (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.nfbpwc.org/All-Events
socials:
  - https://www.linkedin.com/groups/2461011/
  - https://www.youtube.com/@NFBPWC
  - https://www.instagram.com/nfbpwc_usa
```
- **Note:** Member application and student membership are linked; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.nfbpwc.org/New-York (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.nfbpwc.org/New-York (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Empowerment Networking Group (WENG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wengnyc.com/about/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/347066092389704
```
- **Note:** About page shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://wengnyc.com/about/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Queens Women's Business Center (Queens Economic Development Corporation)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://queenswbc.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "One-on-one counseling"
    kind: program-fee
    amount: 0
    includes: "'We offer free one-on-one counseling sessions.'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://services.queensny.org/events/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://queenswbc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### NYS ACE Women's Network (New York State ACE Women's Network)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nyacenet.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual State and Regional Conferences"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/ny-ace-women-s-network/
```
- **Note:** Audience is women higher education leaders. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.nyacenet.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Brooklyn Women's Business Circle
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.brooklynwomensbusinesscircle.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meeting (second Thursday of every month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/groups/13112609/
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.brooklynwomensbusinesscircle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ellevate — Long Island Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ellevatenetwork.com/events/310207 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://ellevatenetwork.com/events
  - platform: own-site
    url: https://ellevatenetwork.com/events?categories_or_fulltext=%5B102679%5D
next_event:
  date: 2027-01-06
  url: https://ellevatenetwork.com/events/314860
  title: "Ellevate: 2026 in Review, 2027 in Focus"
```
- **Note:** Listed event 'Sip, Sparkle, Connect- Happy New Year!!' is January 13, 2027, outside the events window. Its tickets: Guest $35, Pro $15, Executive Free (currency not stated).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://ellevatenetwork.com/events/310207 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://ellevatenetwork.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### NAWBO Silicon Valley
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nawbo-sv.org/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  waitlist: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.nawbo-sv.org/events/
next_event:
  date: 2027-01-12
  url: https://www.nawbo-sv.org/event/network-it-2/
  title: "NetWORK It!"
socials:
  - https://www.facebook.com/NawboSV
  - https://www.linkedin.com/company/nawbo-sv/
  - https://www.instagram.com/nawbo_sv
  - https://x.com/nawbosv
```
- **Note:** A 12-month program for women business owners generating $250,000 to $999,999 in annual revenue invites readers to 'Join the 2027 Waitlist' and 'Submit Application'. Listed events are in January 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.nawbo-sv.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.nawbo-sv.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.nawbo-sv.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Silicon Valley Chamber — Women in Business (WIB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.svcentralchamber.com/where-do-you-fit-in/wib-2/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "WIB Inspiration Gatherings (1st Wednesdays of even-numbered months)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://members.svcentralchamber.com/events/calendar/
```
- **Note:** Non-chamber attendees are welcome 'for a nominal individual fee'; no amount shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.svcentralchamber.com/where-do-you-fit-in/wib-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### The Women's CLUB of Silicon Valley (The CLUB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://theclubsv.org/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://theclubsv.org/events
  - platform: own-site
    url: https://theclubsv.org/Calendar
  - platform: Luma
    url: https://luma.com/if368cw7
next_event:
  date: 2027-01-24
  city: "San Carlos"
  url: https://luma.com/if368cw7
  title: "The First Thread : An Afternoon Of New Beginnings In 2027"
socials:
  - https://www.facebook.com/TheClubSV
  - https://www.linkedin.com/company/10480057/
  - https://www.youtube.com/channel/UC-T_7jZO7OC5mRGFgm0gLMg
  - https://www.instagram.com/theclub.sv
```
- **Note:** 'Apply today to join'. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://theclubsv.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://theclubsv.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/if368cw7 (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://theclubsv.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ABWA Enterprising Women Networking SF Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://enterprisingwomennetworking.com (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly Meet-Ups (last Saturday every month, Zoom)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/1737974999694831
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://enterprisingwomennetworking.com (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Revenue
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womeninrevenue.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womeninrevenue.org/events/?ical=1
  - platform: own-site
    url: https://womeninrevenue.org/community-events/
socials:
  - https://www.linkedin.com/company/womeninrevenue/
  - https://www.instagram.com/womeninrevenue
  - https://www.facebook.com/WomenInRevenue
  - https://x.com/WomenInRevenue
  - https://www.youtube.com/channel/UCzqvnep2AnzmhRXIKpUBLiQ
```
- **Note:** Page says joining mentorship is 'easy (and free)'. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womeninrevenue.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://womeninrevenue.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### AnewAmerica Women's Business Center – San Jose
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.anewamerica.org/services/anewamerica-women-s-business-center-san-jose (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.twitter.com/anewamicrobiz
  - https://www.facebook.com/anewamerica.microbiz
  - https://www.linkedin.com/company/anewamerica-community-corporation/
```
- **Note:** Mentions free online training offered to Women's Business Centers. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.anewamerica.org/services/anewamerica-women-s-business-center-san-jose (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Scientific Adventures for Girls (SAfG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.scientificadventures.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.scientificadventures.org/calendar
socials:
  - https://www.facebook.com/scientificadventuresforgirls
  - https://www.instagram.com/scientificadventuresforgirls
  - https://www.linkedin.com/company/scientific-adventures-for-girls/
```
- **Note:** Audience is TK-6th grade students, with a focus on girls of color. Claims '80% of girls who have been to our afterschool STEM classes can't wait to come back' (community's own claim). No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.scientificadventures.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.scientificadventures.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Polka Dot Powerhouse — San Mateo chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.polkadotpowerhouse.com/chapters/san-mateo-ca (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.polkadotpowerhouse.com/chapters/san-mateo-ca
  - platform: own-site
    url: https://www.polkadotpowerhouse.com/events/celebration-2027/celebration-2027-faq
cost_terms:
  refund_note: "Celebration 2027 tickets: cancel using the Ticket Cancellation Form. Refunds are 100% at 240–100 days before the event, 50% at 99–50 days, and none under 50 days; a $50 cancellation fee applies."
```
- **Note:** Listed chapter events are in January through March 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.polkadotpowerhouse.com/chapters/san-mateo-ca (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.polkadotpowerhouse.com/events/celebration-2027/celebration-2027-faq (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### San Rafael Chamber — Women's Empowerment in Business (Women of Industry Committee)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://srchamber.com/womens-empowerment-copy (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://srchamber.com/events/
```
- **Note:** Page describes an annual recognition of a businesswoman; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://srchamber.com/events/calendar/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### East Bay Chamber of Commerce (Rhode Island) — WEBOND
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.eastbaychamberri.org/webond.html (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Meeting admission"
    kind: event-ticket
    amount: 5
    period: per-event
    includes: "'Admission: $5 each meeting.'; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://web.eastbaychamberri.org/events
  - platform: Meetup
    url: http://www.meetup.com/webond
```
- **Note:** 'Meetings: Scheduled Tuesday's 9:00 am - 10 am'; how often is not stated.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.eastbaychamberri.org/webond.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Ellevate New York
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 404, by direct request and page reader; only site navigation returned). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.ellevatenetwork.com/chapters/55-usa-new-york; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://ellevatenetwork.com/chapters/55-usa-new-york (HTTP 404); http://www.ellevatenetwork.com/chapters/55-usa-new-york (HTTP 404); http://ellevatenetwork.com/chapters/55-usa-new-york (HTTP 404). No socials added.

### Network for Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.networkforwomeninbusiness.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Online membership"
    kind: dues-tier
    amount: 0
    includes: "'Membership is FREE!'"
    basis: claimed
offer_schedules:
  - offer: "Weekly coaching sessions"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/networkforwomeninbusiness
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.networkforwomeninbusiness.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### New York Club, NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thenewyorkclub.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page says the club is creating a website; no prices or dated events.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://thenewyorkclub.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### NANBPWC clubs in Brooklyn, Manhattan and Queens (Brooklyn Club, Bedford-Stuyvesant Club, Riverside Club, Laurelton Club)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Same district clubs page as the Bronx and Westchester row. No prices or dated events for these clubs.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### eWomenNetwork — New York City chapter and Brooklyn chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/new-york-city-569 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/EWomenNetwork-Manhattan-642620152871744
```
- **Note:** Chapter page shows network-wide items; PLATINUM Summit 2027 is outside the events window. No chapter prices or dated chapter events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/new-york-city-569 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.ewomennetwork.com/chapters/new-york-city-569 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — San Francisco Bay Area chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/san-francisco-bay-area-577 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/ewnsanfrancisco
```
- **Note:** Chapter page shows network-wide items; PLATINUM Summit 2027 is outside the events window. No chapter prices or dated chapter events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/san-francisco-bay-area-577 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.ewomennetwork.com/chapters/san-francisco-bay-area-577 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Sonoma County chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/599 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Chapter page shows network-wide items; PLATINUM Summit 2027 is outside the events window. No chapter prices or dated chapter events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/599 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### French-American Chamber of Commerce New York — Women in Business Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 404 Page Not Found). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://faccnyc.org/committee/women-in-business/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.faccnyc.org/committee/women-in-business/ (HTTP 404); http://faccnyc.org/committee/women-in-business/ (HTTP 404); http://www.faccnyc.org/committee/women-in-business/ (HTTP 404). No socials added.

### New York Women's Council
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://nationalwomenscouncil.org/chapters/new-york-womens-council/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Unapologetically Ambitious Business Women – New York
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Meetup-only Bay Area women's entrepreneur groups: Women Entrepreneurs Bay Area, Unwind – Bay Area Women Entrepreneurs, Ladies Who – a Collective of Women Entrepreneurs, The Ambitious Women's Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### BWC Eastbay (Castro Valley, Emeryville, Union City) and BWC Silicon Valley, Mountain View
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://staging.bwcworld.com/contact-us/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://staging.bwcworld.com/events/
  - platform: own-site
    url: https://staging.bwcworld.com/calendar/
socials:
  - https://www.instagram.com/businesswomenscommunity
```
- **Note:** The listed URL is a staging contact page; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://staging.bwcworld.com/contact-us/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://staging.bwcworld.com/contact-us/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WITI Greater Bay Area – East Bay, WITI San Francisco, WITI Silicon Valley
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.witi.com/bayarea/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Summit"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.witi.com/events.html
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.witi.com/bayarea/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### AFWA East Bay
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.afwaeastbay.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://afwaeastbay.org/ (unreachable: SSLError); http://www.afwaeastbay.org/ (unreachable: ConnectionError); http://afwaeastbay.org/ (unreachable: ConnectionError). No socials added.

### Women In Bio — San Francisco Bay Area
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 404 Page not found). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://community.womeninbio.org/pages/wib-san-francisco-bay-area; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.community.womeninbio.org/pages/wib-san-francisco-bay-area (HTTP 404); http://community.womeninbio.org/pages/wib-san-francisco-bay-area (HTTP 404); http://www.community.womeninbio.org/pages/wib-san-francisco-bay-area (HTTP 404). No socials added.

### Ellevate San Francisco
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://support.ellevatenetwork.com/support/solutions/articles/44001161140-list-of-chapters; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.support.ellevatenetwork.com/support/solutions/articles/44001161140-list-of-chapters (unreachable: SSLError); http://support.ellevatenetwork.com/support/solutions/articles/44001161140-list-of-chapters (HTTP 409); http://www.support.ellevatenetwork.com/support/solutions/articles/44001161140-list-of-chapters (unreachable: ConnectionError). No socials added.

### FBC Founder Builder Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/calendar/cal-cLVUwKawpybvoA8 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/calendar/cal-cLVUwKawpybvoA8
```
- **Note:** Calendar page showed no dated events in the extracted text.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://luma.com/calendar/cal-cLVUwKawpybvoA8 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women TechExchange
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### NAWBO Los Angeles (NAWBO-LA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbola.org/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page mentions the 2026 Business Conference without a date. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### NLBWA Los Angeles (National Latina Business Women Association, LA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nlbwa-la.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nlbwa-la.org/events/
  - platform: own-site
    url: https://events.nlbwa-la.org/past-events
socials:
  - https://www.facebook.com/NLBWALA
  - https://www.linkedin.com/company/national-latina-business-women-association-los-angeles-chapter/
  - https://www.youtube.com/channel/UCN5W-t4KyLooVD6G_VLZumg
  - https://www.instagram.com/nlbwala
```
- **Note:** Dated items are March 2026 posts. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://nlbwa-la.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://events.nlbwa-la.org/main-events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://nlbwa-la.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The WICT Network: Southern California
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.socalwict.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly newsletter"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/29098101817
next_event:
  date: 2027-02-19
  city: "Beverly Hills"
  url: https://www.eventbrite.com/e/31st-annual-lea-awards-celebrating-leadership-excellence-advocacy-tickets-2005497623378
  title: "31st Annual LEA Awards: Celebrating Leadership, Excellence & Advocacy"
socials:
  - https://www.instagram.com/wictsocal
  - https://www.linkedin.com/groups/90502/
  - https://www.facebook.com/WICTSoCal
```
- **Note:** Event promoted is Friday, February 19, 2027, outside the events window. Its tickets: General Admission regular $306, early bird $256; WICT Members regular $289, early bird $239 (currency not stated).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.eventbrite.com/e/31st-annual-lea-awards-celebrating-leadership-excellence-advocacy-tickets-2005497623378 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.socalwict.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Long Beach Area Chamber of Commerce — Women's Business Council (WBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.lbchamber.com/womens-business-council/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.lbchamber.com/womens-business-council/
```
- **Note:** Page shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.lbchamber.com/womens-business-council/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Los Angeles Area Chamber of Commerce — Women in Leadership
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://lachamber.com/events/women-in-leadership/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-03-31
      title: "Women in Leadership gathering (Women's History Month)"
      url: https://lachamber.com/events/women-in-leadership/
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### eWomenNetwork — Los Angeles Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/los-angeles-588 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Chapter page shows network-wide items; February 2027 events are outside the events window. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/los-angeles-588 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women of SaaS (WoS) — Los Angeles hub
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenofsaas.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenofsaas.com/events
  - platform: Luma
    url: https://luma.com/womenofsaas
  - platform: Luma
    url: https://luma.com/user/womenofsaas
```
- **Note:** Homepage shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenofsaas.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/055hjpur?utm_source=website (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### AAUW Pasadena (CA) Branch — STEM Savvy
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://pasadena-ca.aauw.net/stem-savvy/ (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
top_career_stage: student
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-04-25
      title: "STEM Savvy: Girls' Science Day (Pasadena City College)"
      url: https://pasadena-ca.aauw.net/stem-savvy/
      city: "Pasadena"
```
- **Note:** Audience is middle school age girls. Registration is on Eventbrite, which was not opened.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://pasadena-ca.aauw.net/stem-savvy/.
- **Source:** https://pasadena-ca.aauw.net/stem-savvy/ (official-site, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Professional Women's Club of Chicago (PWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.pwcc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-16
      title: "Health & Wellness SIG: Annual Wellness Gift Exchange"
      url: https://www.pwcc.org/
socials:
  - https://www.facebook.com/PWCChicago
  - https://www.linkedin.com/company/professional-womens-club-of-chicago/
```
- **Note:** Page says PWCC is open to women from all industries and life stages. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.pwcc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Chicago Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thechicagonetwork.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women in the Forefront Luncheon"
    schedule: {frequency: annual}
  - offer: "Launchpad Women's Leadership Summit"
    schedule: {frequency: annual}
  - offer: "Newsletter"
    schedule: {frequency: weekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/TheChicagoNetwork
  - https://x.com/TCNChicago
  - https://www.instagram.com/tcnchicago
  - https://www.linkedin.com/company/the-chicago-network/
  - https://www.youtube.com/channel/UCW6s797_ZhehI0I51f3g4cw
```
- **Note:** No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.thechicagonetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NAWBO Chicago
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://nawbo.org/chicago/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nawbo.org/chicago/events/
```
- **Note:** Dated items are news posts. Mentions a mentoring program. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://nawbo.org/chicago/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women Advancing Equity (WAE, formerly The Poderosas)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thepoderosas.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Mentorship program"
    schedule: {frequency: cohort-based}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/women-advancing-equity/
  - https://www.instagram.com/women.advancing.equity
  - https://www.facebook.com/WomenAdvancingEquity
```
- **Note:** Mentions Mentorship 2027. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.waequity.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Let's Talk Womxn (LTW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://letstalkwomxn.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/letstalkwomxn
  - https://www.youtube.com/channel/UCZZaF-3Gfm5xz6E4QQ1RPDQ
  - https://www.facebook.com/letstalkwomxn
```
- **Note:** Dated events listed are from 2024 and 2025, outside the events window. A March 31 dance party is listed without a year.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://letstalkwomxn.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Oak Park-River Forest Chamber of Commerce — Women in Business affinity group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.oprfchamber.org/affinity-groups (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women in Business meetings (monthly except December)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.oprfchamber.org/events
  - platform: own-site
    url: https://www.oprfchamber.org/events?view=calendar
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Fwww.oprfchamber.org%2Fcalendar.ics
next_event:
  date: 2026-12-30
  url: https://www.oprfchamber.org/events/111449
  title: "FREE Open Mic Comedy + Free Coffee Every Wednesday"
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.oprfchamber.org/affinity-groups (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.oprfchamber.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Orland Park Area Chamber of Commerce — Orland Women's Network (OWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://orlandparkchamber.org/own/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Monthly membership meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 2
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-01-15
      title: "OWN Sip & Success"
      url: https://orlandparkchamber.org/own/
    - date: 2026-03-19
      title: "OWN Luncheon"
      url: https://orlandparkchamber.org/own/
event_platforms:
  - platform: own-site
    url: https://business.orlandparkchamber.org/events/
```
- **Note:** New Member Application is linked. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://orlandparkchamber.org/own/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Elgin Area Chamber of Commerce — Women's Leadership Circle (WLC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.elginchamber.com/wlc (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "WLC event"
    kind: event-ticket
    amount: 30
    period: per-event
    includes: "'Typically $30 per event, but cost may vary.'; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Women's Leadership Circle lunch (typically monthly)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.elginchamber.com/events
```
- **Note:** Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.elginchamber.com/wlc (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women Belong
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenbelong.com/circles/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Referral networking Circle (two times per month)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womenbelong.com/events-calendar/
socials:
  - https://www.facebook.com/wearewomenbelong
```
- **Note:** Circles meet two times per month; no vocabulary value matches, so irregular is recorded. 'Here is how to apply.'
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womenbelong.com/circles/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://womenbelong.com/circles/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Network of Entrepreneurial Women (NEW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://networkofentrepreneurialwomen.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Meeting (2nd Wednesday of each month)"
    schedule: {frequency: monthly}
  - offer: "Meeting (4th Thursday of the month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://networkofentrepreneurialwomen.com/calendar/
socials:
  - https://www.facebook.com/PositivelyNEW
  - https://www.twitter.com/PositivelyNEW
  - https://www.pinterest.com/thenetworkofent
  - https://www.youtube.com/channel/UC1a0tBkNiJOf3YgDAjzqIRA
  - https://www.linkedin.com/groups/4007254/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://networkofentrepreneurialwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://networkofentrepreneurialwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Atlanta Black Chambers — Women's League
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://atlantablackchambers.org/women-league/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Business Strategy: Think Tank (Members Only)"
    kind: program-fee
    amount: 0
    includes: "Listed as FREE"
    basis: claimed
  - name: "Business Development"
    kind: program-fee
    amount: 0
    includes: "Listed as FREE"
    basis: claimed
offer_schedules:
  - offer: "Women's Monthly Virtual Meetings"
    schedule: {frequency: monthly}
  - offer: "Annual Tea"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/atlanta-black-chambers-12165027248
  - platform: own-site
    url: https://atlantablackchambers.org/calendar-of-events/
socials:
  - https://www.linkedin.com/company/abc-womens-league/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.eventbrite.com/cc/abc-south-metro-4442563 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://atlantablackchambers.org/women-league/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://atlantablackchambers.org/women-league/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Atlanta's Rising Women (ARW)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.atlrisingwomen.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 99
    period: year
    includes: "'Join for $99/year'; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.atlrisingwomen.com/upcomingevents
cost_terms:
  refund_note: "Cancel anytime from the profile's Subscriptions page or by emailing the organization."
socials:
  - https://www.instagram.com/atlrisingwomen
  - https://www.facebook.com/atlrisingwomen
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.atlrisingwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.atlrisingwomen.com/join-arw (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.atlrisingwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Entrepreneurship Initiative (WEI), Atlanta
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://weiatlanta.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Incubator cohort"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "Began as a 15-month incubator"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.youtube.com/@Wei_atlanta
```
- **Note:** Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://weiatlanta.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### FemCity — Atlanta chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://femcity.com/atlanta/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Local Membership"
    kind: dues-tier
    amount: 15.99
    currency: USD
    period: month
    includes: "Free 30-day trial, then $15.99/month USD; events included"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
  refund_note: "Cancel in the FemCity account at least 72 hours before renewal."
offer_schedules:
  - offer: "Monthly chapter events"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://femcity.com/events-1
  - platform: own-site
    url: https://femcity.com/atlanta/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://femcity.com/atlanta/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://femcity.com/online-memberships (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Latinas Rise
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://latinasrise.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Program"
    kind: program-fee
    amount: 0
    includes: "'Investment: FREE'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://latinasrise.org/events/
socials:
  - https://www.instagram.com/latinas_rise
  - https://www.facebook.com/profile.php?id=100092617291456
  - https://www.linkedin.com/company/latinas-rise-inc/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://latinasrise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://latinasrise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Gwinnett Women's Chamber of Commerce
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://gwinnettwomenschamber.com/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
price_tiers:
  - name: "SheRocks Diamond Monthly"
    kind: dues-tier
    amount: 35
    period: month
    includes: "One Year Membership paid monthly; currency not stated"
    basis: claimed
  - name: "SheRocks Rubies"
    kind: dues-tier
    amount: 75
    period: year
    includes: "For girls ages 12-21; currency not stated"
    basis: claimed
  - name: "SheRocks Emeralds"
    kind: dues-tier
    amount: 250
    period: year
    includes: "For Officials or Nonprofits; currency not stated"
    basis: claimed
  - name: "SheRocks Diamonds"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page claims 30 annual events (community's own claim). Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Georgia Black Women's Chamber of Commerce (GBWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://georgiablackwomenchamber.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://georgiablackwomenchamber.com/events/
```
- **Note:** Page describes a recurring weekend marketplace, Financial Freedom Fridays and mentorship; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://georgiablackwomenchamber.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### ABWA Atlanta Area Council
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://aacabwa.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Chapter annual dues (leagues)"
    kind: dues-tier
    amount: 125
    period: year
    includes: "Leagues in good standing nationally; currency not stated"
    basis: claimed
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://aacabwa.org/meetings/calendar/
socials:
  - https://www.facebook.com/groups/AACABWA
```
- **Note:** League and associate membership applications are linked. This dues amount is for leagues, not individuals.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://aacabwa.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://aacabwa.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's High Tech Coalition (WHTC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenshightech.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenshightech.org/programming
socials:
  - https://www.twitter.com/WomensHighTech
  - https://www.linkedin.com/company/womenshightech/
  - https://www.instagram.com/womenshightech
```
- **Note:** Homepage shows navigation only; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenshightech.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.womenshightech.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NAWBO Greater DC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nawbodc.com/home/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "Monthly Virtual Coffee"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "FREE Monthly NAWBO Greater DC Virtual Coffee"
    basis: claimed
  - name: "New Members Orientation"
    kind: event-ticket
    amount: 0
    includes: "Free; shown as $ 0.00"
    basis: claimed
offer_schedules:
  - offer: "Monthly Virtual Coffee (2nd Thursday each month)"
    schedule: {frequency: monthly}
  - offer: "Monthly Neighborhoods (3rd Friday each month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.nawbodc.com/home/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Arlington Chamber of Commerce — Women in Business Series
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.arlingtonchamber.org/women-in-business.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.arlingtonchamber.org/events.html
```
- **Note:** Page shows no prices or dated series events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.arlingtonchamber.org/women-in-business.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Maryland Women's Business Center (MWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://marylandwbc.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Upcoming events list shows '16 Dec, 2026' without an event title or link, so it is not counted. Free documents are mentioned.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://marylandwbc.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women's Business Center of Northern Virginia (WBC NoVa)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wbcofnova.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "On-demand webinars"
    schedule: {frequency: on-demand}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wbcofnova.org/events/?ical=1
  - platform: own-site
    url: https://wbcofnova.org/events?nocache=
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wbcofnova.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Washington, DC Women's Business Center (DCWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ncrc.org/dcwbc-2/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "1-on-1 counseling"
    kind: program-fee
    amount: 0
    includes: "'FREE 1-ON-1 COUNSELING'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://ncrc.org/events/?ical=1
socials:
  - https://www.facebook.com/TheDCWBC
  - https://www.twitter.com/thedcwbc
  - https://www.instagram.com/thedcwbc
  - https://www.pinterest.com/dcwbc
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ncrc.org/dcwbc-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ncrc.org/dcwbc-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Montgomery Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://montgomerywomen.org/ (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Listed events are in January through March 2027, outside the events window.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://montgomerywomen.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women of Prince George's (WPG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenofpg.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womenofpg.com/events/
  - platform: own-site
    url: https://womenofpg.com/upcoming-events/
next_event:
  date: 2027-01-29
  url: https://womenofpg.com/events/jump-start-your-business-government-procurement-seminar/
  title: "Jump Start Your Business Government Procurement Seminar"
socials:
  - https://www.facebook.com/WomenofPrinceGeorges
  - https://www.instagram.com/womenofprincegeorges
  - https://x.com/womenofpgeorges
```
- **Note:** Homepage shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://womenofpg.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://womenofpg.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://womenofpg.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### International Women's Forum of Washington D.C. (IWF-DC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.iwfdc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.iwfdc.org/events/
socials:
  - https://www.facebook.com/iwf.dc
  - https://www.instagram.com/iwfdc
  - https://www.linkedin.com/company/iwf-dc/
```
- **Note:** Mentions an information session for the 2027 retreat. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.iwfdc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.iwfdc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women In Product — Washington, DC chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/washington-dc/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter; no prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/washington-dc/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### AI-Powered Women — Washington, D.C. chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.aipoweredwomen.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page describes the 2026 Conference without a date. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed.

### South Riding Women In Business (SRWB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://srwb.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/88156607430
  - https://www.instagram.com/southridingwomeninbusiness
```
- **Note:** The $20.00 amount is a donation option for scholarships, not a price. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://srwb.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Loudoun Chamber — Business Women of Loudoun Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.loudounchamber.org/business-women-of-loudoun/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Committee meetings (1st Friday of each month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.loudounchamber.org/events/
next_event:
  date: 2027-02-05
  url: https://www.loudounchamber.org/community-leadership-awards/
  title: "Annual Meeting & Community Leadership Awards"
```
- **Note:** All guests are welcome. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.loudounchamber.org/business-women-of-loudoun/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.loudounchamber.org/events/policymaker-january-committee-meeting/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Boolean Girl
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://booleangirl.org/clubhouse (official-site, verified_by: assistant)
```yaml
top_career_stage: student
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
  refund_note: "Payments, less the non-refundable $50 deposit, are refundable up to 2 weeks before camp starts; after May 1, registration can be rescheduled or transferred."
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://booleangirl.org/events?hsLang=en
  - platform: own-site
    url: https://booleangirl.org/events
socials:
  - https://www.linkedin.com/company/boolean-girl-1/
  - https://www.instagram.com/booleangirl
  - https://www.facebook.com/booleangirl
  - https://www.twitter.com/BooleanGirlProj
```
- **Note:** Audience is girls and other underrepresented youth. 'At the Arlington Clubhouse you can always try the first week for free'; a Free Trial Offer is available at checkout. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://booleangirl.org/clubhouse (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://booleangirl.org/policies (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://booleangirl.org/clubhouse (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Design Like a Girl Mentor Program (Washington Architectural Foundation / AIA DC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://dcarchcenter.org/program/design-girl-program (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Design Like a Girl Mentor Program"
    kind: program-fee
    amount: 125
    includes: "'The cost of the program is $125.'; currency not stated"
    basis: claimed
access:
  join_route: application
  capacity: 12
offer_schedules:
  - offer: "Design Like a Girl Mentor Program"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "Four full mentoring days on Fridays during DCPS days off, 2026-2027 school year"
      cohort_size: 12
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Students ages 11-14 identifying as girls. Registration deadline extended to October 26, 2026.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Girls Inc. of the Washington, DC Metropolitan Area
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.girlsincdc.org/programs/summer-programs (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.girlsincdc.org/events
socials:
  - https://www.facebook.com/GirlsIncDC
  - https://www.twitter.com/GirlsIncDC
  - https://www.instagram.com/girlsincdc
  - https://www.linkedin.com/company/girls-inc-dc/
```
- **Note:** Summer programs page; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.girlsincdc.org/programs/summer-programs (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.girlsincdc.org/programs/summer-programs (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Technology (WiT, LA), Los Angeles County
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wit.lacounty.gov/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "PM training for government employees"
    kind: program-fee
    amount: 0
    includes: "Free PM training; 11 classes"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Culver City Chamber of Commerce — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.culvercitychamber.com/home/women-in-business/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Women In Business event"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.culvercitychamber.com/events/calendar
```
- **Note:** Page names the 9th Annual Women In Business event without a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.culvercitychamber.com/home/women-in-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### DemoChicks
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://demochicks.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://demochicks.org/events
socials:
  - https://www.facebook.com/demochicks
  - https://www.instagram.com/demochicks
```
- **Note:** Page names Build Girls Up, Scholarship Program 2026 and Breaking Barriers 2026; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://demochicks.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://demochicks.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Long Beach Women for Good
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.grapevine.org/join/long-beach (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Amounts shown relate to charitable giving, not prices. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Burbank BPW Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bpwcal.org/burbank-club/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Club meetings (usually 2nd Thursday of every month)"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://bpwcal.org/events-listing/
socials:
  - https://www.facebook.com/BurbankBPW
  - https://www.facebook.com/Burbank-Business-and-Professional-Women-248691045986787
```
- **Note:** Mentions Beverly Hills, Sunday May 3rd, 2026, without an event title or link, so it is not counted.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://bpwcal.org/burbank-club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://bpwcal.org/burbank-club/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ABWA Wind Song Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.abwa-windsong.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.abwa-windsong.com/events
```
- **Note:** Page shows 2026 award recognitions; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.abwa-windsong.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### WESOS Chicago
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (robots.txt disallows all paths: Disallow: /). Not opened.
- **Event backfill (2026-12-27):** terms-skip (wesosnetwork.com). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (wesosnetwork.com). Site not opened.

### HER Founders Circle (Chicago Women Entrepreneurs Community)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Meetup bans automated access). Not opened.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/chicago-women-entrepreneurs-community/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/chicago-women-entrepreneurs-community/ (event-listing, verified_by: none; checked 2026-12-25; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### Chicagoland Women in Technology Meetup
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Meetup bans automated access). Not opened.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/chicagoland-women-in-technology-meetup/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/chicagoland-women-in-technology-meetup/ (event-listing, verified_by: none; checked 2026-12-25; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### Women's Business League — Atlanta Brookhaven/Chamblee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womensbusinessleague.com/chapters/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womensbusinessleague.com/events
```
- **Note:** Chapters page lists member profiles; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womensbusinessleague.com/chapters/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### DCFemTech (The D.C. Women in Tech Collective)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.dcfemtech.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://dcfemtech.com/events
  - platform: Meetup
    url: http://www.meetup.com/dc-pyladies/
socials:
  - https://www.twitter.com/dcfemtech
  - https://github.com/dcfemtech
```
- **Note:** Page shows no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.dcfemtech.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://dcfemtech.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Greater Washington Women's Network (GWWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.gwwn.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage shows navigation only; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women Who Do Data (W2D2)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.w2d2.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 0
    includes: "'No membership dues or paywalls'"
    basis: claimed
access:
  join_route: application
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-27
      title: "PRISM 2027 Research Project Spotlights + Q&A Session 2"
      url: https://www.w2d2.org/all-events/prism-2027a-qa2
event_platforms:
  - platform: own-site
    url: https://www.w2d2.org/events
next_event:
  date: 2026-12-27
  url: https://www.w2d2.org/all-events/prism-2027a-qa2
  title: "PRISM 2027 Research Project Spotlights + Q&A Session 2 — W2D2"
socials:
  - https://www.linkedin.com/company/womenwhododata/
  - https://www.instagram.com/womenwhododata
  - https://medium.com/@womenwhododata
  - https://www.youtube.com/@WomenWhoDoData
```
- **Note:** 'Apply to our flagship PRISM AI Safety Research Fellowship.'
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.w2d2.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.w2d2.org/all-events/prism-2027a-qa2 (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.w2d2.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Inclusive Tech Coalition
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://inclusivetechcoalition.com (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.twitter.com/inclusivetechcoalition
  - https://github.com/inclusivetechcoalition
```
- **Note:** Homepage shows mission only; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://inclusivetechcoalition.com (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### UpWiSE (Upstate Women in Software Engineering)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://upwisesc.org (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/upwisesc
next_event:
  date: 2027-01-19
  url: https://luma.com/pn36gl99
  title: "UpWiSE Quarterly Community Meeting (Virtual)"
socials:
  - https://github.com/UpstateWomenInSoftwareEngineering
  - https://www.linkedin.com/groups/13069092/
  - https://www.facebook.com/upwisesc
  - https://x.com/UpWiSESC
  - https://www.instagram.com/upwisesc
  - https://bsky.app/profile/upwise.bsky.social
```
- **Note:** Page describes workshops, projects and mentorship; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://upwisesc.org (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/upwisesc (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 6 social accounts.
- **Source:** https://upwisesc.org (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Coders Inclusive Org (WCIO), San Diego
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womencoders.tech (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womencoders.tech/events.html
  - platform: Meetup
    url: https://www.meetup.com/women-coders-inclusive-organization/
socials:
  - https://www.linkedin.com/company/women-coders-san-diego/
```
- **Note:** Page describes regular meetups, workshops and speaker events; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://womencoders.tech (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://womencoders.tech (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### REFACTR.TECH
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://refactr.tech/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meetups"
    schedule: {frequency: monthly}
  - offer: "Monthly code-reading session"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://refactr.tech/events
  - platform: Meetup
    url: https://www.meetup.com/refactr-tech/
  - platform: Meetup
    url: https://www.meetup.com/atlantajavascript
  - platform: Meetup
    url: https://www.meetup.com/react-atl
  - platform: Luma
    url: https://luma.com/user/REFACTR_TECH
next_event:
  date: 2027-01-12
  city: "Atlanta"
  url: https://luma.com/2jr7ic52
  title: "Building AI Agents You Can Trust"
socials:
  - https://www.youtube.com/@refactrtech
  - https://www.linkedin.com/company/refactr-tech/
  - https://bsky.app/profile/refactr.tech
  - https://www.instagram.com/refactrtech
```
- **Note:** Listed events are in January 2027, outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://refactr.tech/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/2jr7ic52 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://refactr.tech/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Thrive-WiSE (formerly CodeChix)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.thrive-wise.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.thrive-wise.org/events-programs/
socials:
  - https://www.linkedin.com/company/thrive-wise/
  - https://www.youtube.com/channel/UC8cwBUfcgcfrmdrBMzyirDg
```
- **Note:** Page describes group and 1:1 mentorship; no prices or dated events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.thrive-wise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.thrive-wise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Dreamers & Doers
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.dreamersdoers.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  selective: selective
offer_schedules:
  - offer: "Membership cohorts (four times a year)"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/dreamersdoers
  - https://www.linkedin.com/company/dreamersdoers/
```
- **Note:** 'Only admits a select number of new members four times a year.' No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.dreamersdoers.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Technology Slack group (WiT Chat)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://witchat.github.io/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: invite-only
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://womenintech.slack.com/
```
- **Note:** 'The Slack is currently invite-only while we make some changes to how we do things.'
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://witchat.github.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girl Develop It (GDI)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girldevelopit.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Virtual Hackathon"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girldevelopit.com/events/
socials:
  - https://join.slack.com/t/girldevelopit-z553572/shared_invite/zt-kl7e5zuu-FaWJeU7ecXksoZp7rK1BjA
  - https://www.twitter.com/girldevelopit
  - https://www.facebook.com/girldevelopit
  - https://www.instagram.com/girldevelopit
  - https://www.linkedin.com/company/girl-develop-it/
  - https://www.youtube.com/channel/UCJ1eFK1yld6ovBHakju7kSA
  - https://medium.com/@girldevelopit
```
- **Note:** Describes programs as affordable; no prices shown. Dated items are articles.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://girldevelopit.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 7 social accounts.
- **Source:** https://girldevelopit.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girl Geek X (formerly Bay Area Girl Geek Dinners)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlgeek.io/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Joining Girl Geek X"
    kind: dues-tier
    amount: 0
    includes: "'Join Girl Geek X – it's FREE!'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girlgeek.io/attend/
socials:
  - https://www.facebook.com/girlgeekx
  - https://www.threads.com/@girlgeekx
  - https://www.instagram.com/girlgeekx
```
- **Note:** Dated items are articles and posts, not events.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://girlgeek.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://girlgeek.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women 2.0
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://women2.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.twitter.com/women2
  - https://www.facebook.com/women2
  - https://www.instagram.com/women2dot0
```
- **Note:** Page describes weekly founder pitches to investors, stated for 2020. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://women2.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### She's Geeky
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://shesgeeky.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page describes a Human + Tech Week partner event without a date. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://shesgeeky.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Double Union
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://doubleunion.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Membership dues (sliding scale)"
    kind: dues-tier
    includes: "Sliding scale between $0-100 per month; currency not stated"
    basis: claimed
access:
  join_route: application
  selective: selective
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/4669919199
socials:
  - https://www.instagram.com/doubleunionsf
  - https://www.facebook.com/doubleunion
  - https://sfba.social/@doubleunion
```
- **Note:** 'Members join through an application and voting process.' Visitors outside public events must be the invited guest of a member.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://doubleunion.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://doubleunion.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Leading Women in Technology (LWT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://lwtleadership.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "WILpower Program"
    schedule: {frequency: annual}
    program_structure:
      duration: "Eight monthly workshops"
      meeting_frequency: monthly
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://lwtleadership.org/community-events
socials:
  - https://www.linkedin.com/company/lwtleadership/
  - https://www.facebook.com/LWTLeadership
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://lwtleadership.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://lwtleadership.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Techtonica
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://techtonica.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Intro workshops"
    kind: program-fee
    amount: 0
    includes: "'Techtonica conducts free intro workshops.'"
    basis: claimed
access:
  join_route: application
  selective: selective
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/techtonica-11297022451
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/11297022451
next_event:
  date: 2027-01-19
  url: https://www.eventbrite.com/e/techtonicas-javascript-study-group-night-tickets-1106007812139
  title: "Techtonica's JavaScript Study Group Night"
socials:
  - https://www.linkedin.com/company/techtonica/
  - https://www.twitter.com/TechtonicaOrg
  - https://www.instagram.com/TechtonicaOrg
  - https://www.youtube.com/channel/UCZHRjd_jS91oEj0ecJ0kZsg
```
- **Note:** Participants go through a 'rigorous application process'. Listed date January 19, 2027 is outside the events window. Testimonials ignored.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://techtonica.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.eventbrite.com/e/techtonicas-javascript-study-group-night-tickets-1994847217728 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://techtonica.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### TechLadies (hiretechladies.com)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Tech Ladies bans automated access). Not opened.
- **Event backfill (2026-12-27):** terms-skip (hiretechladies.com). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (hiretechladies.com). Site not opened.

### Systers (AnitaB.org)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: AnitaB.org is on the ban list). Not opened.
- **Event backfill (2026-12-27):** terms-skip (anitaborg.org). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (anitaborg.org). Site not opened.

### Watermark
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.wearewatermark.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women in Hardware
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** http://www.womeninhardware.io/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: http://www.womeninhardware.io/new-events
  - platform: own-site
    url: http://www.womeninhardware.io/new-events/2021/women-in-hardware-blending-agriculture-robotics-and-biology
socials:
  - https://www.instagram.com/_womeninhardware
```
- **Note:** Page describes the community; no prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** http://www.womeninhardware.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** http://www.womeninhardware.io/new-events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** http://www.womeninhardware.io/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Frontend Queens
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.frontendqueens.com/ (official-site, verified_by: assistant; direct request returned almost no text, read through the page reader)
```yaml
offer_schedules:
  - offer: "Online bi-weekly challenges"
    schedule: {frequency: biweekly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page says 'Join our bi-weekly challenges'. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### CLAIRE (Cloud and AI Resource Exchange for Women in Technology)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: ConnectionError) on http://www.clairecommunity.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: ConnectionError). Other attempts: https://clairecommunity.org/ (unreachable: SSLError); http://clairecommunity.org/ (unreachable: ConnectionError). No socials added.

### Women Who <Software> (Boulder/Denver)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://github.com/women-who-software (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly Tech Night"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://github.com/resources/events
  - platform: own-site
    url: https://github.com/resources/events?page=1
next_event:
  date: 2027-01-06
  url: https://github.registration.goldcast.io/webinar/999cafa0-095e-444e-8521-de22c760b476
  title: "Building the agentic SDLC"
socials:
  - https://github.com/women-who-software
  - https://github.com/why-github
  - https://www.instagram.com/women_who_software
```
- **Note:** GitHub organization page lists a monthly-tech-night repository.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://github.com/women-who-software (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://github.com/resources/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://github.com/women-who-software (official-social, verified_by: none; checked 2026-12-25; supports: socials)
- **Source:** https://github.com/women-who-software (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girls in Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://girlsintech.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.girlsintech.org/ (unreachable: SSLError); http://girlsintech.org/ (unreachable: ConnectionError); http://www.girlsintech.org/ (unreachable: ConnectionError). No socials added.

### Women in Wireless
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (the domain now serves unrelated content, not the community). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Official site could not be used (the recorded address now shows a parked, default or unrelated site). No socials added.

### Write/Speak/Code
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (the listed URL redirects to an unrelated login page; page reader could not read the site). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Official site could not be used (the recorded address now shows a parked, default or unrelated site). No socials added.

### Ladies, Wine & Design
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 503, by direct request and page reader). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 503) on http://ladieswinedesign.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 503). Other attempts: https://www.ladieswinedesign.com/ (HTTP 503); http://www.ladieswinedesign.com/ (HTTP 503). No socials added.

### Women Who Go
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 503, by direct request and page reader). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots HTTP 500) on https://www.womenwhogo.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots HTTP 500). Other attempts: https://womenwhogo.org/ (robots HTTP 503); http://www.womenwhogo.org/ (robots HTTP 503); http://womenwhogo.org/ (robots HTTP 503). No socials added.

### Elpha
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader timed out). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.elpha.com; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://elpha.com/ (unreachable: SSLError); http://www.elpha.com/ (robots-blocked: HTTP 403). No socials added.

### Mother Coders
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (the domain now shows a hosting default page, not the community). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Official site could not be used (the recorded address now shows a parked, default or unrelated site). No socials added.

### HealthTechWomen (SF)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Rewriting the Code (RTC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rewritingthecode.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: early-career
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 0
    includes: "'Join Now For Free'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://rewritingthecode.org/events
next_event:
  date: 2027-03-09
  city: "Paris"
  url: https://rewritingthecode.org/events/
  title: "2027 Spring Insight - Global Markets Paris, France"
socials:
  - https://www.facebook.com/rewritingthecode
  - https://www.instagram.com/rewritingthecode
  - https://www.tiktok.com/@rewritingthecode
  - https://www.linkedin.com/company/rewriting-the-code/
  - https://www.youtube.com/c/RewritingTheCode
```
- **Note:** Page describes students and early-career professionals.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://rewritingthecode.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://rewritingthecode.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://rewritingthecode.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### TechGirlz
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.techgirlz.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Workshop materials"
    kind: program-fee
    amount: 0
    includes: "Free technology workshop materials for girls"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.techgirlz.org/workshops
```
- **Note:** Audience is middle school girls. Claims more than 41,000 girls reached (community's own claim).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.techgirlz.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Step Up
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.suwn.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Mentorship for high school girls"
    kind: program-fee
    amount: 0
    includes: "'Free mentorship for high school girls'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.suwn.org/events/
socials:
  - https://www.linkedin.com/company/stepupwomensnetwork/
  - https://www.instagram.com/stepupwomensnetwork
  - https://www.tiktok.com/@stepupwomensnetwork
  - https://www.facebook.com/stepupwomensnetwork
  - https://www.youtube.com/channel/UCcIS-8fiCZ4GtSJU6FbwgxA
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.suwn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.suwn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WiDS Worldwide (Women in Data Science)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.widsworldwide.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.widsworldwide.org/events/
  - platform: own-site
    url: https://community.widsworldwide.org/events
socials:
  - https://www.facebook.com/WiDSWorldwide
  - https://www.linkedin.com/company/women-in-data-science-wids-at-stanford-university/
  - https://www.youtube.com/channel/UCbyzlQEnV1_MYM4Cbp_7eWg
  - https://www.instagram.com/widsworldwide
  - https://www.twitter.com/WiDS_Worldwide
```
- **Note:** Page describes programs from students to professionals; dated items are videos and posts. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.widsworldwide.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.widsworldwide.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### PyLadies
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://pyladies.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://github.com/pyladies
  - https://www.facebook.com/pyladies
  - https://www.instagram.com/pyladies_global
  - https://www.linkedin.com/company/pyladies-global/
  - https://www.twitter.com/pyladies
```
- **Note:** Dated items are award announcements and posts. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://pyladies.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### R-Ladies+ (formerly R-Ladies)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rladies.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://rladies.org/events/
socials:
  - https://bsky.app/profile/rladies.org
  - https://hachyderm.io/@RLadiesGlobal
  - https://www.instagram.com/rladiesglobal
  - https://github.com/rladies
  - https://www.youtube.com/channel/UCDgj5-mFohWZ5irWSFMFcng
  - https://bsky.app/profile/weare.rladies.org
  - https://www.linkedin.com/company/rladies/
```
- **Note:** Dated items on the homepage are news and blog posts (Mar 29, 2026 and Apr 8, 2026), not events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://rladies.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 7 social accounts.
- **Source:** https://rladies.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Django Girls
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://djangogirls.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Django Girls workshop"
    kind: event-ticket
    amount: 0
    includes: "'Django Girls organize free Python and Django workshops'"
    basis: claimed
offer_schedules:
  - offer: "One-day programming workshop"
    schedule: {frequency: irregular}
    program_structure:
      duration: "one-day"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://djangogirls.org/en/events/
socials:
  - https://www.patreon.com/djangogirls
  - https://www.facebook.com/djangogirls
  - https://www.twitter.com/djangogirls
  - https://github.com/djangogirls
```
- **Note:** Upcoming events listed are all in 2027, outside the events window. Impact figures on the page are the community's own claim and are not recorded as outcomes. Patreon amounts are donations, not prices.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://djangogirls.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://djangogirls.org/en/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Rails Girls
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://railsgirls.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://railsgirls.com/events.html
  - platform: Facebook Events
    url: https://www.facebook.com/events/594087341069509/permalink/597197880758455/
socials:
  - https://www.twitter.com/railsgirls
  - https://www.facebook.com/railsgirls
```
- **Note:** Upcoming Events section lists no dated events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://railsgirls.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://railsgirls.com/events.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://railsgirls.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### RailsBridge
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** http://www.railsbridge.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "RailsBridge workshop"
    kind: event-ticket
    amount: 0
    includes: "'RailsBridge workshops are a free and fun way to get started or level up with Rails, Ruby, and other web technologies.'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Upcoming events are on Bridge Troll, which was not opened. No dated events on this page.
- **Event backfill (2026-12-27):** Failed to load (robots HTTP 500) on http://www.railsbridge.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots HTTP 500). Other attempts: https://railsbridge.org/ (robots HTTP 500); http://railsbridge.org/ (robots HTTP 500). No socials added.

### ACM-W
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://women.acm.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://women.acm.org/events/
socials:
  - https://www.facebook.com/women.acm.org
  - https://www.twitter.com/officialacmw
  - https://www.linkedin.com/company/acm-w-acms-women-in-computing/
  - https://www.instagram.com/acmwomen
```
- **Note:** Page states 'ACM-W has 51,277 global members and 179 global chapters as of December 2026' (community's own claim). Dated items are newsletter archive months and posts, not events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://women.acm.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://women.acm.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Technovation
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.technovation.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Technovation programs"
    kind: program-fee
    amount: 0
    includes: "'Technovation is free for every builder who joins'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://x.com/technovation
  - https://www.linkedin.com/company/technovation/
  - https://www.instagram.com/technovationglobal
  - https://www.facebook.com/technovationglobal
```
- **Note:** Audience starts with young builders; page says the path runs from a first prototype at 12. '$250 puts a young builder through our fl...' is a donation appeal, not a price. Impact figures are the community's own claim.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.technovation.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### DIY Girls
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://diygirls.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Programs named: Summer Camp for youth ages 10-13, Invent Girls (high school), and GANAS for alumni moving into higher education and early careers. Fundraising text says it aims to 'keep STEM opportunities free'; that is not a stated program price, so no price is recorded. No dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://diygirls.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### blackcomputeHER
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://blackcomputeher.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "CEO Series, all four workshops, early registration"
    kind: program-fee
    amount: 100
    includes: "'$100 for all four through Jan 3 (then $200)'; currency not stated; series is in 2027"
    basis: claimed
  - name: "CEO Series, all four workshops, after early registration"
    kind: program-fee
    amount: 200
    includes: "'then $200'; currency not stated"
    basis: claimed
  - name: "CEO Series, one workshop, early rate"
    kind: event-ticket
    amount: 25
    includes: "'or $25 per workshop'; currency not stated"
    basis: claimed
  - name: "CEO Series, one workshop"
    kind: event-ticket
    amount: 50
    includes: "'or $50 per workshop'; currency not stated. The banner also says '$50 each'."
    basis: claimed
offer_schedules:
  - offer: "blackcomputeHER Conference"
    schedule: {frequency: irregular}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-06
      title: "(Ended) 2026 Leadership Intensive, November 6-8, Atlanta"
      url: https://blackcomputeher.org/
      city: "Atlanta"
next_event:
  date: 2027-01-30
  url: https://blackcomputeher.org/ceo.html
  title: "The CEO Series"
cost_terms:
  refund_note: "Cancel membership at any time through the membership platform or by email; cancellation takes effect at the end of the current billing period."
```
- **Note:** Conference is 'now held every two years', which has no frequency value, so irregular is recorded. '(Ended) Pivot Playbook Workshop, November 14, Virtual' has no year, so it is not counted. CEO Series dates are in 2027, outside the window. Membership opens to everyone in 2027; no membership price is shown. Banner says '$50 each' while the rates text says '$25 per workshop' early and '$50 per workshop' later; both amounts are recorded.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event, event city, cost_terms.
- **Source:** https://blackcomputeher.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event, events_12m)
- **Source:** https://blackcomputeher.org/terms/ (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Black Women in Computational Biology (BWCB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.blackwomencompbio.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "BWCB membership"
    kind: dues-tier
    amount: 0
    includes: "'FREE MEMBERSHIP'"
    basis: claimed
access:
  join_route: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.blackwomencompbio.org/events
socials:
  - https://www.linkedin.com/company/blackwomencompbio/
  - https://www.twitter.com/blkwomencompbio
  - https://www.youtube.com/channel/UCEg1YidQQR6I6N7ZNh5US9g
  - https://www.instagram.com/bwcompbio
  - https://open.spotify.com/show/2OlpZmBz8oZ0InwAs4AtYK
  - https://www.facebook.com/profile.php?id=100092159764999
  - https://www.tiktok.com/@blkwomencompbio
```
- **Note:** 'Open to Black women in the field.' Member highlights name individuals; names ignored. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.blackwomencompbio.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 7 social accounts.
- **Source:** https://www.blackwomencompbio.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girl Security
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://girlsecurity.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/girl-security/
  - https://www.instagram.com/girlsecurity_
```
- **Note:** Audience is girls and young women. Latest news items are announcements (November 3, 2026 and July 31, 2026), not events. Impact figures are the community's own claim. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://girlsecurity.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Technolochicas
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://technolochicas.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/Technolochicas
  - https://www.instagram.com/Technolochicas
  - https://www.twitter.com/Technolochicas
  - https://www.youtube.com/channel/UC2hfDm4kps5PmbCLnEWSE_g
```
- **Note:** Focus is mainly Latina women and young minds in STEM. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://technolochicas.org/about (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Kansas City Women in Technology
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://kcwomenintech.org (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://kcwomenintech.org/events/
```
- **Note:** Site has a Membership Application link. Testimonials ignored. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://kcwomenintech.org (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Women in Machine Learning (WiML)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wiml.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Mentorship Program"
    schedule: {frequency: annual}
    program_structure:
      duration: "yearlong"
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wiml.org/events
socials:
  - https://join.slack.com/t/wimlcommunity/shared_invite/zt-4jkogpr6q-ipojoGSYJ2DZq69vCTBOcw
  - https://bsky.app/profile/wimlworkshop.bsky.social
  - https://www.linkedin.com/company/women-in-machine-learning/
  - https://www.instagram.com/womeninmachinelearning
  - https://x.com/WiMLworkshop
```
- **Note:** 'We run yearlong mentorship programs'. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wiml.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.wiml.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Big Data (WiBD)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womeninbigdata.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page describes a global mentoring program and 50 chapters. No prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.womeninbigdata.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women in HPC (WHPC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womeninhpc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://womeninhpc.org/events
socials:
  - https://join.slack.com/t/womeninhpc/shared_invite/zt-36esrxeok-B6qmn7hEeEdlk6_uB1L2Lw
  - https://www.linkedin.com/company/women-in-hpc/
```
- **Note:** 'Currently we have no events planned'. Latest news includes Dec 15, 2026 partnership news, not an event. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://womeninhpc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://womeninhpc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### XR Women
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.xrwomen.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/xrwomenglobal
  - https://www.linkedin.com/company/xr-women/
  - https://www.youtube.com/@xrwomen
```
- **Note:** 'Become a supporter with a minimum $50 donation' is a donation, not a price. Testimonials ignored. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.xrwomen.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### she256
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://she256.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://she256.org/events
socials:
  - https://discord.gg/BxFuV8DX6R
  - https://www.facebook.com/she256
  - https://www.twitter.com/she_256
  - https://www.instagram.com/she256_
  - https://www.youtube.com/channel/UC0KgRx2bbJiLX-01QR53S6g
  - https://medium.com/she-256
```
- **Note:** Mentorship is described for 'a professional and young student or ear...' participant. Discord invite is a community link, not an invite-only join rule. Upcoming Events section lists no dated events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://she256.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 6 social accounts.
- **Source:** https://she256.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### SheFi
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.shefi.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Digital Assets Cohort"
    schedule: {frequency: cohort-based}
access:
  waitlist: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.shefi.org/event
  - platform: own-site
    url: https://www.shefi.org/vibe-code-yourself
  - platform: Luma
    url: https://luma.com/shefisummit
```
- **Note:** 'Join the AI Cohort waitlist' is shown. Free AI Class is named, but no price is stated for the cohorts. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.shefi.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.shefi.org/event (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### All Raise
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.allraise.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.allraise.org/events
socials:
  - https://medium.com/allraise
  - https://www.twitter.com/AllRaise
  - https://www.instagram.com/allraiseorg
  - https://www.linkedin.com/company/allraise/
```
- **Note:** Donation amounts ($10, $20, $50, $100) are not prices. Page names All Raise VC Summit 2026 without a date. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.allraise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.allraise.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women Who Test
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenwhotest.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womenwhotest.com/calendar/
  - platform: own-site
    url: https://www.womenwhotest.com/events
socials:
  - https://www.facebook.com/womenwhotest
  - https://www.twitter.com/womenwhotest
```
- **Note:** Events widget says 'Current Month' and 'No Events'. Testimonials ignored. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womenwhotest.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.womenwhotest.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Association for Women in Computing (AWC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** http://www.awc-hq.org/home.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Copyright 2011. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### SWITCH (formerly Women 2.0)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://switchthefuture.com/about/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/switchthefuture/
  - https://www.instagram.com/switchthefuture
  - https://www.threads.net/@switchthefuture
  - https://x.com/switchthefuture
  - https://www.facebook.com/SwitchFuture
```
- **Note:** Page describes founder coaching and angel investing, and a fully virtual accelerator in its history. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://switchthefuture.com/about/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Long Beach Women in Tech
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://longbeachwomenintech.org; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.longbeachwomenintech.org/ (unreachable: SSLError); http://longbeachwomenintech.org/ (unreachable: ConnectionError); http://www.longbeachwomenintech.org/ (unreachable: ConnectionError). No socials added.

### Athena.LA
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader timed out). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: ReadTimeout) on https://www.athena.la/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: ReadTimeout). Other attempts: https://athena.la/ (unreachable: ReadTimeout); http://www.athena.la/ (unreachable: ConnectionError); http://athena.la/ (unreachable: ConnectionError). No socials added.

### Black Women in Technology LA; Pasadena Women in Technology; WomenCode in SoCal; Women in Software Engineering (LA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Long Island Center for Business & Professional Women (LI Center)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.licenter.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-19
      title: "Resilience & the AI Muscle: A Hands-On Workshop for Women Business Owners and Professionals"
      url: https://www.licenter.org/
    - date: 2026-10-29
      title: "Monster Mash Networking Cocktail Party"
      url: https://www.licenter.org/
    - date: 2026-09-16
      title: "What Sales Winners Do Differently Featuring Barbara Fonti"
      url: https://www.licenter.org/
event_platforms:
  - platform: own-site
    url: https://www.licenter.org/events
socials:
  - https://www.instagram.com/longislandcenter
  - https://www.facebook.com/licenter
```
- **Note:** Page says '20+ Annual Events'. January 28, 2027 event is outside the window. A Refund Policy link is present; terms were not on this page. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.licenter.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.licenter.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Babes In Business Long Island
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.babesinbusinessli.com (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Trailblazer yearly membership"
    kind: dues-tier
    amount: 400
    period: year
    includes: "'400$' and 'Every year'; currency not stated; 20% off Babes In Business events"
    basis: claimed
  - name: "Empire Builder yearly membership"
    kind: dues-tier
    amount: 750
    period: year
    includes: "'750$' and 'Every year'; currency not stated; 30% off all Babes ticketed events"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-09-01
  city: "Bay Shore"
  url: https://www.babesinbusinessli.com/events/amplify-2027-align-success-on-your-own-terms
  title: "AMPLIFY 2027 | ALIGN: Success on Your Own Terms"
cost_terms:
  refund_note: "Submit the Cancellation Request Form at least 30 days before the card processing date; cancellation can also be requested by email."
socials:
  - https://www.facebook.com/babesinbusinesslongisland
  - https://www.instagram.com/babesinbusinesslongisland
```
- **Note:** Listed ticketed events run from January through November 2027, outside the events window. Babes University is for female students; 'NEW DATES coming soon.'
- **Event backfill (2026-12-27):** Checked official public pages; added next_event, cost_terms.
- **Source:** https://www.babesinbusinessli.com/events/amplify-2027-align-success-on-your-own-terms (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Source:** https://www.babesinbusinessli.com/pricing-plans/plans-pricing (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.babesinbusinessli.com (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Long Island Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ewomennetwork.com/chapters/713 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/ewnlongisland
```
- **Note:** Upcoming local events listed are January 13, January 21, February 23, May 12 and August 4, 2027, outside the events window. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/713 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.ewomennetwork.com/chapters/713 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Moxxie Mentoring Foundation
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://moxxiementoringfoundation.com/ (official-site, verified_by: assistant; direct request returned HTTP 403, read through the page reader; the page served was moxxiementoring.org)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-30
      title: "Emerald Summit"
      url: https://moxxiementoringfoundation.com/
```
- **Note:** Programs named: From College to Career, Rising Talent Lasting Impact, and Career Transition with Confidence. Impact counts are the community's own claim. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://moxxiementoringfoundation.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### She Wins — Long Island Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://shewinswomensnetwork.com/find-a-chapter/united-states/new-york/long-island-chapter/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "She Wins membership"
    kind: dues-tier
    amount: 87
    period: month
    includes: "'Join Now for $87/Month'; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** No dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://shewinswomensnetwork.com/find-a-chapter/united-states/new-york/long-island-chapter/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Mid-Island Club, NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://midislandclub-nanbpwc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-04-18
      title: "68th Founder's Day Luncheon"
      url: https://midislandclub-nanbpwc.org/
event_platforms:
  - platform: own-site
    url: https://midislandclub-nanbpwc.org/events
socials:
  - https://www.facebook.com/midisland.club
  - https://x.com/MidIslandClub
```
- **Note:** Youth Division serves ages 12 through 18. Scholarship total is the community's own claim. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://midislandclub-nanbpwc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://midislandclub-nanbpwc.org/contact-us (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Farmingdale Chamber of Commerce — Mind Your Business (MYB) Women in Business group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.farmingdalenychamber.org/groups (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.farmingdalenychamber.org/events/
  - platform: own-site
    url: https://www.farmingdalenychamber.org/events/calendar/
next_event:
  date: 2026-12-29
  url: https://www.farmingdalenychamber.org/events/details/takeout-tuesday-12-29-2026-6707
  title: "Takeout Tuesday"
```
- **Note:** 'We welcome all women who are current members in good standing of the Farmingdale Chamber of Commerce.' The chamber offers at least one networking opportunity each month; that is the chamber, not stated as this group's schedule. No prices or dated group events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.farmingdalenychamber.org/groups (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.farmingdalenychamber.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### WEDLI — Women Economic Developers of Long Island
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wedli.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Meetings, generally the second Thursday of each month, September through June"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wedli.org/calendar/
  - platform: own-site
    url: https://wedli.org/past-events/
next_event:
  date: 2027-01-14
  city: "Plainview"
  url: https://wedli.org/events/january-2027-multi-organization-womens-networking-breakfast/
  title: "January 2027 | Multi-Organization Women’s Networking Breakfast"
```
- **Note:** January 14, 2027 networking breakfast is outside the events window. Membership Dues is a menu link; no amount on this page.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://wedli.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Long Island Explorium — Girls do STEAM
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.longislandexplorium.org/programs (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.longislandexplorium.org/Events
```
- **Note:** Girls do STEAM is 'meant to reach elementary-school aged girls'. No prices or dated events for this program shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.longislandexplorium.org/programs (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Girls Inc. of Long Island
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.girlsincli.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.girlsincli.org/events
socials:
  - https://www.facebook.com/GirlsIncLongIsland
  - https://www.instagram.com/GirlsIncLongIsland
  - https://www.linkedin.com/company/girls-incorporated-of-long-island/
```
- **Note:** Monthly Giving Circle is a donation program, not a price. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.girlsincli.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.girlsincli.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Hudson Valley Women in Business (HVWiB)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.hudsonvalleywomeninbusiness.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.hudsonvalleywomeninbusiness.org/events
socials:
  - https://www.facebook.com/HVWiB
  - https://www.linkedin.com/company/hvwib/
  - https://www.instagram.com/hvwib
```
- **Note:** No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.hudsonvalleywomeninbusiness.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.hudsonvalleywomeninbusiness.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Rockland Business Women's Network (RBWN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rbwn.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
offer_schedules:
  - offer: "Monthly meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** 'join us at one of our monthly meetings'. Upcoming event 'Put Yourself First: A Fresh Approach to Women's Well-Being' has no date on the page, so it is not counted. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://rbwn.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Dutchess County Regional Chamber of Commerce — Women's Leadership Alliance (WLA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.dcrcoc.org/womens-leadership-alliance/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.dcrcoc.org/womens-leadership-alliance/
socials:
  - https://www.facebook.com/wlahv
```
- **Note:** WLA Events section lists no dated events. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.dcrcoc.org/womens-leadership-alliance/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.dcrcoc.org/womens-leadership-alliance/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Middletown Business and Professional Women's Club (BPW Middletown NY)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bpwmiddletownny.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://bpwmiddletownny.org/events/?ical=1
socials:
  - https://www.facebook.com/profile.php?id=100080281516467
  - https://www.instagram.com/bpwmiddletownny
  - https://www.tiktok.com/@bpwmiddletownny
```
- **Note:** No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://bpwmiddletownny.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://bpwmiddletownny.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NYSCATE Women in Technology
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nyscate.org/women-in-technology.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 4
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-22
      title: "NYSCATE Annual Conference (Fall Events listing)"
      url: https://www.nyscate.org/women-in-technology.html
    - date: 2026-10-09
      title: "Hudson Valley"
      url: https://www.nyscate.org/women-in-technology.html
    - date: 2026-10-01
      title: "North Country"
      url: https://www.nyscate.org/women-in-technology.html
      city: "Canton"
    - date: 2026-09-29
      title: "Capital District"
      url: https://www.nyscate.org/women-in-technology.html
      city: "Clifton Park"
event_platforms:
  - platform: own-site
    url: https://www.nyscate.org/events.html
  - platform: own-site
    url: https://members.nyscate.org/atlas/calendar
```
- **Note:** Long Island is listed under Fall Events with no date. January 22, 2027 virtual meeting is outside the window. A Refund / Privacy Policy link is present; terms were not on this page. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.nyscate.org/women-in-technology.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Societelle
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.societelle.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Curated monthly events"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.societelle.com/openevents
socials:
  - https://www.instagram.com/joinsocietelle
  - https://www.facebook.com/joinsocietelle
  - https://www.tiktok.com/@joinsocietelle
  - https://www.facebook.com/profile.php?id=61584537432125
```
- **Note:** 'NOW ON LONG ISLAND · CURATED MONTHLY EVENTS · MEMBERS & GUESTS WELCOME · APPLICATION BASED'. Select experiences are opened to guests. Testimonials ignored. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.societelle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.societelle.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Long Island Women's Chamber of Commerce
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.eventbrite.com/o/long-island-womens-chamber-of-commerce-120805093352 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/long-island-womens-chamber-of-commerce-120805093352
```
- **Note:** Organizer page says 'Nothing planned right now'. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.eventbrite.com/o/long-island-womens-chamber-of-commerce-120805093352 (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Long Island Women in Tech (LIWiT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://liwomenintech.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "Membership"
    kind: dues-tier
    amount: 0
    includes: "'Membership is free and open to people of all genders.'"
    basis: claimed
offer_schedules:
  - offer: "Monthly local and online training meet ups"
    schedule: {frequency: monthly}
access:
  join_route: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** No dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://liwomenintech.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### LI Women in Tech (Meetup)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Meetup bans automated access). Not opened.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/li-women-in-tech/
```
- **Event backfill (2026-12-27):** terms-skip (terms/bot flag in `candidates.md`: Meetup bans automated access). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/li-women-in-tech/ (event-listing, verified_by: none; checked 2026-12-25; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped because of an existing terms or access restriction. Site not opened.

### She Wins — Hudson Valley Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://shewinswomensnetwork.com/find-a-chapter/united-states/new-york/hudson-valley-chapter/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
price_tiers:
  - name: "She Wins membership"
    kind: dues-tier
    amount: 87
    period: month
    includes: "'Join Now for $87/Month'; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** The chapter page is recruiting a leader for Hudson Valley and says members can use virtual benefits and attend other chapters' events. No dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://shewinswomensnetwork.com/find-a-chapter/united-states/new-york/hudson-valley-chapter/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Her Long Island Influence
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Hamptons Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### NANBPWC clubs on Long Island (Central Nassau Club, Westbury Club)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/cnc.letsleadtogether
```
- **Note:** District clubs page lists Central Nassau Club and Westbury Club, both Westbury, NY. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ladies of LIAACC "Women Who Shine"
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://liaacc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://liaacc.org/events-calendar/
```
- **Note:** The chamber homepage does not name Ladies of LIAACC or Women Who Shine. Dated items are chamber news. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://liaacc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### EchoHer
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://echoher.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Community"
    kind: dues-tier
    amount: 0
    includes: "'Join the free community'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://echoher.org/events
  - platform: Luma
    url: https://luma.com/echoher
next_event:
  date: 2027-01-10
  city: "San Jose"
  url: https://luma.com/zfy6o08s
  title: "Beyond CES 2027: Hardware Founder Showcase"
socials:
  - https://www.instagram.com/echoherorg
  - https://www.linkedin.com/company/echoher/
  - https://www.youtube.com/@EchoHerOrg
  - https://echoherorg.substack.com/
```
- **Note:** Founder Fellowship grants of $3,000-$10,000 are grants, not prices. EchoHer Gala 2027 early bird tickets are on sale; no amount or date on this page. No dated events in the window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://echoher.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://echoher.org/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/echoher (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://echoher.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Vibe Code Mama
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.vibecodemama.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Claude SMB workshops"
    kind: event-ticket
    amount: 0
    includes: "'Free hands-on workshops for women building businesses.'"
    basis: claimed
  - name: "Demo Nights"
    kind: event-ticket
    amount: 0
    includes: "'Free RSVP'"
    basis: claimed
access:
  join_route: invite-only
  waitlist: open
offer_schedules:
  - offer: "Demo Nights and monthly showcases"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/user/vibecodemama
next_event:
  date: 2027-01-26
  city: "Los Angeles"
  url: https://luma.com/gffq1br3
  title: "Claude SMB Workshop with Vibe Code Mama: Los Angeles"
socials:
  - https://www.instagram.com/vibecodemama
  - https://www.linkedin.com/company/vibecodemama/
```
- **Note:** 'invite-only, complimentary WhatsApp community'. Tinker Lab waitlist is offered. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.vibecodemama.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/gffq1br3 (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.vibecodemama.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Female Founder Collective (FFC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://femalefoundercollective.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
cost_terms:
  refund_note: "To cancel before renewal, submit a request through the Chargebee Portal at least 15 days before the scheduled renewal date."
socials:
  - https://www.instagram.com/thefemalefoundercollective
  - https://www.facebook.com/thefemalefoundercollective
  - https://www.linkedin.com/company/the-female-founder-collective/
```
- **Note:** 'Session 1 of Founder's Operating Manual starts May 19th' has no year, so it is not counted. VIP membership is named with no price. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added cost_terms.
- **Source:** https://femalefoundercollective.com/terms-and-conditions (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://femalefoundercollective.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### AI After 5
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://aiafter5.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "Open drop-ins in every chapter city"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://aiafter5.com/events
socials:
  - https://www.instagram.com/aiafter5
  - https://www.linkedin.com/company/ai-after-5/
```
- **Note:** 'Apply for Membership'. Press items dated October 6, 2026 and October 29, 2026 are not events. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://aiafter5.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://aiafter5.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Our Third Place (O3P)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.o3p.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly membership"
    kind: dues-tier
    amount: 18
    period: month
    includes: "'$18/' and 'month'; 'Billed monthly. Cancel anytime.'; currency not stated"
    basis: claimed
  - name: "Annual membership"
    kind: dues-tier
    amount: 179
    period: year
    includes: "'$179/' and 'year'; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: http://member.o3p.com/all-events
socials:
  - https://www.instagram.com/ourthirdplace_hq
  - https://www.linkedin.com/company/our-third-place/
```
- **Note:** 'Cancel anytime. No application review period.' One experience per quarter is included; that is a benefit, not a quarterly price. Testimonials ignored. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.o3p.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.o3p.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Retail Women in Tech (RWIT, Retail Connections)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://retailwomenintech.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/retailwomenintech
  - https://www.linkedin.com/company/retail-women-in-tech/
```
- **Note:** Page calls itself a 'no-paywall' organization; no membership price is stated. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://retailwomenintech.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WIB-Los Angeles (Women In Bio)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Los-Angeles.aspx (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
next_event:
  date: 2027-01-08
  url: https://engage.womeninbio.org/EventDetail?EventKey=NA010827
  title: "WIB-National: Power Connect – Exclusive Members-Only Speed Networking"
socials:
  - https://www.linkedin.com/showcase/wib-los-angeles/
```
- **Note:** Upcoming events listed are January 8, February 19 and February 23, 2027, outside the events window. Latest news items have no dates. A Refund Policy link is present; terms were not on this page. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Los-Angeles.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB-Los-Angeles.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women In Product — Los Angeles chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader timed out). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenpm.org/join-our-community/los-angeles/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women in Cleantech and Sustainability (WCS) — Los Angeles Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenincleantechsustainability.org/chapters/la-chapter/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 12
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "When WCS Met WRISE: A Sparkling Holiday Mixer"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-11-22
      title: "Project Angel Food Volunteer Day with WCS"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-10-18
      title: "LA Tech Week - Hike and Network"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-10-13
      title: "The Impact of AI: Exploring a Sustainable Path Forward - #LATechWeek"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-06-28
      title: "An Ocean Breeze Yoga and Meditation with Baran Isik"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-05-26
      title: "Networking as a Superpower: Build Your Personal Advisory Board"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-04-12
      title: "LA Networking Hike"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-04-09
      title: "Circular Impact in Action: Homeboy Recycling Tour + Climate Week Mixer"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-03-19
      title: "Leading the Change We Need - Workshop for Inclusive Leadership Transformation"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-02-07
      title: "February LA Chapter Members Meeting"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-02-01
      title: "DTECH - WCS Happy Hour"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
    - date: 2026-01-24
      title: "Community Garden Day with WCS LA & LA Neighborhood Land Trust"
      url: https://www.womenincleantechsustainability.org/chapters/la-chapter/
event_platforms:
  - platform: own-site
    url: https://www.womenincleantechsustainability.org/events/
  - platform: Luma
    url: https://luma.com/user/womencleantech
  - platform: Luma
    url: https://luma.com/wcs
  - platform: Google Calendar
    url: https://calendar.google.com/calendar?cid=d29tZW5jbGVhbnRlY2hzdXN0YWluYWJpbGl0eS5vcmdfNDBra3I1OG5yZXZvOG41b2pwdnFmbm45Y29AZ3JvdXAuY2FsZW5kYXIuZ29vZ2xlLmNvbQ
next_event:
  date: 2027-01-08
  url: https://luma.com/kbg6gitg
  title: "Monthly Virtual Networking (Members Only)"
```
- **Note:** 'No upcoming local events are scheduled.' 'Dive Into 2026: Women in CleanTech Polar Plunge! (LA) - Canceled' on January 3, 2026 is not counted. Volunteer text says the chapter plans 'multiple events each month'; that is a volunteer duty, not recorded as the chapter schedule. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.womenincleantechsustainability.org/chapters/la-chapter/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/kbg6gitg (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://www.womenincleantechsustainability.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in Cleantech and Sustainability (WCS) — San Francisco Bay Area Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenincleantechsustainability.org/chapters/sf-chapter/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-12-02
      title: "Café Cheer with Cozy Connections: A WCS SF Pre-Holiday Networking Social"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
    - date: 2026-09-26
      title: "Turning: A Fall Release Walk"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
    - date: 2026-07-24
      title: "WCS SF Lakeside Picnic & Networking: Connect, Recharge, and Grow"
      url: https://www.womenincleantechsustainability.org/chapters/sf-chapter/
      city: "San Francisco"
event_platforms:
  - platform: own-site
    url: https://www.womenincleantechsustainability.org/events/
  - platform: Luma
    url: https://luma.com/user/womencleantech
  - platform: Luma
    url: https://luma.com/wcs
  - platform: Google Calendar
    url: https://calendar.google.com/calendar?cid=d29tZW5jbGVhbnRlY2hzdXN0YWluYWJpbGl0eS5vcmdfNDBra3I1OG5yZXZvOG41b2pwdnFmbm45Y29AZ3JvdXAuY2FsZW5kYXIuZ29vZ2xlLmNvbQ
next_event:
  date: 2027-01-08
  url: https://luma.com/kbg6gitg
  title: "Monthly Virtual Networking (Members Only)"
```
- **Note:** Past events are paginated (pages 1-9); only the first page was read, so the count is a minimum. January 21, 2027 event is outside the window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.womenincleantechsustainability.org/chapters/sf-chapter/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://luma.com/kbg6gitg (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://www.womenincleantechsustainability.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Blackbird House (Blackbird Collective)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.blackbird.house/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/blackbird-collective-pbc/
  - https://www.instagram.com/the.blackbird.house
```
- **Note:** Page says Blackbird has 'five membership opportunities'; no amounts on this page. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.blackbird.house/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Brown Girl Angels
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://browngirlangels.com/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://substack.com/@browngirlangels
  - https://www.instagram.com/browngirlangels
  - https://www.linkedin.com/company/brown-girl-angels/
  - https://x.com/browngirlangels
  - https://www.youtube.com/@browngirlangels
```
- **Note:** 'Apply For Angel Membership'. Angel membership is for accredited investors. Testimonials ignored. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://browngirlangels.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ayana Foundation
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://ayana.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://ayana.org/events
```
- **Note:** Homepage is a page index for a hub for women-led startups. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ayana.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Yooop
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://yooop.app/ (official-site, verified_by: assistant)
```yaml
access:
  waitlist: open
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/yooop.app
  - https://www.linkedin.com/company/yooop-app/
```
- **Note:** Page offers 'Join the Waitlist' and 'Become a member'. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://yooop.app/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### GLITCHED — Women in Game Dev (SF Bay)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/yc002d5k (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "GLITCHED events"
    schedule: {frequency: bi-monthly}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-08-19
      title: "GLITCHED - Women in Game Dev Meetup - Inspired Design and Informed Marketing"
      url: https://luma.com/yc002d5k
      city: "San Francisco"
event_platforms:
  - platform: Luma
    url: https://luma.com/yc002d5k
socials:
  - https://www.instagram.com/glitchedsf
  - https://x.com/GLITCHEDSF
  - https://bsky.app/profile/glitchedsf.com
```
- **Note:** 'We host bi-monthly events'. This is one event page, so other events in the window may not be listed. No ticket price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://luma.com/yc002d5k (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/yc002d5k (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Investment Committee (TIC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://substack.com/@theinvestmentcommittee (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://theinvestmentcommittee.substack.com/
```
- **Note:** Substack profile page. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://substack.com/@theinvestmentcommittee (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### BrazenEra
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/2jk8tdya (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
offer_schedules:
  - offer: "BrazenEra Power Walk"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/2jk8tdya
socials:
  - https://www.instagram.com/brazenera
```
- **Note:** 'is a monthly gathering'. Event page says 'Request to Join' and that the location is shared with approved attendees. 'Saturday, July 25th' has no year, so it is not counted. Attendance is 'intentionally limited'; no capacity number. No price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://luma.com/2jk8tdya (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://luma.com/2jk8tdya (event-listing, verified_by: assistant; checked 2026-12-27; supports: socials)

### SheFundraises
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.shefundraises.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://shefundraises.org/ (unreachable: SSLError); http://www.shefundraises.org/ (unreachable: ConnectionError); http://shefundraises.org/ (unreachable: ConnectionError). No socials added.

### Black Women Build (Los Angeles)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Glow Girl Social Club
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://glowgirlsocialclub.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage has little text beyond the club name and a contact form. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Chief
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Chief is on the ban list). Page content not used.
- **Event backfill (2026-12-27):** terms-skip (chief.com). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped (chief.com). Site not opened.

### Women's AI Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### EmpowHer — Female Entrepreneurs Community
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### RoamHer
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Light Her Way (listed on Tech Week as Light The Way)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### The Thoughtful Society
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women @ Work
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://womenatworkny.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Professional"
    kind: dues-tier
    amount: 49
    period: year
    includes: "'$49 / Year'; currency not stated; subscription discounts, monthly Women Who Lead events, discounted tickets, early access"
    basis: claimed
  - name: "Leader"
    kind: dues-tier
    amount: 129
    period: year
    includes: "'$129 / Year'; currency not stated; adds admission to the annual Summit, speaker gathering, annual directory listing"
    basis: claimed
  - name: "Innovator"
    kind: dues-tier
    amount: 499
    period: year
    includes: "'$499 / Year'; currency not stated; adds free admission to all Women@Work events, Hearst Lab founders event, small-group leadership events"
    basis: claimed
top_career_stage: executive
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
```
- **Note:** Stated audience: "women at every stage in their careers, from the C-suite executive to the entry-level associate"; "Whether you're entering the workforce or leading the C-suite". Homepage mentions "membership discounts" for students or financial challenges, amounts not shown. Events page shows "No events" for 2026.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://womenatworkny.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### eWomenNetwork — Albany/Greater Capital Region Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.ewomennetwork.com/chapters/553 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Likely chapter of eWomenNetwork. Upcoming local events listed are national: PLATINUM Summit 2027 (23 Feb 2027) and Conference 2027 (4 Aug 2027), outside the events window. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/553 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Capital Region Chamber — Women's Business Council (WBC)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://capitalregionchamber.com/networking/womens-business-council/ and https://capitalregionchamber.com/wp-content/uploads/2026/07/WBC-FAQ.pdf (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "WBC membership"
    kind: dues-tier
    amount: 0
    period: year
    includes: "'there is no associated cost to join the WBC, but there is a cost to attend the programs'; period not stated"
    basis: claimed
access:
  join_route: open
  asks_for: "contact information (Name, Company, Email) to be added to the WBC information/events email list"
offer_schedules:
  - offer: "WBC programs"
    schedule: {frequency: monthly}
  - offer: "Women of Excellence Awards Luncheon and Bold in Business Forum"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://members.capitalregionchamber.com/eventcalendar
  - platform: own-site
    url: https://capitalregionchamber.com/community-calendar/
socials:
  - https://www.linkedin.com/showcase/capital-region-wbc/
  - https://www.facebook.com/CapitalRegionWBC
  - https://www.instagram.com/capitalregionwbc
```
- **Note:** Chamber women's network. Upcoming event "The Power of Letting Go", Tuesday, January 26 (year not shown), and Women of Excellence Awards Luncheon, Thursday, May 13 (year not shown), are not counted because the year is not shown. Program prices not shown. The linked event page on members.capitalregionchamber.com returned 403.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://capitalregionchamber.com/networking/womens-business-council/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://capitalregionchamber.com/networking/womens-business-council/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Colonie Chamber — Women in Business Committee (WIBC)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.coloniechamber.org/meet-your-chamber and https://www.coloniechamber.org/women-in-business-committee (official-site, verified_by: assistant)
```yaml
access:
  join_route: application
  asks_for: "Women in Business Committee Application form"
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.coloniechamber.org/events
```
- **Note:** Chamber women's committee. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.coloniechamber.org/women-in-business-committee (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### WINC (Women Entrepreneurs Community, Buffalo)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://wincbuffalo.com/membership (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "WINC Membership"
    kind: dues-tier
    amount: 1499
    period: year
    includes: "'$1,499/year'; currency not stated; WEI Speak, WorkRoom, Monthly Business Realignment, private Slack community, weekly Integration"
    basis: claimed
  - name: "WINC Membership+"
    kind: dues-tier
    amount: 2888
    period: year
    includes: "'$2,888/year'; currency not stated; adds quarterly Membership+ gatherings, private Pulse channel, Personal New Year experience"
    basis: claimed
access:
  join_route: not-stated
  asks_for: "starts with a conversation: 'Ready? Let's Talk'"
offer_schedules:
  - offer: "Quarterly Brunch"
    schedule: {frequency: quarterly}
  - offer: "Monthly Business Realignment"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/u/0/appointments/schedules/AcZssZ1y0xS9vBNzUrDmr456fOYtG0UQ5AsFPv-E5NGYH-KCaIbj3M86eUSi5V6wYt3Hl_lFw-Kf8K6i
socials:
  - https://www.instagram.com/wincbuffalo
  - https://www.facebook.com/wincbuffalo
```
- **Note:** "WINC is an annual membership." Homepage lists Quarterly Brunch. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://wincbuffalo.com/membership (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://wincbuffalo.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### NAWBO Buffalo Niagara
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://nawbowny.org/ and https://nawbowny.org/events/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Networking: Coffee & Conversation"
    schedule: {frequency: monthly}
  - offer: "Dinner Meeting"
    schedule: {frequency: monthly}
  - offer: "Advocacy Committee Meeting"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://nawbowny.org/events/
next_event:
  date: 2027-01-07
  city: "Buffalo"
  url: https://nawbowny.org/event/networking-coffee-conversation-january/
  title: "Networking: Coffee & Conversation – January"
socials:
  - https://www.facebook.com/NAWBOWNY
  - https://x.com/nawbowny
  - https://www.instagram.com/nawbowny
  - https://www.linkedin.com/company/nawbo-buffalo-niagara/
  - https://www.youtube.com/channel/UC0X1KD10dqjXAL9RavZszVg
```
- **Note:** Likely chapter of NAWBO. Listed events run January to June 2027, outside the events window. Coffee & Conversation is "free" and "Open to everyone, no membership required." No membership prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://nawbowny.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://nawbowny.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://nawbowny.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Women's Business Center (Canisius University, Buffalo)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://thewomensbusinesscenter.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Free business counseling (Ignite Session)"
    kind: program-fee
    amount: 0
    includes: "'FREE BUSINESS COUNSELING'"
    basis: claimed
access:
  join_route: application
  asks_for: "WBC Founder Circle: 'Applications for founding members are open for a limited time.'"
offer_schedules:
  - offer: "WBC Networking Meet-ups"
    schedule: {frequency: monthly}
  - offer: "Small Business Legal Clinic"
    schedule: {frequency: monthly}
  - offer: "Empower Network"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "nine-month, facilitator-led experience"
outcomes_claimed:
  - claim: "ANNUAL IMPACT: 300+ businesses served (community's own claim)"
    kind: other
    as_of: 2026-12-26
    claimed_at: https://thewomensbusinesscenter.com/
  - claim: "$32M+ gross revenue represented (community's own claim)"
    kind: business-growth
    as_of: 2026-12-26
    claimed_at: https://thewomensbusinesscenter.com/
  - claim: "$200k+ secured financing (community's own claim)"
    kind: funding
    as_of: 2026-12-26
    claimed_at: https://thewomensbusinesscenter.com/
  - claim: "170 local jobs sustained (community's own claim)"
    kind: other
    as_of: 2026-12-26
    claimed_at: https://thewomensbusinesscenter.com/
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
```
- **Note:** SBA and New York State designated women's business center. Program fees not shown. No dated events on the homepage.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://thewomensbusinesscenter.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Buffalo Club, NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.buffalonanbpwc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
```
- **Note:** Lead only. Calendar page is headed "Calendar of Events 2011-2012". No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### NYS Capital District Society of Women Engineers (NYSCD SWE)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Status:** Own site returned HTTP 403 on https://nyscapitaldistrict.swe.org/; no fields filled. Eventbrite organizer page read for the candidate row only.
```yaml
event_platforms:
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/nys-capital-district-society-of-women-engineers-121786489370
```
- **Event backfill (2026-12-27):** terms-skip (swe.org). Site not opened; only facts already in the registry were used.
- **Source:** https://www.eventbrite.com/o/nys-capital-district-society-of-women-engineers-121786489370 (event-listing, verified_by: none; checked 2026-12-26; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (swe.org). Site not opened.

### Girls Upstate
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Status:** Fetch returned HTTP 403 on https://girlsupstate.com/; no fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://girlsupstate.com/collections/upcoming-events
  - platform: own-site
    url: https://girlsupstate.com/collections/past-events
socials:
  - https://www.facebook.com/girlsupstateofficial
  - https://www.instagram.com/girlsupstateofficial
  - https://www.tiktok.com/@girlsupstateofficial
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://girlsupstate.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://girlsupstate.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Tech WNY (TechBuffalo, Be in Buffalo and 43North)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://info.techbuffalo.org/witwny and https://www.techbuffalo.org/buffalo-innovation-economy/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Women in Tech WNY conference admission"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Free admission is made possible by our sponsors.'"
    basis: claimed
offer_schedules:
  - offer: "Women in Tech WNY conference"
    schedule: {frequency: annual}
  - offer: "WIT WNY Meetup"
    schedule: {frequency: bi-monthly}
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
socials:
  - https://www.linkedin.com/company/women-in-tech-wny/
  - https://www.instagram.com/womenintechwny
```
- **Note:** Next conference Thursday, March 25, 2027, outside the events window. Meetup frequency from "host a networking meetup every other month". Scope question: conference series or community.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://info.techbuffalo.org/witwny (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### The Go Getta Mix & Mingle (Go Get Her Sessh)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Status:** Lead only; no official URL of its own. Eventbrite event page read for the candidate row only.
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### ROC Women's Business Center (RWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.rocwbc.com/ and https://www.rocwbc.com/events (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.rocwbc.com/events
socials:
  - https://www.facebook.com/rocwbc
  - https://www.instagram.com/rocwbc
```
- **Note:** Events page lists past highlights without dates (including "2026 International Women's Day"), so none counted. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.rocwbc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.rocwbc.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Rochester Women's Network (RWN)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://rwn.org/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Networker"
    kind: dues-tier
    amount: 150
    period: year
    includes: "'$150 Annually'; currency not stated; Monthly No Fee Networking, Special Interest Groups, member directory"
    basis: claimed
  - name: "Networker monthly installments"
    kind: dues-tier
    amount: 13.95
    period: month
    includes: "'Pay $13.95 monthly for one year'; currency not stated; 'cannot be canceled mid-year'"
    basis: claimed
  - name: "Supporter"
    kind: dues-tier
    amount: 250
    period: year
    includes: "'$250 Annually'; currency not stated"
    basis: claimed
  - name: "Promoter"
    kind: dues-tier
    amount: 400
    period: year
    includes: "'$400 Annually'; currency not stated; complimentary Networker membership for a friend"
    basis: claimed
  - name: "Corporate Partner"
    kind: dues-tier
    amount: 600
    period: year
    includes: "'$600 Annually'; currency not stated; additional company members $100"
    basis: claimed
  - name: "April Meet & Mingle guest ticket"
    kind: event-ticket
    amount: 15
    period: per-event
    includes: "'Free for RWN members, $15 for guests'; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "Installment membership 'cannot be canceled mid-year.'"
offer_schedules:
  - offer: "Monthly No Fee Networking"
    schedule: {frequency: monthly}
events_12m:
  count: 5
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-03-18
      title: "March Explore & More/Meet & Mingle"
      url: https://rwn.org/events/march-explore-more-meet-mingle-2/
      city: "Rochester"
    - date: 2026-04-14
      title: "April Meet & Mingle"
      url: https://rwn.org/events/april-meet-mingle/
      city: "Fairport"
    - date: 2026-04-01
      title: "Lunch Bunch (SIG)"
      url: https://rwn.org/events/lunch-bunch/
    - date: 2026-09-11
      title: "Inspire and Empower SIG"
      url: https://rwn.org/events/inspire-empower/
    - date: 2026-09-18
      title: "Leadership from Within SIG"
      url: https://rwn.org/events/leading-from-within/
event_platforms:
  - platform: own-site
    url: https://rwn.org/events/march-explore-more-meet-mingle-2/
  - platform: own-site
    url: https://rwn.org/events/april-meet-mingle/
socials:
  - https://www.facebook.com/rochesterwomensnetwork
  - https://www.linkedin.com/company/rochester-women's-network/
  - https://www.twitter.com/RwnSocial
  - https://www.instagram.com/rochesterwomensnetwork
```
- **Note:** SIG pages show repeating events; only the dated occurrence on each page is counted. The events list on Neon is script-rendered and showed no events to plain fetch.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://rwn.org/events/march-explore-more-meet-mingle-2/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Source:** https://rwn.org/events/april-meet-mingle/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://rwn.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Council (Greater Rochester Chamber affiliate)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://rocwomenscouncil.org/upcoming-events/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://rocwomenscouncil.org/upcoming-events/
socials:
  - https://www.facebook.com/weare4women
  - https://www.twitter.com/weare4women
  - https://www.linkedin.com/company/women%27s-council-a-rochester-business-alliance-affiliate/
```
- **Note:** Lead only; possibly dormant. Upcoming events page lists only "Headshot Happy Hour, Tuesday, September 18, 2018" ($35 members, $50 nonmembers, $15 networking only, as stated for that 2018 event).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://rocwomenscouncil.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://rocwomenscouncil.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Rochester Genesee Valley Club, NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Status:** Lead only; listed on the NANBPWC Northeast District clubs page (https://ned-nanbpwc.org/clubs-of-the-northeast-district-2/), no page of its own opened.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Saratoga County Chamber — Women in Business Council
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.saratoga.org/womeninbusiness/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Women's Expo 2026 admission"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'This event is free and open to the public'"
    basis: claimed
top_career_stage: executive
offer_schedules:
  - offer: "Women in Business Council events"
    schedule: {frequency: quarterly}
events_12m:
  count: 1
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-05-27
      title: "Women's Expo 2026 at Saratoga Winery"
      url: https://www.saratoga.org/womeninbusiness/
event_platforms:
  - platform: own-site
    url: https://www.saratoga.org/womeninbusiness/
socials:
  - https://www.facebook.com/saratoga.chamber
  - https://www.instagram.com/saratogacountychamber
  - https://www.twitter.com/SaratogaChamber
  - https://www.linkedin.com/company/saratoga-county-chamber-of-commerce/
```
- **Note:** Stated audience: "Whether you're an entrepreneur, executive, nonprofit leader, or just starting out". Chamber women's network.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.saratoga.org/womeninbusiness/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.saratoga.org/womeninbusiness/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Saratoga Springs Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.ewomennetwork.com/chapters/saratoga-springs-601 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Lead only; "This chapter is currently looking for it's next Managing Director." No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/saratoga-springs-601 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Saratoga Women in Business (SWIB)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://saratogawomeninbusiness.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: executive
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
```
- **Note:** Lead only; possibly dormant. Stated audience: "female business owners, executives, and leaders". Banner shows "NEXT EVENT | WED OCT 2, 2024".
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://saratogawomeninbusiness.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Schenectady Business & Professional Women's Club (BPW)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.schenectadybpw.org/ and https://www.schenectadybpw.org/upcoming-events (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Holiday Party (December)"
    kind: event-ticket
    amount: 45
    period: per-event
    includes: "'$45.00 per person'; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly business meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 3
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-10-27
      title: "Monthly business meeting"
      url: https://www.schenectadybpw.org/upcoming-events
    - date: 2026-11-24
      title: "Monthly business meeting - Frugal Repast"
      url: https://www.schenectadybpw.org/upcoming-events
    - date: 2026-12-15
      title: "Holiday Party (December), $45.00 per person"
      url: https://www.schenectadybpw.org/upcoming-events
event_platforms:
  - platform: own-site
    url: https://www.schenectadybpw.org/upcoming-events
```
- **Note:** Board meetings are members-only and not counted. Dues amount not shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.schenectadybpw.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### WISE Women's Business Center
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://wisecenter.org/the-center/ and https://wisecenter.org/programs/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Business counseling"
    kind: program-fee
    amount: 0
    includes: "'no-cost, personalized business counseling'"
    basis: claimed
offer_schedules:
  - offer: "Building Blocks for Starting Your Business"
    schedule: {frequency: biweekly}
  - offer: "Accelerate: Business Plan Intensive"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "Fall 2026 classes start September 24; application for Spring '27 cohort opens in February 2027"
  - offer: "Accelerate: Financial Management Series"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "Spring 2027 cohort starts in March"
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wisecenter.org/calendar/
  - platform: own-site
    url: https://wisecenter.org/event-calendar/
next_event:
  date: 2027-01-12
  url: https://wisecenter.org/event/wise-womens-business-center-orientation-5/
  title: "WISE Women’s Business Center Orientation"
socials:
  - https://www.facebook.com/WiseWBC
  - https://www.instagram.com/wise_wbc
  - https://www.linkedin.com/company/wise-womens-business-center/
```
- **Note:** "Building Blocks" is "Offered twice a month", recorded as biweekly. Business Plan Intensive is "A hands-on, 10-session program"; Financial Management is a "five-part online series". No dated events shown; event calendar URL returned 404.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://wisecenter.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://wisecenter.org/calendar/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://wisecenter.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### CNY Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.cnywomensnetwork.com/membership and https://www.cnywomensnetwork.com/events (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Annual Membership"
    kind: dues-tier
    amount: 549
    period: year
    includes: "'$549.00'; currency not stated; members-only events, summit discount, WhatsApp community, directory listing"
    basis: claimed
  - name: "Annual Membership renewal"
    kind: dues-tier
    amount: 449
    period: year
    includes: "'renew for just $449 instead of $549'; currency not stated"
    basis: claimed
  - name: "Monthly Membership"
    kind: dues-tier
    amount: 49
    period: month
    includes: "'$49.00 every month'; currency not stated"
    basis: claimed
  - name: "2026 CNY Women's Market admission"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Admission: FREE & open to all!'"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "'Membership dues for The Collective are non-refundable.'; Members can cancel at any time; benefits remain active through the end of the current billing period."
offer_schedules:
  - offer: "Virtual events"
    schedule: {frequency: monthly}
  - offer: "CNY Women's Summit"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-03-28
      title: "2026 CNY Women's Market"
      url: https://luma.com/cnywomensmarket
      city: "Syracuse"
event_platforms:
  - platform: own-site
    url: https://www.cnywomensnetwork.com/events
  - platform: Luma
    url: https://lu.ma/cny.womensnetwork
  - platform: Luma
    url: https://luma.com/cny-9rk2
next_event:
  date: 2027-01-07
  url: https://luma.com/cny-9rk2
  title: "Building Events with ROI in Mind, Event Strategy Office Hours"
socials:
  - https://www.instagram.com/cnywomensnetwork
```
- **Note:** Summit ticket prices not shown on the summit page. 2027 summit (March 5, 2027) is outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city, cost_terms.
- **Source:** https://www.cnywomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.cnywomensnetwork.com/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://lu.ma/cny.womensnetwork (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://luma.com/cnywomensmarket (event-listing, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Source:** https://www.cnywomensnetwork.com/membership (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.cnywomensnetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women TIES (Women Together Inspiring Entrepreneurial Success)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Status:** Fetch failed with a TLS error (certificate expired) on https://www.womenties.com/; no fields filled. Needs a browser.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.womenties.com/; no new fields filled.
```yaml
socials:
  - https://www.facebook.com/WomenTIES
  - https://www.twitter.com/womenties
  - https://www.linkedin.com/groups/Women-TIES-2217391/
```
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear. Used alternate address http://www.womenties.com/.
- **Source:** http://www.womenties.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### MACNY Future Women in STEM (MOST, Syracuse)
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.most.org/future-women-in-stem/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Future Women in STEM session"
    kind: program-fee
    amount: 0
    period: per-event
    includes: "'This free series for girls in 6th-8th grades'"
    basis: claimed
top_career_stage: student
offer_schedules:
  - offer: "MACNY Future Women in STEM"
    schedule: {frequency: monthly, session_length: "10:00–11:00am"}
events_12m:
  count: 3
  as_of: 2026-12-26
  coverage: partial
  events:
    - date: 2026-10-10
      title: "Glow Getter: Engineer Your Own Light-Up Badge"
      url: https://www.most.org/future-women-in-stem/
    - date: 2026-11-14
      title: "Exploring Stormwater Runoff from Roads and Bridges"
      url: https://www.most.org/future-women-in-stem/
    - date: 2026-12-12
      title: "SHE BUILDS: Girls Take on the Trades!"
      url: https://www.most.org/future-women-in-stem/
```
- **Note:** Schedule dates show month and day only; the year is taken from the "2026–27 Program Schedule" heading (October to December fall in 2026). Audience is girls in grades 6–8, recorded as student.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### eWomenNetwork — Buffalo Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://www.ewomennetwork.com/chapters/buffalo-671 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
```
- **Note:** Lead only; "This chapter is currently looking for it's next Managing Director." No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/buffalo-671 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Girls Inc. of the Greater Capital Region — Eureka!
- **Section:** United States (US)
- **Checked:** 2026-12-26
- **Source:** https://girlsinccapitalregion.org/programs/eureka (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Eureka!"
    kind: program-fee
    amount: 0
    includes: "'A free and unique five-year college readiness program'"
    basis: claimed
top_career_stage: student
access:
  join_route: application
  asks_for: "Eureka! Application 2026 form"
offer_schedules:
  - offer: "Eureka!"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "five-year program; 'Girls commit to the program for five years'"
events_12m:
  count: 0
  as_of: 2026-12-26
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girlsinccapitalregion.org/events
socials:
  - https://www.linkedin.com/company/girls-inc-of-the-greater-capital-region/
```
- **Note:** Likely affiliate of Girls Inc. Audience is girls, recorded as student. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://girlsinccapitalregion.org/programs/eureka (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://girlsinccapitalregion.org/programs/eureka (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Atlantic Highlands Chamber — Women in Business Networking
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ahchamber.org/women-in-business (official-site, verified_by: assistant)
```yaml
access:
  join_route: open
  asks_for: "non-Chamber members welcome; regular attendees asked to join general Chamber membership"
offer_schedules:
  - offer: "Women in Business monthly events"
    schedule: {frequency: monthly}
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2025-12-15
      title: "End of Year Wrap!! Revel & Reconnect! (2025 final Women in Business group)"
      url: https://www.ahchamber.org/women-in-business
event_platforms:
  - platform: own-site
    url: https://www.ahchamber.org/upcoming-events
```
- **Note:** Chamber women's network. The meeting calendar did not load. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ahchamber.org/women-in-business (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### PowHER Network (listed in the directory as Bergen County Moms Women in Business Network)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.powhernetwork.com/ and https://www.bergencountymoms.com/network (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.powhernetwork.com/events
socials:
  - https://www.facebook.com/PowHER-Network-658223214307646
  - https://www.instagram.com/powher_network
```
- **Note:** The Bergen County Moms page shows a "Women + Young Girls Empowerment Event" marked sold out, with no date. Scope question: network inside a media group. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.powhernetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.powhernetwork.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### BW NICE (Business Women Networking Involving Charity & Education)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://bwnice.org/ and https://bwnice.org/how-to-join-2-2-2/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Individual Annual Membership, annual payment"
    kind: dues-tier
    amount: 200
    period: year
    includes: "'Pay Annually – one payment of $200'; currency not stated"
    basis: claimed
  - name: "Individual Annual Membership, quarterly payments"
    kind: dues-tier
    amount: 55
    includes: "'four payments of $55 for a total of $220'; billed per quarter; price_period has no quarter value; currency not stated"
    basis: claimed
  - name: "Individual Annual Membership, monthly payments"
    kind: dues-tier
    amount: 20
    period: month
    includes: "'12 payments of $20 for a total of $240'; currency not stated"
    basis: claimed
  - name: "Corporate Annual Membership"
    kind: dues-tier
    amount: 525
    period: year
    includes: "'$525 and includes 3 employees from your organization'; currency not stated"
    basis: claimed
  - name: "Non-member guest speaker fee"
    kind: add-on
    amount: 250
    period: per-event
    includes: "non-members 'May be a guest speaker, but will incur a $250 Speaking Fee, which includes breakfast for two and a vendor table.'"
    basis: claimed
access:
  join_route: open
  asks_for: "Membership Registration Form; non-members may attend two chapter meetings before joining"
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://bwnice.org/calendar/
socials:
  - https://www.facebook.com/businesswomennetworkingllc
  - https://www.twitter.com/bwnicellc
  - https://www.instagram.com/bwnicellc
  - https://www.linkedin.com/company/bw-nice/
  - https://open.spotify.com/show/0tG8kBrfZzxoFzLgGT2PQI
```
- **Note:** Homepage lists Red Shoe charity event dates (for example October 8, 2026 and November 12, 2026) without links to event pages, so they are not listed in events_12m. Corporate Mentor Program offered.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://bwnice.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://bwnice.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### BW NICE — Somerset County Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://bwnice.org/bwnice-chapter/somerset-county-chapter/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly breakfast meeting, members and first-time guests"
    kind: event-ticket
    amount: 20
    period: per-event
    includes: "'Cost: $20 | Members and first-time guests'; currency not stated"
    basis: claimed
  - name: "Monthly breakfast meeting, second-time guests"
    kind: event-ticket
    amount: 40
    period: per-event
    includes: "'$40 | Second-time guests'; currency not stated"
    basis: claimed
access:
  join_route: open
  asks_for: "advance registration via the website; guests may attend two chapter meetings prior to joining"
offer_schedules:
  - offer: "Monthly networking breakfast meeting"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
socials:
  - https://www.facebook.com/BWNiceSomersetCountyChapter
```
- **Note:** Likely chapter of BW NICE. Page headed "Somerset & Middlesex County Chapters"; meets second Thursday monthly, 9:00–10:30 a.m. No dated meetings with a year shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://bwnice.org/bwnice-chapter/somerset-county-chapter/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### BW NICE — Essex County Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; thin chapter page with no meetings or dates (page timestamp 2020-11-24); no fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### BW NICE — Gloucester County Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; thin chapter page with no meetings or dates; no fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### New Jersey State Women's Chamber of Commerce (NJSWC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://njwomenschamber.org/ and https://njwomenschamber.org/membership/member-benefits/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meetings throughout the state"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://members.njwomenschamber.org/events
socials:
  - https://www.facebook.com/njswc
  - https://www.instagram.com/njswc
  - https://www.linkedin.com/company/njwomenschamber/
```
- **Note:** Membership drive offers "$50 off your 2027 membership"; full price not shown. Events calendar on members.njwomenschamber.org opened in the browser after plain fetch returned HTTP 403; the listing shows month and day only, with no year, so the five upcoming events are named in the row but not listed here, because each dated event needs a date.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://njwomenschamber.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://njwomenschamber.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Black Women NJ (BWNJ)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.blackwomennj.com/business-hub and https://www.blackwomennj.com/pricing-plans/membership (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "New Era Sisterhood"
    kind: dues-tier
    amount: 0
    includes: "'A free membership for Black women across New Jersey'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.blackwomennj.com/upcoming-events
socials:
  - https://www.instagram.com/blackwomennj
  - https://www.linkedin.com/company/black-women-new-jersey/
```
- **Note:** Upcoming events lists only "Jamaica 2027 Info Session Expected Month April", with no full date. Chapters page says chapter leader inquiries go on a waiting list.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.blackwomennj.com/business-hub (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.blackwomennj.com/business-hub (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### eWomenNetwork — Central New Jersey Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ewomennetwork.com/chapters/central-new-jersey-672 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/eWNCentralNJ
```
- **Note:** Likely chapter of eWomenNetwork. Chapter page names a Managing Director. Upcoming local events in January and February 2027 are outside the past-12-month window. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/central-new-jersey-672 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.ewomennetwork.com/chapters/central-new-jersey-672 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Camden County Regional Chamber — Professional Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://camdencountychamber.com/professional-womens-network/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://camdencountychamber.com/calendar-of-events
```
- **Note:** Chamber women's network. Stated audience: "women at every level of their careers". No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://camdencountychamber.com/professional-womens-network/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Morris County Chamber — Women in Business Program
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.morrischamber.org/women-in-business-program.html and https://www.morrischamber.org/wibmastermind.html (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Women in Business Forum"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'These meetings are free for Chamber members to attend'"
    basis: claimed
  - name: "WIB Mastermind 2027, five sessions"
    kind: program-fee
    amount: 175
    includes: "'Five Powerful Sessions for $175'; currency not stated"
    basis: claimed
  - name: "WIB Mastermind 2027, early application"
    kind: program-fee
    amount: 150
    includes: "'Apply by Jan 8 & Save $25: 5 Sessions for $150'; currency not stated"
    basis: claimed
top_career_stage: executive
access:
  join_route: application
  asks_for: "WIB Mastermind 2027 application, apply by January 18; 'Morris County Chamber Members'; applications reviewed for category exclusivity"
  capacity: "'only 14 seats available , one per business category'"
offer_schedules:
  - offer: "Women in Business Forum"
    schedule: {frequency: monthly}
  - offer: "WIB Mastermind 2027"
    schedule: {frequency: cohort-based}
    program_structure:
      cohort_size: "14"
      intake: "five virtual sessions, Jan 26 to May 25; apply by January 18"
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://web.morrischamber.org/events?oe=true
```
- **Note:** Executive Round Table is for "women at executive levels of leadership". Forum meets third Thursday monthly and is open to female chamber members. top_career_stage reflects the Executive Round Table.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.morrischamber.org/public-policy-series.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Hudson County Chamber — Women of Commerce
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.hudsonchamber.org/chamber-networks/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women of Commerce annual special events (Galentine's Day, Tea Party and Awards Luncheon, golf clinic, Women of Commerce Conference)"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
```
- **Note:** "every industry, sector, and career stage". No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Hunterdon County Chamber — Women Business Leaders Forum
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; chamber homepage does not mention the forum; no fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://business.hunterdon-chamber.org/community-calendar
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.hunterdon-chamber.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Monmouth Regional Chamber — Women in Business Group
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.monmouthregionalchamber.com/women-in-business-group/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly morning meetings (Zoom)"
    schedule: {frequency: monthly}
  - offer: "Quarterly in-person luncheons"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.monmouthregionalchamber.com/events
  - platform: own-site
    url: https://business.monmouthregionalchamber.com/events/calendar
```
- **Note:** Chamber women's network. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.monmouthregionalchamber.com/women-in-business-group/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### NAWBO South Jersey
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.nawbosouthjersey.org/ and https://www.nawbosouthjersey.org/membership/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Basic Member"
    kind: dues-tier
    amount: 359.40
    period: year
    includes: "'$359.40 per year'; currency not stated"
    basis: claimed
  - name: "Premier Member"
    kind: dues-tier
    amount: 479.40
    period: year
    includes: "'$479.40 per year'; currency not stated"
    basis: claimed
  - name: "Corporate Supporting"
    kind: dues-tier
    amount: 795.00
    period: year
    includes: "'$795.00 per year'; currency not stated"
    basis: claimed
  - name: "Individual Supporting"
    kind: dues-tier
    amount: 500.00
    period: year
    includes: "'$500.00 per year'; currency not stated"
    basis: claimed
  - name: "NextGen"
    kind: dues-tier
    amount: 120.00
    period: year
    includes: "'$120.00 per year'; students on an entrepreneurship track and women in the first 1-3 years of business startup"
    basis: claimed
  - name: "Application and setup fee"
    kind: initiation-fee
    amount: 100
    period: one-time
    includes: "'Plus one-time application & setup fee of $100'"
    basis: claimed
offer_schedules:
  - offer: "Monthly events"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.nawbosouthjersey.org/program-events/
  - platform: Eventbrite
    url: https://www.eventbrite.com/o/3532281089
next_event:
  date: 2027-03-03
  city: "Mount Laurel"
  url: https://www.eventbrite.com/e/2027-beyond-the-glass-ceiling-awards-gala-tickets-2005469607582
  title: "2027 Beyond the Glass Ceiling Awards Gala"
socials:
  - https://www.facebook.com/NAWBOSJ
  - https://www.twitter.com/nawbosj
  - https://www.instagram.com/nawbosj
  - https://www.youtube.com/channel/UCVtBCneuaeVzmTuNr8rBKdw
```
- **Note:** Likely chapter of NAWBO. 2027 Beyond the Glass Ceiling Awards Gala, Wednesday, March 3, 2027, is upcoming and outside the past-12-month count. NextGen tier is for students and early-stage founders.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.nawbosouthjersey.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.eventbrite.com/e/2027-beyond-the-glass-ceiling-awards-gala-tickets-2005469607582?aff=oddtdtcreator (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.nawbosouthjersey.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Burlington County Regional Chamber — Women's Business Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; directory link returned HTTP 404; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.bcrcc.com/committees-councils-and-networks-oh-my/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://bcrcc.com/committees-councils-and-networks-oh-my/ (HTTP 404); http://www.bcrcc.com/committees-councils-and-networks-oh-my/ (HTTP 404); http://bcrcc.com/committees-councils-and-networks-oh-my/ (HTTP 404). No socials added.

### Middlesex County Regional Chamber — Women in Business Committee
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; possibly dormant; directory link is a past summit page (October 20, 2022); no fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://www.mcrcc.org/events/
next_event:
  date: 2027-01-15
  city: "New Brunswick"
  url: https://www.mcrcc.org/event/january-new-member-orientation/
  title: "January New Member Orientation"
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.mcrcc.org/event/womens-leadership-summit-4/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.mcrcc.org/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Executive Women of New Jersey (EWNJ)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ewnj.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: executive
access:
  join_route: not-stated
  asks_for: "'While most of our events are exclusive to members, we host events that are open to nonmembers.'"
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
```
- **Note:** Stated audience: "increasing the presence of women in boardrooms and top leadership of New Jersey companies". News items mention 2026 scholarships and the 2026 gala without dates. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://ewnj.org; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### IWIRC New Jersey Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://iwirc.com/networks/new-jersey/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual recruiting event and Annual Members and Sponsors Only Holiday Party"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://iwirc.com/events/
```
- **Note:** Likely network of IWIRC. Scope question: insolvency and restructuring. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.iwirc.com/networks/new-jersey (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### NJ ACE Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; site returned HTTP 404 "Site Not Configured"; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://njacenet.org/home/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.njacenet.org/home/ (HTTP 404); http://njacenet.org/home/ (HTTP 404); http://www.njacenet.org/home/ (HTTP 404). No socials added.

### Commerce and Industry Association of New Jersey — Women in Commerce Forum
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.cianj.org/women-in-commerce-forum/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://members.cianj.org/calendar
```
- **Note:** Business association women's forum. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.cianj.org/women-in-commerce-forum/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Princeton Mercer Regional Chamber — Women in Business Alliance
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; plain fetch returned HTTP 403; opened in the browser 2026-12-27 morning, a committee roster page with no program details, dates or prices; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://njconferenceforwomen.growthzoneapp.com/women-in-business-committee; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Somerset County Business Partnership — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.scbp.org/programs/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://members.scbp.org/events-calendar
```
- **Note:** No prices, schedule or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.scbp.org/programs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### South Jersey Women in Business (SJWIB)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.sjwib.org/ (official-site, verified_by: assistant)
```yaml
access:
  join_route: not-stated
  asks_for: "'Visitors are welcome with pre-registration.'; 'each core profession can be represented by only one member'"
offer_schedules:
  - offer: "Member meetings, 2nd and 4th Tuesday of the month"
    schedule: {frequency: biweekly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.sjwib.org/events.html
socials:
  - https://www.facebook.com/pages/South-Jersey-Women-in-Business-SJWIB/224551777592234
  - https://www.linkedin.com/company/south-jersey-women-in-business/
```
- **Note:** Membership "ranging from CEO's to entrepreneurs to managers". No dues shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.sjwib.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.sjwib.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Gateway Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://gatewaychamber.com/women-in-business/ (official-site, verified_by: assistant)
```yaml
outcomes_claimed:
  - kind: other
    claim: "'500+ Women Engaged', '20+ Programs & Events Hosted', '100+ Businesses Represented'"
    basis: claimed
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-06-24
      title: "Live, Learn & Lead"
      url: https://gatewaychamber.com/women-in-business/
```
- **Note:** Chamber women's network. Audience includes "professionals, entrepreneurs, executives, and emerging leaders". No prices shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://gatewaychamber.com/women-in-business/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Eastern Monmouth Area Chamber — Women in Business Committee
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://business.emacc.org/groups/grouproster/women-in-business-committee-43 (official-site, verified_by: assistant; opened in the browser after plain fetch returned HTTP 403)
```yaml
offer_schedules:
  - offer: "Meetings"
    schedule: {frequency: monthly}
  - offer: "Events"
    schedule: {frequency: quarterly}
```
- **Note:** "Meetings are held monthly. Events are held quarterly." No prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.emacc.org/groups/grouproster/women-in-business-committee-43; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Union County Women Mean Business (UCWMB)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/2026-2/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Union County Women Mean Business Summit"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-05-27
      title: "2026 Union County Women Mean Business Summit"
      url: https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/2026-2/
event_platforms:
  - platform: own-site
    url: https://ucnj.org/calendar/
  - platform: TicketLeap
    url: https://events.ticketleap.com/tickets/summit-chorale/winter-concert-2026
next_event:
  date: 2027-01-09
  url: https://concordsingers.org/
  title: "Sit by the Fireside – Concord Singers’ 50th Anniversary Concert"
```
- **Note:** County government program. Supports "women at every stage of their professional journey". No ticket price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://ucnj.org/department-of-economic-development/office-on-women/union-county-women-mean-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://ucnj.org/calendar/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Jersey Shore Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; thin page with no events or dates; no fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: http://business.jerseyshorechambernj.com/events/
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://jerseyshorechambernj.com/women-in-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women Entrepreneurship Week
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Fetch failed with a TLS error (send failure, broken pipe) on https://womenentrepreneurshipweek.com/; no fields filled. Needs a browser.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://womenentrepreneurshipweek.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.womenentrepreneurshipweek.com/ (unreachable: SSLError); http://womenentrepreneurshipweek.com/ (unreachable: ConnectionError); http://www.womenentrepreneurshipweek.com/ (unreachable: ConnectionError). No socials added.

### Girl Boss Networking Of New Jersey
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/girl-boss-networking-of-new-jersey/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/girl-boss-networking-of-new-jersey/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### All-Jersey Womens Business Group
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/alljersey/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/alljersey/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### She Networks NJ
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/she-networks-nj-women-connecting-locally/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/she-networks-nj-women-connecting-locally/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### SheEO Marketing
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/sheeo-marketing/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/sheeo-marketing/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### New Jersey Make Mine a Million $ Business Meetup
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/njm3meetup/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/njm3meetup/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### Women in Business Networking and Wellness
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/women-networking-wellness/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/women-networking-wellness/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### SheTek
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://shetek.net/ and https://shetek.net/events/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "The Outlet 36 webinar"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'Free Webinar'"
    basis: claimed
offer_schedules:
  - offer: "The Outlet webinar series"
    schedule: {frequency: irregular}
  - offer: "SheTek Tech Mentorship Program"
    schedule: {frequency: cohort-based}
events_12m:
  count: 8
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2025-12-11
      title: "Outlet 31 – Beyond Automation Building the Future of Human–AI"
      url: https://shetek.net/events/
    - date: 2026-02-26
      title: "Outlet 32 - How to Turn AI Learning into Resume-Ready Experience"
      url: https://shetek.net/events/
    - date: 2026-03-26
      title: "The AI Advantage: in-person networking night, Princeton"
      url: https://shetek.net/events/
      city: "Princeton"
    - date: 2026-03-27
      title: "The AI Advantage: virtual conference"
      url: https://shetek.net/events/
    - date: 2026-06-25
      title: "The Outlet 33: The AI Legal Landscape"
      url: https://shetek.net/events/
    - date: 2026-07-30
      title: "SheTek Summer Connect - In Person Networking Event"
      url: https://shetek.net/events/
    - date: 2026-10-14
      title: "The Outlet 34: The AI Era – a Call for a New Social Framework"
      url: https://shetek.net/events/
    - date: 2026-12-02
      title: "The Outlet 35: From Invisible to Influential: AI Empowered"
      url: https://shetek.net/events/
event_platforms:
  - platform: own-site
    url: https://shetek.net/our-programs/webinars/
  - platform: own-site
    url: https://shetek.net/events/
next_event:
  date: 2027-01-14
  url: https://shetek.net/the-outlet-36-human-edge-tech-moves-fast-people-skills-move-you-forward/
  title: "The Outlet 36: Human Edge - Tech moves fast. People skills move you forward."
socials:
  - https://www.youtube.com/channel/UCyJJZCIuUZrxc2S5h_U8xbA
  - https://www.facebook.com/shetekglobal
  - https://www.linkedin.com/company/shetek/
  - https://www.twitter.com/SheTekGlobal
  - https://www.instagram.com/shetekglobal
```
- **Note:** Upcoming The Outlet 36, Jan 14, 2027, free webinar. Membership cost not shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event, event city.
- **Source:** https://shetek.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://shetek.net/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://shetek.net/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Jersey Shore Women in Tech (JSWT)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; possibly dormant; site shows 2018–2019 campaigns and a 2022 copyright; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/jersey-shore-women-in-tech/
socials:
  - https://www.linkedin.com/company/jersey-shore-women-in-tech/
  - https://www.facebook.com/groups/jerseyshorewomenintech
  - https://www.twitter.com/jswomentech
  - https://www.instagram.com/jersey_shore_women_in_tech
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.jerseyshorewomenintech.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.jerseyshorewomenintech.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Work Like a Girl (Work Like a Girl NJ)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; own site not opened because robots.txt returned HTTP 403. Luma event page read for the candidate row only.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.worklikeagirl.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### BizBestie Walk
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.bizbestiewalk.com/about and https://www.bizbestiewalk.com/membership (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Directory Member"
    kind: dues-tier
    amount: 192
    period: year
    includes: "'Billed annually at $192/year'; currency not stated"
    basis: claimed
  - name: "Community Member"
    kind: dues-tier
    amount: 396
    period: year
    includes: "'Billed annually at $396/year'; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "'Membership fees are non-refundable.'"
access:
  join_route: open
  asks_for: "'Enrollment Reopens in 2027'; 2027 waitlist"
offer_schedules:
  - offer: "BizBestie Connects virtual networking (4 per year)"
    schedule: {frequency: quarterly}
  - offer: "Member Hangouts, monthly on Third Thursdays"
    schedule: {frequency: monthly}
  - offer: "Blind Date w/a BizBestie (6 per year)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: Luma
    url: https://luma.com/bizbestiewalk
  - platform: Luma
    url: https://luma.com/bizbestiewalk?tag=virtual
next_event:
  date: 2027-01-11
  url: https://luma.com/bizbestie-connects-virtual-jan-11
  title: "BizBestie Connects ✦ Virtual Networking"
socials:
  - https://www.instagram.com/bizbestiewalk
  - https://www.facebook.com/bizbestiewalk
```
- **Note:** "Women entrepreneurs ages 18+ are welcome." Events list did not render.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.bizbestiewalk.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/bizbestiewalk (event-listing, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://www.bizbestiewalk.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's Center for Entrepreneurship (WCEC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.wcecnj.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.wcecnj.org/events/
socials:
  - https://www.instagram.com/wcecnj
  - https://www.twitter.com/wcecnj
  - https://www.facebook.com/wcecnj
  - https://www.youtube.com/channel/UC-hzxVqPe6nRpOJ0FfuoLvw
  - https://www.linkedin.com/company/wcecnj/
```
- **Note:** "free, to low-cost training and counseling"; amounts not shown. SBA-funded women's business centre.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.wcecnj.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://www.wcecnj.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Life Science Women's Network — NJ Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://lifesciwomen.org/ and https://luma.com/7bu2m49a (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-12-03
      title: "Life Science Women's Network New Jersey Chapter Hosted by Princeton Innovation Center BioLabs"
      url: https://luma.com/7bu2m49a
      city: "Princeton"
event_platforms:
  - platform: own-site
    url: https://lifesciwomen.org/about_the_network/webinars/
```
- **Note:** Likely chapter of LSWN. The inaugural event on Luma (https://luma.com/tegueg4j) shows no date. No dues shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://lifesciwomen.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://luma.com/7bu2m49a (event-listing, verified_by: assistant; checked 2026-12-27; supports: events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### The Jersey Girls Networking and Social Club
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; no official URL of its own. Eventbrite event and organizer pages read for the candidate row only.
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### JerseySTEM
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://jerseystem.org/ and https://jerseystem.org/programs/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "JerseySTEM programs"
    kind: program-fee
    amount: 0
    includes: "'at no cost to their families'; 'free, 10-session after-school programs'"
    basis: claimed
top_career_stage: student
offer_schedules:
  - offer: "10-session after-school programs"
    schedule: {frequency: cohort-based}
    program_structure:
      intake: "10-session / 10-week programs for middle school girls"
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
```
- **Note:** Audience is middle school girls, recorded as student. "100% volunteer-powered".
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Girls Inc. of Greater Philadelphia & Southern New Jersey
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://girlsincpa-nj.org/what-we-do/our-programs/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girlsincpa-nj.org/events/
socials:
  - https://www.linkedin.com/company/girls-inc-of-greater-philadelphia-southern-new-jersey/
  - https://www.twitter.com/girlsinc_panj
```
- **Note:** Likely affiliate of Girls Inc. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://girlsincpa-nj.org/what-we-do/our-programs (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://girlsincpa-nj.org/what-we-do/our-programs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girls in Robotics (GiR)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://girlsinrobotics.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
```
- **Note:** Workshop dates shown (October 2025, Feb 2025) have no day, so not listed. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Bridgeport Regional Business Council — Women's Leadership Network (WLN)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.brbc.org/womens-leadership-network (official-site, verified_by: assistant)
```yaml
top_career_stage: executive
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://web.brbc.org/events
```
- **Note:** "WLN is open to women at every career stage. Early career professionals, established managers, executives, and business owners". No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.brbc.org/womens-leadership-network (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### PowHERful Connections Women's Networking Series (Central Connecticut Chambers of Commerce)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://business.centralctchambers.org/event-calendar/Details/powherful-connections-women-s-networking-series-1226722?sourceTypeId=Website (official-site, verified_by: assistant; opened in the browser after plain fetch returned HTTP 403)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
```
- **Note:** "The Central CT Chambers of Commerce's women's-only networking group." The dated event on the page, Tuesday, February 11, 2025, is outside the 12-month window. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://business.centralctchambers.org/event-calendar/Details/powherful-connections-women-s-networking-series-1226722?sourceTypeId=Website; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 403). No socials added.

### Connecticut Society for Women Environmental Professionals (SWEP-CT)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.swep-ct.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "SWEP-CT Quarterly Social"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.swep-ct.org/events
next_event:
  date: 2027-01-20
  city: "Hartford"
  url: https://www.swep-ct.org/event-6953527
  title: "SWEP-CT Quarterly Social"
socials:
  - https://www.linkedin.com/company/swep-ct/
```
- **Note:** Likely chapter of SWEP. Upcoming Quarterly Social Wednesday, January 20, 2027, Hartford. "Membership is open to all regardless of gender." Scope question: environmental professionals.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.swep-ct.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.swep-ct.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Connecticut Women's Club
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.connecticutwomensclub.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.connecticutwomensclub.com/events
socials:
  - https://www.instagram.com/connecticutwomensclub
```
- **Note:** Scope question: women's social club. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.connecticutwomensclub.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.connecticutwomensclub.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### CT ACE Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ctacewomensnetwork.org/ and https://www.ctacewomensnetwork.org/become-a-member (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Individual Membership"
    kind: dues-tier
    amount: 50
    period: year
    includes: "'$50.00 Every year'; currency not stated"
    basis: claimed
  - name: "Graduate Student Discount"
    kind: dues-tier
    amount: 30
    period: year
    includes: "'Currently Enrolled Graduate Student Discount $30 per year'"
    basis: claimed
  - name: "Life-time Membership"
    kind: dues-tier
    amount: 250
    period: one-time
    includes: "'$250.00 One time'"
    basis: claimed
  - name: "Institutional Membership (GOLD Level Sponsorship)"
    kind: dues-tier
    amount: 1000
    period: year
    includes: "'$1,000.00 Every year'"
    basis: claimed
offer_schedules:
  - offer: "Annual Conference"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.ctacewomensnetwork.org/events
socials:
  - https://www.facebook.com/ACEWomensNetworkCT
  - https://www.linkedin.com/company/ace-women-s-network-connecticut/
  - https://www.instagram.com/ctacewomens
```
- **Note:** Annual Conference 2027 is March 18, 2027, upcoming. Higher education audience.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://www.ctacewomensnetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.ctacewomensnetwork.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WIB-Connecticut (Women In Bio)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB_Connecticut.aspx (official-site, verified_by: assistant)
```yaml
top_career_stage: executive
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
next_event:
  date: 2027-01-08
  url: https://engage.womeninbio.org/EventDetail?EventKey=NA010827
  title: "WIB-National: Power Connect – Exclusive Members-Only Speed Networking"
socials:
  - https://www.linkedin.com/showcase/wib-connecticut/
```
- **Note:** Likely chapter of Women In Bio. EWIB-Connecticut is "an inclusive network of executive women working in Connecticut's bioscience community". Upcoming events listed are WIB-National events. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added next_event.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB_Connecticut.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://engage.womeninbio.org/Web/Shared_Content/Web/Find-Your-Chapter/WIB_Connecticut.aspx (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Business CT
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Fetch failed with a TLS handshake failure on https://womeninbusinessct.com/; no fields filled. Needs a browser.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://womeninbusinessct.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.womeninbusinessct.com/ (unreachable: SSLError); http://womeninbusinessct.com/ (HTTP 409); http://www.womeninbusinessct.com/ (HTTP 409). No socials added.

### Women in Manufacturing (WiM) — Connecticut Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.womeninmanufacturing.org/connecticut/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.womeninmanufacturing.org/upcoming-events/
  - platform: own-site
    url: https://www.womeninmanufacturing.org/upcoming-events/?pastevents=1&paged=1
socials:
  - https://www.linkedin.com/company/women-in-manufacturing-connecticut/
  - https://www.facebook.com/WIMConnecticut
```
- **Note:** Likely chapter of Women in Manufacturing. Scope question: manufacturing. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.womeninmanufacturing.org/connecticut/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.womeninmanufacturing.org/upcoming-events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.womeninmanufacturing.org/connecticut/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Greater Danbury Chamber — Women's Business Council (WBC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://danburychamber.com/councils/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://danburychamber.com/councils/
  - platform: own-site
    url: https://business.danburychamber.com/member-events
```
- **Note:** Chamber women's network. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.danburychamber.com/wbc/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women's Business League — Fairfield County Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; chapter link returned HTTP 404; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://womensbusinessleague.com/chapters/connecticut-womens-networking/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.womensbusinessleague.com/chapters/connecticut-womens-networking/ (HTTP 404); http://womensbusinessleague.com/chapters/connecticut-womens-networking/ (HTTP 404); http://www.womensbusinessleague.com/chapters/connecticut-womens-networking/ (HTTP 404). No socials added.

### Women's Networking Group (WNG)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://wngct.com/membership and https://wngct.com/events (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Inner Circle Membership"
    kind: dues-tier
    amount: 1500
    period: year
    includes: "'1500 Yearly', 'No Setup Fee', 'Valid for 12 months', 'Automatic Renewal'; currency not stated"
    basis: claimed
  - name: "Inner Circle Membership, quarterly pay plan"
    kind: dues-tier
    amount: 375
    includes: "'375 Quarterly', '$15 Setup Fee'; billed per quarter; price_period has no quarter value; currency not stated"
    basis: claimed
  - name: "Quarterly pay plan setup fee"
    kind: initiation-fee
    amount: 15
    period: one-time
    includes: "'$15 Setup Fee'"
    basis: claimed
offer_schedules:
  - offer: "Signature Monthly Networking Meetings"
    schedule: {frequency: monthly}
  - offer: "Monthly Social Events"
    schedule: {frequency: monthly}
  - offer: "Coffee & Connections"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://wngct.com/events
cost_terms:
  refund_note: "Private coaching, masterminds, courses, programs and products have no cancellation policy; the member remains responsible for the full cost."
socials:
  - https://www.instagram.com/womensnetworkinggroup
  - https://www.facebook.com/groups/878329932244707
  - https://www.linkedin.com/company/women-s-networking-group-of-fairfield-county/
```
- **Note:** Upcoming events are listed without a year, so none counted. "10 meetings annually".
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, cost_terms.
- **Source:** https://www.wngct.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://wngct.com/terms-of-use (official-site, verified_by: assistant; checked 2026-12-27; supports: cost_terms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://wngct.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WAVES | Women's Networking (CT River Valley Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; menu link goes to a Flickr album; no fields filled.
```yaml
event_platforms:
  - platform: own-site
    url: https://www.crvchamber.org/networking-groups
```
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.crvchamber.org/networking-groups (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Woman Owned Greenwich
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; domain redirected to an unrelated casino site (HTTP 503); no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 503) on https://www.womanownedgreenwich.org/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 503). Other attempts: https://womanownedgreenwich.org/ (HTTP 503); http://www.womanownedgreenwich.org/ (HTTP 503); http://womanownedgreenwich.org/ (HTTP 503). No socials added.

### Southeastern Connecticut Women's Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; domain appears parked; robots.txt returned 403; no fields filled.
- **Event backfill (2026-12-27):** Skipped because robots.txt disallows automated access. Not opened.
- **Socials backfill (2026-12-27):** Skipped because robots.txt disallows automated access. No socials added.

### Hamden Regional Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://hamdenregionalchamber.com/connect/networking-groups/women-in-business/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Lunch and Learn donation"
    kind: event-ticket
    amount: 10
    period: per-event
    includes: "'Lunch and Learn Donation: $10'; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "WIB lunch and learn gatherings, 4th Thursday of each month"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://cca.hamdenregionalchamber.com/evtlistingmainsearch.aspx
```
- **Note:** Donations fund scholarships for two Hamden High School female seniors.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://hamdenregionalchamber.com/connect/networking-groups/women-in-business/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Connecticut Bar Association — Women in the Law Section
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ctbar.org/members/sections-and-committees/sections/women-in-the-law (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Pathways to Leadership for Women Lawyers"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.ctbar.org/events-education/events
```
- **Note:** Scope question: law section. A news item dates the 2026 Pathways event March 5, without an event page link. No dues shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ctbar.org/members/sections-and-committees/sections/women-in-the-law (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: crawl-delay 120.0 seconds). No socials added.

### Greater Manchester Chamber — Chamber Women's Network Series
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.manchesterchamber.com/chamber-womens-network-series/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Women's Network Series"
    schedule: {frequency: annual}
    program_structure:
      intake: "'a dynamic six-month program building up to GMCC's Women's Conference in December'"
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.manchesterchamber.com/chamber-womens-network-series/
  - platform: own-site
    url: http://business.manchesterchamber.com/eventcalendar
```
- **Note:** "Stay tuned on 2026's Women's Network Series!" No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.manchesterchamber.com/chamber-womens-network-series/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Middlesex County Chamber — Women's Leadership Collaborative
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.middlesexchamber.com/womens-leadership-collaborative/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://business.middlesexchamber.com/events/calendarcatgid/6
```
- **Note:** Past events named without dates. Mentor program "Coming Soon". No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.middlesexchamber.com/womens-leadership-collaborative/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Network of Executive Women (NEW)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://networkofexecutivewomen.org/ and https://networkofexecutivewomen.org/prospective-members (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Annual individual membership"
    kind: dues-tier
    amount: 75
    period: year
    includes: "'Annual individual membership dues are $75 per person'; currency not stated"
    basis: claimed
  - name: "Admin fee for members not volunteering"
    kind: add-on
    amount: 50
    period: year
    includes: "'Members who don't hold a board position or participate as volunteers will be subject to a $50 admin fee.'"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "'In the unlikely event that your membership is not approved then the dues will be returned to you.'"
  expensable: stated
  expensable_note: "'Payment of membership dues is deductible for most Network members as an ordinary business expense.'"
top_career_stage: executive
access:
  join_route: application
  selectivity: selective
  asks_for: "membership application reviewed by the Membership Committee; limited to women in management, professionals or entrepreneurs involved in decision and policy making"
offer_schedules:
  - offer: "Monthly luncheons"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://networkofexecutivewomen.org/upcoming-events-1
socials:
  - https://www.facebook.com/networkofexecutivewomen
  - https://www.instagram.com/netexecwomen
  - https://www.linkedin.com/company/network-of-executive-women-milford-ct/
```
- **Note:** Upcoming Monthly Luncheon Jan 5, 2027. Members not attending 4+ events a year may be declined renewal. Affiliate of the Milford Regional Chamber of Commerce.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://networkofexecutivewomen.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://networkofexecutivewomen.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women's AM Network (Greater New Britain Chamber / YMCA of New Britain)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; directory link returned HTTP 404; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://greaternewbritainchamber.com/event/womens-am-network/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.greaternewbritainchamber.com/event/womens-am-network/ (HTTP 404); http://greaternewbritainchamber.com/event/womens-am-network/ (HTTP 404); http://www.greaternewbritainchamber.com/event/womens-am-network/ (HTTP 404). No socials added.

### Greater New Haven Chamber — Women in Networking
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://gnhcc.com/councils-committees (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women in Networking meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://gnhcc.com/events?hsLang=en
  - platform: own-site
    url: https://gnhcc.com/events
```
- **Note:** Chamber women's network. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://gnhcc.com/councils-committees (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### The New Haven Club of NANBPWC
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.thenewhavenclub.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Safe Space Sundays, every 4th Sunday on Zoom"
    schedule: {frequency: monthly}
events_12m:
  count: 2
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-04-18
      title: "Membership Informational"
      url: https://www.thenewhavenclub.org/
      city: "New Haven"
    - date: 2026-04-21
      title: "Thrive360 (April 21-25, 2026)"
      url: https://www.thenewhavenclub.org/
event_platforms:
  - platform: own-site
    url: https://www.thenewhavenclub.org/programs-events
```
- **Note:** Likely chapter of NANBPWC. No dues shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.thenewhavenclub.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Greater Valley Chamber — Women In Networking Council (WIN)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://greatervalleychamber.com/industry-peer-councils/ (official-site, verified_by: assistant)
```yaml
outcomes_claimed:
  - kind: funding
    claim: "'distributed over $90,000 in grants to date, directly supporting the growth of women-owned businesses in our community'"
    basis: claimed
offer_schedules:
  - offer: "WIN Council meetings, 2nd Tuesday of each month"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
```
- **Note:** No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Greater Southington Chamber — Women's Leadership Network
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.southingtonchamber.com/womens-leadership-network-arguing-without-conflict/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Woman to Woman Facilitated Discussion Series"
    schedule: {frequency: bi-monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.southingtonchamber.com/events/
```
- **Note:** Post dated May 24th, 2024. "meet bi-monthly" recorded as bi-monthly; wording could mean twice a month (U).
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.southingtonchamber.com/womens-leadership-network-arguing-without-conflict/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women of Stamford
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; HTTP 404 Wix domain error on https://www.womenofstamford.com/; no fields filled. Needs a browser.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://www.womenofstamford.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://womenofstamford.com/ (HTTP 404); http://www.womenofstamford.com/ (HTTP 404); http://womenofstamford.com/ (HTTP 404). No socials added.

### Women's Business Development Council (WBDC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://ctwbdc.org/ and https://ctwbdc.org/about/sba-womens-business-center/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://ctwbdc.org/events/past-events/
socials:
  - https://www.linkedin.com/company/109841/
  - https://www.instagram.com/ctwbdc
  - https://www.facebook.com/ctwbdc
```
- **Note:** Hosts four SBA Women's Business Centers. "no-cost business advising session". Upcoming Happy Hour Meet Up (Stamford), 1/26/2027.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://ctwbdc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://ctwbdc.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### CT Women's Business Networking
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
```yaml
event_platforms:
  - platform: Meetup
    url: https://www.meetup.com/womeninbiz/
```
- **Event backfill (2026-12-27):** terms-skip (meetup.com). Site not opened; only facts already in the registry were used.
- **Source:** https://www.meetup.com/womeninbiz/ (event-listing, verified_by: none; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Skipped (meetup.com). Site not opened.

### Connecticut Women's Council (CWC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://cwcouncil.org/ and https://cwcouncil.org/how-to-join/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Annual dues"
    kind: dues-tier
    amount: 225
    period: year
    includes: "'$225 for annual dues'; currency not stated"
    basis: claimed
  - name: "Initiation fee"
    kind: initiation-fee
    amount: 50
    period: one-time
    includes: "'a one-time $50 initiation fee'"
    basis: claimed
top_career_stage: mid-career
access:
  join_route: application
  selectivity: not-stated
  asks_for: "Member Application and a biography or resume; membership committee follows up; guest visit to a program"
offer_schedules:
  - offer: "Monthly lunch gatherings in Downtown Hartford"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://cwcouncil.org/members/events/
socials:
  - https://www.facebook.com/groups/183997768316124
  - https://www.linkedin.com/company/connecticut-women-s-council/
```
- **Note:** Criteria include "Be on a professional career path with five or more years of experience", recorded as mid-career on the ladder.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://cwcouncil.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://cwcouncil.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### FemCity — West Hartford
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; chapter link returned HTTP 404 and no Connecticut chapter is on the locations page; no fields filled.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://femcity.com/west-hartford-ct; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.femcity.com/west-hartford-ct (HTTP 404); http://femcity.com/west-hartford-ct (HTTP 404); http://www.femcity.com/west-hartford-ct (HTTP 404). No socials added.

### West Hartford Women in Networking (WWIN)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; possibly dormant; only dated item on the homepage is a September 2016 report; no fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Windsor Women's Networking (Windsor Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://app.windsorcc.org/calendar/Details/windsor-women-s-networking-1314305?sourceTypeId=Hub (official-site, verified_by: assistant; opened in the browser after plain fetch returned HTTP 403)
```yaml
access:
  join_route: open
  asks_for: "not stated; "Open to chamber members and non-members!""
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
```
- **Note:** The dated event on the page, Wednesday, May 21, 2025, is outside the 12-month window. No prices shown.
- **Event backfill (2026-12-27):** Failed to load (HTTP 403) on https://app.windsorcc.org/calendar/Details/windsor-women-s-networking-1314305?sourceTypeId=Hub; no new fields filled.

### eWomenNetwork — Greater Hartford Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ewomennetwork.com/chapters/673 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.ewomennetwork.com/event
socials:
  - https://www.facebook.com/ewngreaterhartford
```
- **Note:** Likely chapter of eWomenNetwork. Chapter page names an Executive Managing Director. Upcoming local events in January and February 2027. No chapter prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ewomennetwork.com/chapters/673 (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.ewomennetwork.com/chapters/673 (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### HAYVN Entrepreneurial Women's Collective (EWC)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://hayvn.com/ewc_entrepreneur_women/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Monthly meeting, HAYVN member early bird"
    kind: event-ticket
    amount: 25
    period: per-event
    includes: "'$25 Early Bird (ends one week prior to event)'; currency not stated"
    basis: claimed
  - name: "Monthly meeting, HAYVN member"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "'$35 (one week leading up to event)'; currency not stated"
    basis: claimed
  - name: "Monthly meeting, non-HAYVN member general admission"
    kind: event-ticket
    amount: 50
    period: per-event
    includes: "'General Admission: $50'; currency not stated"
    basis: claimed
offer_schedules:
  - offer: "Monthly meetings"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-27
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://hayvn.com/events/
  - platform: own-site
    url: https://hayvn.com/podcasts-and-more/webinars/
  - platform: Humanitix
    url: https://events.humanitix.com/host/hayvn-coworking
next_event:
  date: 2026-12-29
  url: https://hayvn.com/event/morning-meditation-walk-2026/2026-12-29/
  title: "Morning Meditation & Walk"
```
- **Note:** Program of HAYVN coworking. Next meeting January 21, 2027.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event. No additional published cancellation steps confirmed on the pages opened.
- **Source:** https://hayvn.com/ewc_entrepreneur_women/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://events.humanitix.com/entrepreneurial-women-s-collective-ewc?accesscode=HAYVNGUEST (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://hayvn.com/events/ (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Empower Women's Networking (Empower Business Connection)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; own site returned HTTP 404. Chamber event page read for the candidate row only.
- **Event backfill (2026-12-27):** Failed to load (HTTP 404) on https://empowerbusinessconnection.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (HTTP 404). Other attempts: https://www.empowerbusinessconnection.com/ (HTTP 404); http://empowerbusinessconnection.com/ (HTTP 404); http://www.empowerbusinessconnection.com/ (HTTP 404). No socials added.

### CT Tech Council — Women of Innovation
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Source:** https://www.ct.org/womenofinnovation (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women of Innovation Awards event"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-10-27
      title: "21st Women of Innovation Awards Event, Branford"
      url: https://www.ct.org/womenofinnovation
event_platforms:
  - platform: own-site
    url: https://www.ct.org/copy-of-events
  - platform: own-site
    url: https://www.ct.org/event-details/ai-at-work-in-ct-work-in-the-genai-era-from-ai-pilots-to-ai-native-organizations
  - platform: Tickettailor
    url: https://www.tickettailor.com/events/ctc/1317952
```
- **Note:** Scope question: awards program of a tech trade association.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ct.org/womenofinnovation (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://www.ct.org/copy-of-events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in Tech Stamford (WITS)
- **Section:** United States (US)
- **Checked:** 2026-12-27
- **Status:** Lead only; Meetup group, not opened; no fields filled.
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WISEST (Women in Scholarship, Engineering, Science & Technology)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.ualberta.ca/en/women-in-scholarship-engineering-science-technology/index.html (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.su.ualberta.ca/events/
socials:
  - https://www.facebook.com/WISESTualberta
  - https://www.instagram.com/wisestualberta
  - https://www.linkedin.com/company/wisestualberta/
```
- **Note:** Programs named include Choices Conference, SET Conference, Summer Research Program and mentoring. The $20,000 figure is a fundraising goal, not a price. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.ualberta.ca/en/events/index.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.ualberta.ca/en/women-in-scholarship-engineering-science-technology/index.html (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WiSER (Women in Science, Engineering & Research)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://wiseredmonton.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Annual Industry Mixer"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-11-14
      title: "WiSER's Annual Industry Mixer 2026"
      url: https://wiseredmonton.com/
event_platforms:
  - platform: own-site
    url: https://wiseredmonton.com/programs/
socials:
  - https://www.facebook.com/wiseredmonton
  - https://www.twitter.com/wiseredmonton
  - https://www.linkedin.com/company/wiseredmonton/
  - https://www.instagram.com/wiseredmonton
```
- **Note:** Aimed at graduate students and early-career professionals. A September 28 financial literacy workshop is mentioned without a year, so it is not counted. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wiseredmonton.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://wiseredmonton.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### UA-WiSE (University of Alberta Women in Science and Engineering)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.uawise.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.uawise.com/events
socials:
  - https://www.facebook.com/ualbertawise
  - https://www.instagram.com/ualbertawise
  - https://www.twitter.com/ualbertawise
```
- **Note:** 'empowering all undergraduate students underrepresented in STEM fields'. BTA 2026 is named without a date. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.uawise.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts.
- **Source:** https://www.uawise.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WISE UCalgary (Women in Science and Engineering)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.uofcwise.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Skipped because robots.txt disallows automated access. No socials added.

### WiCS — University of Waterloo (Women in Computer Science)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://uwaterloo.ca/women-in-computer-science/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://uwaterloo.ca/women-in-computer-science/programs-events
next_event:
  date: 2027-01-21
  url: https://uwaterloo.ca/women-in-computer-science/events/wics-x-okta-leveraging-ai-build-security-tooling-and-staying
  title: "WiCS x Okta: Leveraging AI to Build Security Tooling —and Staying Employed in the Process"
socials:
  - https://www.instagram.com/uwaterloowics
```
- **Note:** December Newsletter 2026 is dated Tuesday, December 8, 2026; it is a newsletter, not an event. WiCS CON 2026 and other programs are named without dates. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://uwaterloo.ca/women-in-computer-science/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Source:** https://uwaterloo.ca/women-in-computer-science/events?type[26]=26 (official-site, verified_by: assistant; checked 2026-12-27; supports: next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://uwaterloo.ca/women-in-computer-science/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### UofT WiCS (Women in Computer Science, University of Toronto)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### UBC WiCS
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.ubcwics.com/ (official-site, verified_by: assistant; direct page text was only the site name; page read through the page reader)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Listed events: WiCS Intro to Agentic Coding Workshop January 12, WiCS x Tri-Mentorship: LeetCode Jam January 26, WiCS Black History Month Event February 4, and WiCS Valentine's Social February 11. No year is shown, so none are counted. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### SFU WiCS
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### WWEST (Westcoast Women in Engineering, Science & Technology)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://wwest.mech.ubc.ca/ (official-site, verified_by: assistant; direct request returned a browser verification page; page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.ubc.ca/landing/events.html
```
- **Note:** The listed page says it is an archive of WWEST 2010-2015 and points to www.wwest.ca for current information. That other site was not opened. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wwest.mech.ubc.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### CybHER MRU
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.cybher.ca/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.cybher.ca/events
socials:
  - https://www.instagram.com/cybher.mru
```
- **Note:** 'Upcoming Events' says 'Stay tuned!' No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://www.cybher.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://www.cybher.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### WiCS — University of Windsor
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://wics-uwindsor.ca/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://wics-uwindsor.ca/events
socials:
  - https://discord.gg/eMMbzfKxJc
  - https://github.com/UWinWiCS
```
- **Note:** Recent events listed are August 2nd, 2025 and April 4th, 2025, both before the events window. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wics-uwindsor.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://wics-uwindsor.ca/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Ada's Team (University of Alberta)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.adahacks.ca/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page title is 'AdaHacks 2027'. The page description calls it a student-led hackathon for women and gender-diverse individuals. No visible page text beyond the title, and no prices or dates shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### SAIT Women in Trades & Technology (WITT)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.sait.ca/events/2027/01/witt-monthly-meet-up (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "WITT Monthly Meet-Up"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://www.sait.ca/events?efilter-0=currentStudentsDomesticOnly%C2%A4tInternationalOnly&indigenousStudents=&internationalStudents=
  - platform: own-site
    url: https://www.sait.ca/events/index
  - platform: Google Calendar
    url: https://calendar.google.com/calendar/r/eventedit?text=WITT+Monthly+Meet-Up+&dates=20270118T1530-0600%2F20270118T1730-0600&details=
next_event:
  date: 2027-01-18
  url: https://www.sait.ca/about-sait/campus/campus-map
  title: "WITT Monthly Meet-up"
```
- **Note:** The listed event is January 18, 2027, outside the events window. Described as casual drop-in gatherings. No price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://www.sait.ca/events/2027/01/witt-monthly-meet-up (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### HerAI: Women in AI/ML (University of Calgary)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://herai.ca/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://www.herai.ca/ (unreachable: SSLError); http://herai.ca/ (unreachable: ConnectionError); http://www.herai.ca/ (unreachable: ConnectionError). No socials added.

### WiCyS student chapters, University of Calgary and University of Alberta
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Algonquin College Women in Tech & Trades (WiTT)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.algonquincollege.com/future-students/women-in-tech-and-trades/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Program for women students in tech and trades, with mentorship and events. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### The Ada Sisterhood (Algonquin College)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://luma.com/nfkcc4gq (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-03-21
      title: "Hack the Barriers"
      url: https://luma.com/nfkcc4gq
      city: "Ottawa"
event_platforms:
  - platform: Luma
    url: https://luma.com/nfkcc4gq
```
- **Note:** Organized by The Ada Sisterhood, a student-led club at Algonquin College. A team-building event on Thursday, March 19 has no year, so it is not counted. No price shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://luma.com/nfkcc4gq (event-listing, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Queen's Women in Computing (QWIC)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://qwic.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://qwic.org/events
socials:
  - https://www.instagram.com/queenswic
  - https://www.instagram.com/qwic_community
  - https://www.facebook.com/QueensWIC
  - https://www.tiktok.com/@queenswic
  - https://www.linkedin.com/company/queens-qwic/
```
- **Note:** '$2000+ in Prizes' is a prize pool, not a price. HackHer is named without a date. No dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://qwic.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 5 social accounts.
- **Source:** https://qwic.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### McMaster Women in Engineering Society (WES)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Ontario Tech ACM-W Student Chapter
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Women in Computer Science, Lakehead University
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### UBCO Girls in Tech
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).
- **Event backfill (2026-12-27):** Skipped (no official URL in candidates.md).
- **Socials backfill (2026-12-27):** Skipped (no official URL in the registry). No socials added.

### Texas Woman's University — Center for Women Entrepreneurs (CWE Accelerator – Austin)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://twu.edu/center-women-entrepreneurs/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Saturday & Quarterly Workshops"
    schedule: {frequency: quarterly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://events.twu.edu/calendar
socials:
  - https://www.facebook.com/TWUCWE
  - https://www.instagram.com/twucwe
  - https://www.twitter.com/TWUCWE
```
- **Note:** The page lists CWE Accelerator locations, including Austin, and Saturday and Quarterly Workshops. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://webapps.twu.edu/calendar/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 3 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://twu.edu/center-women-entrepreneurs/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Girls Who Code at UIC Club
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://wiep.uic.edu/communityoutreach/gwcuic/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "Girls Who Code at UIC Club, 2026-2027"
    kind: program-fee
    amount: 0
    includes: "'FREE'"
    basis: claimed
access:
  join_route: application
offer_schedules:
  - offer: "Club program, September 26, 2026 - April 10, 2027"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "September 26, 2026 - April 10, 2027"
events_12m:
  count: 1
  as_of: 2026-12-25
  coverage: partial
  events:
    - date: 2026-10-31
      title: "In-person Halloween celebration"
      url: https://wiep.uic.edu/communityoutreach/gwcuic/
event_platforms:
  - platform: own-site
    url: https://today.uic.edu/events
```
- **Note:** For 9th-12th grade students. Program application was due Sept. 19, 2026. Most sessions are virtual.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://wiep.uic.edu/communityoutreach/gwcuic/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Women in STEM at UT Austin (WiSTEM) — STEM Girl Day
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://girlday.utexas.edu/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "STEM Girl Day"
    kind: event-ticket
    amount: 0
    includes: "'FREE hands-on' STEM activities; sponsors help 'keep the day free'"
    basis: claimed
offer_schedules:
  - offer: "STEM Girl Day"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://girlday.utexas.edu/events
  - platform: own-site
    url: https://girlday.utexas.edu/events?page=0
next_event:
  date: 2027-02-27
  url: https://girlday.utexas.edu/
  title: "Celebrate #UTGirlDay with @UTWiSTEM"
socials:
  - https://www.facebook.com/utwistem
  - https://www.instagram.com/utwistem
  - https://www.twitter.com/utwistem
  - https://www.linkedin.com/school/utwistem/
```
- **Note:** STEM Girl Day at UT Austin 2027 is Saturday, February 27, 2027, outside the events window. For elementary and middle school students.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, next_event.
- **Source:** https://girlday.utexas.edu/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, next_event)
- **Source:** https://girlday.utexas.edu/events (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://girlday.utexas.edu/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in Business Association (WBA), UT Austin
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.texaswba.org/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/texaswba
  - https://www.instagram.com/texaswba
```
- **Note:** For undergraduates at the University of Texas at Austin. Mentorship program pairs members with upperclassmen. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.texaswba.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Women in CyberSecurity (WiCyS) — MSU Denver Student Chapter
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.msudenver.edu/criminal-justice-criminology/wicys/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/msu_wicys
```
- **Note:** Student chapter at Metropolitan State University of Denver. Album captions name 2026 events without dates. No prices shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://www.msudenver.edu/criminal-justice-criminology/wicys/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### CU Science Discovery — InnovateHER (Grades 7-8)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.colorado.edu/sciencediscovery/innovate-HER-grades-7-8 (official-site, verified_by: assistant)
```yaml
top_career_stage: student
price_tiers:
  - name: "InnovateHER summer camp"
    kind: program-fee
    amount: 595
    period: per-event
    includes: "'$595'; currency not stated; 2027 summer camp, sessions June 8-12 and July 13-17"
    basis: claimed
cost_terms:
  refund: partial
  refund_note: "Cancellations more than 30 days before the start incur a $35 administrative fee. No refunds within 30 days. Full refund if Science Discovery cancels the camp."
  free_trial: not-stated
  expensable: not-stated
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Open to rising 7th and 8th grade students. Session dates have no year on the page; the page heading says 2027 SUMMER HUB, and those dates are outside the events window.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed. No additional published cancellation steps confirmed on the pages opened.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Carolina Women in Business (UNC Kenan-Flagler)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Status:** Skipped (robots.txt disallows all paths: Disallow: /). Not opened.
- **Event backfill (2026-12-27):** terms-skip (robots.txt disallows all paths: Disallow: /). Site not opened; only facts already in the registry were used.
- **Socials backfill (2026-12-27):** Skipped because robots.txt disallows automated access. No socials added.

### MIT Women's Technology Program (WTP)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://wtp.mit.edu/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
offer_schedules:
  - offer: "Women's Technology Program summer program"
    schedule: {frequency: cohort-based}
    program_structure:
      duration: "four-week summer academic experience"
access:
  join_route: application
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.instagram.com/mitwtp
```
- **Note:** For high-school rising seniors. WTP-ME Summer 2027 is June 26 - July 24, 2027, outside the events window. Applications for Summer 2027 are closed. No price shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account.
- **Source:** https://wtp.mit.edu/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### XR Women student chapter, Ringling College
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-25
- **Source:** https://www.xrwomen.com/ (official-site, verified_by: assistant)
```yaml
top_career_stage: student
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** The listed URL is the XR Women homepage, which announces the first student chapter at Ringling College. The same page was used for the United States row XR Women. A minimum $50 supporter donation is not a price. No dated chapter events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### NJIT GirlHacks (Women in Computing Society at NJIT)
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-27
- **Source:** https://www.njitgirlhacks.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "GirlHacks hackathon"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-10-03
      title: "GirlHacks 2026 (October 3–4, 2026)"
      url: https://www.njitgirlhacks.com/
```
- **Note:** Student-run hackathon hosted by NJIT WiCS.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### Hudson County Community College — Girls in Technology Symposium
- **Section:** Campus (tertiary)
- **Checked:** 2026-12-27
- **Source:** https://www.hccc.edu/programs-courses/continuing-education/programs/events/girls-intechnology.html (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Symposium attendance for schools"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "'High Schools and Middle Schools are invited to attend at NO COST.'"
    basis: claimed
top_career_stage: student
offer_schedules:
  - offer: "Girls in Technology Symposium"
    schedule: {frequency: annual}
events_12m:
  count: 1
  as_of: 2026-12-27
  coverage: partial
  events:
    - date: 2026-03-26
      title: "13th Annual Girls in Technology Symposium 2026"
      url: https://www.hccc.edu/programs-courses/continuing-education/programs/events/girls-intechnology.html
      city: "Jersey City"
event_platforms:
  - platform: own-site
    url: https://www.hccc.edu/calendar
```
- **Note:** College program for middle and high school girls.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms, event city.
- **Source:** https://www.hccc.edu/programs-courses/continuing-education/programs/events/girls-intechnology.html (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms, events_12m)
- **Socials backfill (2026-12-27):** Checked official public pages; no social account clearly belonging to this community was confirmed. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.

### Canada Learning Code — regional chapters in Alberta, Ontario and BC
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (unreachable: SSLError) on https://www.canadalearningcode.ca/end-chapter-new-chapter/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (unreachable: SSLError). Other attempts: https://canadalearningcode.ca/end-chapter-new-chapter/ (unreachable: SSLError); http://www.canadalearningcode.ca/end-chapter-new-chapter/ (unreachable: ConnectionError); http://canadalearningcode.ca/end-chapter-new-chapter/ (unreachable: ConnectionError). No socials added.

### Dames Making Games (DMG), Toronto
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Source:** https://dmg.to/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page is headed 'Dames Making Games Toronto 2012-2024' and describes an archive. No closure statement beyond that heading. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; no social account links found.

### #movethedial, Toronto
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader received HTTP 403). No fields filled.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://movethedial.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Women Powering Technology (Ottawa, Waterloo)
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Status:** Failed to load (the domain now serves unrelated content, not the community). No fields filled.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Official site could not be used (the recorded address now shows a parked, default or unrelated site). Other attempts: https://womenpoweringtechnology.org/about (HTTP 404). No socials added.

### Technolgap, Ottawa
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Source:** https://technolgap.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
event_platforms:
  - platform: own-site
    url: https://technolgap.org/events
socials:
  - https://www.instagram.com/technolgap
  - https://www.linkedin.com/company/technolgap/
```
- **Note:** 'Organizational Update: Technolgap is currently inactive and is in the process of formally concluding its operations.' The page also says the community went dormant in 2022 and was later revived. No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; added event_platforms.
- **Source:** https://technolgap.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: event_platforms)
- **Socials backfill (2026-12-27):** Checked official public pages; added 2 social accounts.
- **Source:** https://technolgap.org/contact (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### ChickTech
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Source:** https://www.chicktech.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.facebook.com/ChickTech
  - https://www.instagram.com/chicktechorg
  - https://www.linkedin.com/company/chicktech/
  - https://www.youtube.com/@chicktech
```
- **Note:** Page titled 'CLOSURE NOTICE': 'after 12 incredible years, ChickTech has closed its doors.' No prices or dated events shown.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 4 social accounts.
- **Source:** https://www.chicktech.org/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Hear Me Code (Washington, DC)
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Source:** https://hearmecode.com/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Hear Me Code classes"
    kind: program-fee
    amount: 0
    includes: "'Hear Me Code is free and always will be'"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
socials:
  - https://www.twitter.com/hearmecode
```
- **Note:** 'Classes are no longer held in person, but the curriculum and materials are freely available'. Page says classes were offered from 2013-2019.
- **Event backfill (2026-12-27):** Checked official public pages; no new event platform, upcoming dated event, event city or cancellation details confirmed.
- **Socials backfill (2026-12-27):** Checked official public pages; added 1 social account. Other published links were left out because they belong to a parent, host or other account, or ownership was unclear.
- **Source:** https://hearmecode.com/ (official-site, verified_by: assistant; checked 2026-12-27; supports: socials)

### Moxxie Network (Long Island)
- **Section:** Closed or dormant, noted but not filed as records
- **Checked:** 2026-12-25
- **Source:** https://www.moxxienetwork.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** 'Earlier this year, Moxxie Network ... concluded its operations.' Moxxie Mentoring Foundation is described as carrying the brand forward. No prices or dated events shown.
- **Event backfill (2026-12-27):** Failed to load (robots-blocked: HTTP 403) on https://www.moxxienetwork.com/; no new fields filled.
- **Socials backfill (2026-12-27):** Official site could not be used (robots-blocked: HTTP 403). No socials added.

### Philly Tech Sistas
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.phillytechsistas.org/ and https://www.phillytechsistas.org/events (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Mentoring Circles"
    schedule: {frequency: not-stated}
  - offer: "Women in Tech Brunch"
    schedule: {frequency: annual}
events_12m:
  count: 0
  as_of: 2026-12-28
  coverage: partial
event_platforms:
  - platform: own-site
    url: https://www.phillytechsistas.org/events
socials:
  - https://www.facebook.com/phillytechsista/
  - https://www.instagram.com/phillytechsista/
  - https://www.linkedin.com/company/philly-tech-sistas
```
- **Note:** Latest dated event on the events page is Coffee & Connect, April 26, 2025, outside the last 12 months. No prices shown.

### AWIS-PHL (Association for Women in Science, Philadelphia chapter)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://awisphl.org/what-we-do/2026-2027-events/ and https://awisphl.org/about-us/join/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 4
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-09-22
      title: "Converge, Connect and Create a Career"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-10-12
      title: "Hispanic Heritage Month"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-11-15
      title: "Walk and Talk"
      url: https://awisphl.org/what-we-do/2026-2027-events/
    - date: 2026-12-01
      title: "AWIS-PHL STEM Connections – Networking with Merck"
      url: https://awisphl.org/what-we-do/2026-2027-events/
event_platforms:
  - platform: own-site
    url: https://awisphl.org/what-we-do/2026-2027-events/
next_event:
  date: 2027-01-13
  url: https://awisphl.org/what-we-do/2026-2027-events/
  title: "Career Growth in a Tough Market – Beyond the Resume: Building Your Network, Brand, and Career Opportunities"
socials:
  - https://www.linkedin.com/company/awis-phl/
  - https://www.facebook.com/AWISPHL/
  - https://www.instagram.com/awisphl/
```
- **Note:** Likely chapter of AWIS. Oct 12 event is at KRB Auditorium, University of PA. Jan 13, 2027 event is via Zoom, so no city. Join page repeats national dues as of June 30, 2021: Full Membership $149, early career $59, students $35. Currency and billing period are not stated, so price_tiers are omitted.
- **Source:** https://awisphl.org/ (official-site, verified_by: assistant; checked 2026-12-28; supports: socials)

### Latinas in Tech — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://latinasintech.org/chapter/philadelphia (official-site, verified_by: assistant)
```yaml
socials:
  - https://www.instagram.com/latinasintechphilly/
  - https://www.linkedin.com/company/latinas-in-tech-philadelphia/
```
- **Note:** Likely chapter of Latinas in Tech. No dated events or prices on the chapter page. Social links are in the chapter page data.

### AI-Powered Women — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://luma.com/sypsgpgs (event-listing, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-12-01
      title: "AI-Powered Women Philadelphia: LAUNCH NIGHT!"
      url: https://luma.com/sypsgpgs
      city: "Philadelphia"
event_platforms:
  - platform: Luma
    url: https://luma.com/ai-powered-women-philadelphia
```
- **Note:** Likely chapter of AI-Powered Women. Launch night Tuesday, December 1, 2026, Industrious, 901 Market St. The chapter calendar showed no upcoming events. No chapter dues shown.

### Life Science Women's Network — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://luma.com/huy2iha4 and https://lifesciwomen.org/ (event-listing and official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-10-20
      title: "Life Science Women's Network - Philadelphia Chapter Inaugural Event"
      url: https://luma.com/huy2iha4
      city: "Philadelphia"
event_platforms:
  - platform: Luma
    url: https://luma.com/huy2iha4
  - platform: own-site
    url: https://lifesciwomen.org/events/
```
- **Note:** Likely chapter of LSWN. The Luma page shows Tuesday, October 20 and says the event ended 69 days before this check, so 2026. LSWN events page listed no upcoming events and no Philadelphia event among the latest past events shown.

### Philadelphia Women's Network Connection (PWNC)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://phillywnc.org/membership/ (official-site, verified_by: assistant; plain fetch 202, read in the browser)
```yaml
price_tiers:
  - name: "Small Business Membership"
    kind: dues-tier
    amount: 350
    period: year
    includes: "$350/yearly, up to 20 members; currency not stated"
    basis: claimed
  - name: "Corporate Membership"
    kind: dues-tier
    amount: 1050
    period: year
    includes: "$1,050/yearly, up to 50 members; currency not stated"
    basis: claimed
  - name: "Business Community Impact Membership"
    kind: dues-tier
    amount: 1550
    period: year
    includes: "$1,550/yearly, up to 100 members; currency not stated"
    basis: claimed
  - name: "Young Professional Membership"
    kind: dues-tier
    amount: 200
    period: year
    includes: "$200/yearly; currency not stated; under the age of 35"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: application
  asks_for: "Young Professional membership asks for a resume"
career_stages:
  - early-career
top_career_stage: early-career
socials:
  - https://www.facebook.com/groups/PhillyWNC/
  - https://www.instagram.com/phillywnc/
  - https://www.youtube.com/channel/UCFYhUdpogbPOANykxUx81CA
```
- **Note:** Early-career is recorded only for the Young Professional tier, which says "under the age of 35 and in the beginning phases of your business or career". The membership page also mentions "one-year of complimentary membership", which conflicts with the $200 price. No dated events: "No event found!" LinkedIn link on the page is a /in/ profile and was left out. Cancellation steps not published.

### NAWBO Philadelphia
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://nawbo.org/events/category/chapter/philadelphia (official-site, verified_by: assistant; plain fetch 403, read in the browser)
```yaml
event_platforms:
  - platform: own-site
    url: https://nawbo.org/events/category/chapter/philadelphia
next_event:
  date: 2027-01-05
  city: "Jenkintown"
  url: https://nawbo.org/events/category/chapter/philadelphia
  title: "Dry January networking"
socials:
  - https://www.facebook.com/NAWBO
  - https://www.instagram.com/nawbo_national/
  - https://www.youtube.com/user/nawbonat
  - https://x.com/NAWBONational
  - https://www.linkedin.com/company/nawbo
```
- **Note:** Likely chapter of NAWBO. Social links on the chapter events page are NAWBO national accounts. Upcoming January and February 2027 events are listed on the candidate row. No dues shown. Next event city Jenkintown is the place named for the Jan 5 event.

### The Forum of Executive Women
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.foew.com/membership (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Full Membership"
    kind: dues-tier
    amount: 575
    period: year
    includes: "Annual; term July 1, 2026-June 30, 2027; currency not stated"
    basis: claimed
  - name: "Sustaining Membership"
    kind: dues-tier
    amount: 375
    period: year
    includes: "Reduced rate for a Full Member who is largely retired; currency not stated"
    basis: claimed
  - name: "Geographically Remote Membership"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Full Membership criteria, lives and works outside Greater Philadelphia; currency not stated"
    basis: claimed
  - name: "Spark Membership"
    kind: dues-tier
    amount: 300
    period: year
    includes: "Members pursuing leadership roles; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: application
  selective: selective
  asks_for: "Resume, community engagement over the past five years, and two full members as sponsors"
career_stages:
  - executive
top_career_stage: executive
socials:
  - https://linkedin.com/company/the-forum-of-executive-women
```
- **Note:** Career stage stated: "senior-most positions" and "executive or c-suite leaders". Claims over 600 women and "100+ events". 50th Anniversary Celebration on March 18 at the Barnes; year not shown, so not recorded as next_event. Instagram link on the page is incomplete (http://instagram.com/) and was left out. No cancellation steps published. Automatic renewal discount $25.

### She Wins — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://shewinswomensnetwork.com/find-a-chapter/united-states/pennsylvania/philadelphia-chapter/ (official-site, verified_by: assistant; plain fetch 202, read in the browser)
```yaml
price_tiers:
  - name: "She Wins membership"
    kind: dues-tier
    amount: 87
    period: month
    includes: "'Join Now for $87/Month'; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-28
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/shewinsphiladelphia
```
- **Note:** Likely chapter of She Wins Women's Network. Instagram link on the page is sherisesstudios_llc and was left out because it is not clearly the chapter's account. No dated events shown.

### FemCity — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://femcity.com/philadelphia (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Local Membership"
    kind: dues-tier
    amount: 15.99
    currency: USD
    period: month
    includes: "Free 30-day trial, then $15.99/month USD; events included"
    basis: claimed
cost_terms:
  refund: not-stated
  free_trial: yes
  expensable: not-stated
  refund_note: "Cancel from the dashboard at least 72 hours before the trial ends."
offer_schedules:
  - offer: "Monthly chapter events"
    schedule: {frequency: monthly}
  - offer: "Mondays Online"
    schedule: {frequency: weekly}
event_platforms:
  - platform: own-site
    url: https://femcity.com/philadelphia
socials:
  - https://www.facebook.com/groups/femcityphiladelphia/
```
- **Note:** Likely chapter of FemCity. Upcoming events widget said "Loading upcoming events", so no dated events recorded. Parent FemCity social accounts were left out.

### Society of Professional Women (SPW)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://spwmainline.com/events and https://spwmainline.com/about (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 2
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-11-18
      title: "SPW Trademark: Leading with Impact: A Fireside Chat"
      url: https://spwmainline.com/events
      city: "Malvern"
    - date: 2026-12-04
      title: "Gold Leaf Celebration"
      url: https://spwmainline.com/events
      city: "Philadelphia"
event_platforms:
  - platform: own-site
    url: https://spwmainline.com/events
next_event:
  date: 2027-02-11
  city: "Malvern"
  url: https://spwmainline.com/events
  title: "Trademark: The New I in AI: Build Creativity's Business ROI in The Imagination Era"
socials:
  - https://www.instagram.com/spwmainline
  - https://www.facebook.com/SPWmainline/
  - https://www.linkedin.com/company/spwmainline/
```
- **Note:** Says it is for "professional women at every stage", so no single career stage. Claims a community of more than 4,000. No dues found. Gold Leaf Celebration is at Philadelphia Country Club.

### Bucks County Business Women's Alliance (BCBWA)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.buckscountybwa.com/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly lunch meeting"
    schedule: {frequency: monthly}
socials:
  - https://www.instagram.com/buckscountybwa/
  - https://www.facebook.com/profile.php?id=61552920915488
  - https://www.linkedin.com/company/bucks-county-chapter-american-business-women-s-association/
```
- **Note:** Meets on the 3rd Friday of the month in Richboro. No dated events or dues shown. LinkedIn URL names an American Business Women's Association chapter; recorded because it is linked from the homepage, ownership not otherwise checked.

### Montgomery County Chamber of Commerce — Women's Resource Council
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.montcochamberpa.org/councils-committees/ (official-site, verified_by: assistant; plain fetch 202, read in the browser)
- **Note:** No cost, dated events or council-specific social accounts. Social links on the page are the chamber's.

### Delaware County Chamber of Commerce — Women's Connections
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** http://www.delcochamber.org/delcoyps-372314.html (official-site, verified_by: assistant)
- **Note:** Upcoming events section empty. No cost shown.

### Business and Professional Women of Pennsylvania (BPW/PA)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://bpwpa.wildapricot.org/ (official-site, verified_by: assistant)
```yaml
socials:
  - https://www.facebook.com/BPWPA/
```
- **Note:** Claims more than 1,100 members, 42 Local Organizations and 10 Districts. No dues shown on the homepage.

### Women's Business Enterprise Center East (WBEC-East)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://wbeceast.com/ and https://wbeceast.com/about/ (official-site, verified_by: assistant)
```yaml
event_platforms:
  - platform: own-site
    url: https://wbeceast.com/
socials:
  - https://www.linkedin.com/company/5012846
  - https://www.facebook.com/WBECEast
  - https://www.youtube.com/@wbec-east6378
```
- **Note:** Homepage lists "Doing Business with Commonwealth of PA Start-Up Stage January 26, 2:00 - 3:00 PM Online Webinar"; year not shown, so not recorded as next_event. SBA partnership stated for many Start-Up programs.

### Thrive Philly
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://thrivephilly.org/ (official-site, verified_by: assistant)
```yaml
outcomes_claimed:
  - claim: "250+ girls in programs; 100% of rising seniors bound for four-year colleges; 90% completed the full program; 80% reported improved well-being; 4,700 women and girls reached through community events"
    kind: other
    as_of: 2026-12-28
    claimed_at: https://thrivephilly.org/
```
- **Note:** Outcome figures are the community's own claim, "Based on 284 program participants, 2020–2026." Programs are free for the girls and families. No social account links found on the homepage.

### PAGES (Philadelphia Area Girls Exploring Science)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.pagesprogram.org/fall2026 (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 1
  as_of: 2026-12-28
  coverage: partial
  events:
    - date: 2026-11-07
      title: "Fall 2026 Mini-Conference"
      url: https://www.pagesprogram.org/fall2026
      city: "Villanova"
offer_schedules:
  - offer: "Mini-conferences"
    schedule: {frequency: irregular}
socials:
  - https://www.instagram.com/phillypages
  - https://www.facebook.com/p/Philadelphia-Area-Girls-Enjoying-Science-PAGES-100067492790571/
```
- **Note:** Says mini-conferences twice a year. No vocabulary value means twice a year, so frequency is irregular. Volunteer-based organization.

### Women of the Dream
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://womenofthedream.org/stem-conference/ (official-site, verified_by: assistant; plain fetch 202, read in the browser)
```yaml
offer_schedules:
  - offer: "Annual STEM conference"
    schedule: {frequency: annual}
socials:
  - https://www.facebook.com/womenofthedream
  - https://twitter.com/womenofthedream
  - https://www.instagram.com/womenofthedream/
  - https://www.linkedin.com/company/women-of-the-dream/
  - https://www.youtube.com/channel/UC97t-qsPD3JSjFCp5qAW_LA
```
- **Note:** No conference date shown. Claims about 150 girls attend each year. A second Instagram link, womenofthedream2014, was left out as possibly older.

### Women in Tech SEO (WTS)
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Source:** https://www.womenintechseo.com/about and https://www.womenintechseo.com/conference/philadelphia (official-site, verified_by: assistant)
```yaml
event_platforms:
  - platform: own-site
    url: https://www.womenintechseo.com/conference/philadelphia
next_event:
  date: 2027-09-28
  city: "Philadelphia"
  url: https://www.womenintechseo.com/conference/philadelphia
  title: "WTSFest Philadelphia 2027"
socials:
  - https://www.facebook.com/groups/techseowomen/
  - https://www.linkedin.com/company/techseowomen/
  - https://www.instagram.com/womenintechseo/
  - https://www.tiktok.com/@techseowomen
```
- **Note:** The about page says it is a free global community. Conference ticket price was not captured.

### eWomenNetwork — Philadelphia chapter
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Status:** Lead only; chapter has no managing director.
- **Source:** https://www.ewomennetwork.com/chapters/philadelphia-753 (official-site, verified_by: assistant)

### R-Ladies Philly
- **Section:** United States (US)
- **Checked:** 2026-12-28
- **Status:** Lead only; possibly dormant; newest homepage posts are from 2023.
- **Source:** https://www.rladiesphilly.org/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Monthly meetups"
    schedule: {frequency: monthly}
  - offer: "Quarterly networking happy hour"
    schedule: {frequency: quarterly}
event_platforms:
  - platform: Meetup
    url: https://meetup.com/rladies-philly
socials:
  - https://twitter.com/RLadiesPhilly
  - https://www.youtube.com/channel/UCPque9BaFV9p0hcgImrYBzg
```
- **Note:** Meetup link recorded as an event platform published on the chapter site; Meetup itself was not opened. Claims over 2,000 members.

### Pittsburgh Professional Women (PPW)
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://www.pittsburghprofessionalwomen.com/ and https://www.pittsburghprofessionalwomen.com/about and https://www.pittsburghprofessionalwomen.com/pricing-plans/list and https://www.pittsburghprofessionalwomen.com/terms and https://www.pittsburghprofessionalwomen.com/event-details/the-year-end-audit-what-worked-what-didnt-whats-next and https://www.pittsburghprofessionalwomen.com/event-details/sparkle-style-networking (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Individual Membership"
    kind: dues-tier
    amount: 99
    period: year
    includes: "Individual professionals and business owners; currency not stated"
    basis: claimed
  - name: "Business Membership"
    kind: dues-tier
    amount: 350
    period: year
    includes: "Companies, nonprofits and government organizations; currency not stated"
    basis: claimed
  - name: "Young Professional"
    kind: dues-tier
    amount: 75
    period: year
    includes: "Young professional women, college through age 30; currency not stated"
    basis: claimed
  - name: "The Year-End Audit – PPW Members Price"
    kind: event-ticket
    amount: 35
    period: per-event
    includes: "Online event on 30 Dec 2026; currency not stated"
    basis: claimed
  - name: "The Year-End Audit – Non-Members Price"
    kind: event-ticket
    amount: 55
    period: per-event
    includes: "Online event on 30 Dec 2026; currency not stated"
    basis: claimed
cost_terms:
  refund: non-refundable
  refund_note: "Membership dues and event registrations are final once paid. An attendee may send a colleague; with more than 48 hours' notice, the attendee can contact PPW to gift the ticket to another woman. No separate cancellation steps found."
  free_trial: not-stated
  expensable: not-stated
career_stages:
  - student
  - early-career
  - founder
top_career_stage: early-career
events_12m:
  count: 1
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-04-17
      title: "Sparkle & Style Networking"
      url: https://www.pittsburghprofessionalwomen.com/event-details/sparkle-style-networking
      city: "Pittsburgh"
event_platforms:
  - platform: own-site
    url: https://www.pittsburghprofessionalwomen.com/upcomingevents
  - platform: "Eventbrite"
    url: https://www.eventbrite.com/e/now-what-a-half-day-winter-retreat-for-women-tickets-2005482983590
next_event:
  date: 2026-12-30
  url: https://www.pittsburghprofessionalwomen.com/event-details/the-year-end-audit-what-worked-what-didnt-whats-next
  title: "The Year-End Audit: What worked. What didn't. What's next."
socials:
  - https://www.linkedin.com/groups/1658277/
```
- **Note:** Career stages come from members it describes (college students and entrepreneurs) and the Young Professional tier; it also welcomes retirees and states no senior-specific stage. The January–March 2027 events on the about page show weekdays and dates without years; those weekdays match 2027.

### getWITit — Pittsburgh chapter
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://getwitit.org/chapters/pittsburgh and https://getwitit.org/events (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 3
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-09-24
      title: "Building the Future with CMUiii: Women's Pathways to Innovation"
      url: https://getwitit.org/events
      city: "Pittsburgh"
    - date: 2026-11-05
      title: "Pittsburgh WITCON 2026: Ten Years of Unifying Tech"
      url: https://getwitit.org/events
      city: "Pittsburgh"
    - date: 2026-12-16
      title: "getWITit PGH: Merry Mentoring"
      url: https://getwitit.org/events
      city: "Pittsburgh"
event_platforms:
  - platform: own-site
    url: https://getwitit.org/events
socials:
  - https://www.instagram.com/getwititpittsburgh/
  - https://www.facebook.com/getwititpittsburgh
```
- **Note:** Likely chapter of getWITit. Only events labelled Pittsburgh on the national events page are recorded. The Catalyst Leadership Development Program is named as an offer but its Pittsburgh schedule was not checked. A LinkedIn admin link and personal LinkedIn links were left out.

### Steel City UX Ladies
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://steelcityuxladies.com/ and https://steelcityuxladies.com/about and https://steelcityuxladies.com/membership and https://steelcityuxladies.com/events (official-site, verified_by: assistant)
```yaml
access:
  join_route: open
events_12m:
  count: 5
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-02-18
      title: "I ❤️ UX Crafts & Networking"
      url: https://steelcityuxladies.com/events
    - date: 2026-07-08
      title: "What Working Dogs Teach Us About UX"
      url: https://steelcityuxladies.com/events
    - date: 2026-08-26
      title: "SCUXL UX Office Hours"
      url: https://steelcityuxladies.com/events
    - date: 2026-09-19
      title: "Figma Make Workshop - SCUXL x UXA"
      url: https://steelcityuxladies.com/events
      city: "Pittsburgh"
    - date: 2026-10-17
      title: "Annual Monster Pumpkins Meet Up"
      url: https://steelcityuxladies.com/events
      city: "Pittsburgh"
event_platforms:
  - platform: own-site
    url: https://steelcityuxladies.com/events
  - platform: "Luma"
    url: https://luma.com/1eb0llqm
```
- **Note:** Membership is free; the membership page links to a cancellation page. The community supports women at all career stages. Another listed event, on 5 May 2026, has a speaker's name in its title and is left out. A November 2026 UX Thanksgiving listing spans 1–30 Nov 2026 with details to come; it is left out because no single event day is stated. No upcoming dated event was visible. No social account links found on the pages read.

### Women's Business Network, Inc. (WBN)
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://wbninc.com/ and https://wbninc.com/join-now-intro/ and https://wbninc.com/wbn-membership-benefits/ and https://wbninc.com/chapters/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "WBN dues – yearly"
    kind: dues-tier
    amount: 225
    period: year
    includes: "Annual dues; currency not stated"
    basis: claimed
  - name: "WBN dues – monthly"
    kind: dues-tier
    amount: 24
    period: month
    includes: "Monthly payment option; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
access:
  join_route: application
  selective: selective
  asks_for: "Information about the applicant and their business; attend a chapter meeting and be voted in"
  time_to_first: "Up to three chapter meetings or events may be visited before choosing a chapter"
career_stages:
  - founder
offer_schedules:
  - offer: "Chapter meetings"
    schedule:
      frequency: biweekly
event_platforms:
  - platform: own-site
    url: https://wbninc.com/wbn-event-calendar/
next_event:
  date: 2027-01-11
  url: https://wbninc.com/
  title: "Lunch and Learn: Planning with Clarity and Purpose"
socials:
  - https://www.facebook.com/wbninc/
  - https://www.youtube.com/user/WBNInc
  - https://www.linkedin.com/company/womensbusinessnetworkinc/
  - https://www.instagram.com/wbn_inc
```
- **Note:** Also listed: Bunches in the Vine – All Chapter Showcase and Networking Night, 4 Feb 2027, Monte Cello's, Pittsburgh (RSVP deadline 31 Jan 2027); Lunch & Learn: Beyond the Blazer, Closet to Confidence, 3 Mar 2027. Leadership Training is held twice a year, in January and July. Visitors may attend up to three meetings before deciding; no price for visiting is stated.

### WEDO Pittsburgh (WEDO PGH)
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://wedopgh.com/ (official-site, verified_by: assistant)
- **Source:** https://luma.com/sy1jn8tf and https://luma.com/wedopgh (event-listing, verified_by: assistant)
```yaml
price_tiers:
  - name: "What do WEDO? – minimum ticket"
    kind: event-ticket
    amount: 5
    currency: "USD"
    period: per-event
    includes: "Pay what you can"
    basis: claimed
  - name: "What do WEDO? – maximum suggested ticket"
    kind: event-ticket
    amount: 25
    currency: "USD"
    period: per-event
    includes: "Pay what you can; breakfast, lunch and afternoon drinks and snacks included"
    basis: claimed
career_stages:
  - founder
events_12m:
  count: 1
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-11-19
      title: "What do WEDO?"
      url: https://luma.com/sy1jn8tf
      city: "Pittsburgh"
event_platforms:
  - platform: "Luma"
    url: https://luma.com/wedopgh
socials:
  - https://www.instagram.com/wedopgh
  - https://www.linkedin.com/company/wedopgh/
  - https://facebook.com/wedopgh
```
- **Note:** Likely chapter of the Women's Entrepreneurship Day Organization. The Luma calendar showed no upcoming events. The summit page has a Refund Policy label, but the policy text was not visible. The homepage links to the Facebook account over http; recorded with https.

### Pittsburgh Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://pittsburghwomenleaders.org/index.html and https://pittsburghwomenleaders.org/schedule.html and https://pittsburghwomenleaders.org/questions.html and https://pittsburghwomenleaders.org/social/refund.html (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "Professional Membership"
    kind: dues-tier
    amount: 199
    period: year
    includes: "Sale price; page says price returns to $399/year; currency not stated"
    basis: claimed
  - name: "Featured Membership"
    kind: dues-tier
    amount: 495
    period: year
    includes: "All Professional benefits plus added visibility; currency not stated"
    basis: claimed
  - name: "Events-Only & Supporters"
    kind: dues-tier
    amount: 199
    period: year
    includes: "12 monthly sessions; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "The official Cancel or Refund link leads to an auto-renew cancellation page on secure-summit.com; no notice window was found"
  free_trial: yes
  expensable: not-stated
offer_schedules:
  - offer: "Women Rising sessions"
    schedule:
      frequency: monthly
  - offer: "HerWealth sessions"
    schedule:
      frequency: monthly
      session_length: "1 hour"
event_platforms:
  - platform: own-site
    url: https://pittsburghwomenleaders.org/schedule.html
next_event:
  date: 2027-01-20
  url: https://pittsburghwomenleaders.org/index.html
  title: "Pittsburgh Women Rising Winter 2027"
```
- **Note:** The schedule page advertises a free 14-day trial. The January 2027 conference is listed as Pittsburgh Women Rising Winter 2027, while the homepage text also calls the gathering WomenRising 2026. Speakers are described as senior women executives; the pages do not limit membership to executives. No social account links found on the schedule page.

### Girls Inc. of Greater Pittsburgh
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://girlsincpgh.org/ and https://girlsincpgh.org/programs/ and https://girlsincpgh.org/get-involved/strong-elementary-girls-program/ and https://girlsincpgh.org/events/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Strong for elementary girls"
    schedule:
      frequency: weekly
      session_length: "90 minutes"
    program_structure:
      pairing: group
      meeting_frequency: weekly
event_platforms:
  - platform: own-site
    url: https://girlsincpgh.org/events/
socials:
  - https://www.facebook.com/SWSGPgh/
  - https://twitter.com/GirlsIncPGH
  - https://www.instagram.com/girlsincpgh/
  - https://www.linkedin.com/company/girls-inc-pittsburgh
```
- **Note:** Strong is free for girls. The events page showed no dated events; the homepage links to tickets for the 2026 Strong Awards on Greenvelope. A YouTube link points only to youtube.com and was left out.

### Junior Achievement of Western PA — Empower Her Summit
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://www.jawesternpa.org/events/jas-empower-her-summit/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Empower Her Summit"
    schedule:
      frequency: annual
    program_structure:
      intake: "Annual summit; next on 2027-03-05"
next_event:
  date: 2027-03-05
  city: "Pittsburgh"
  url: https://www.jawesternpa.org/events/jas-empower-her-summit/
  title: "JA Empower Her Summit presented by PPG"
event_platforms:
  - platform: own-site
    url: https://www.jawesternpa.org/events/jas-empower-her-summit/
```
- **Note:** The social accounts on the page belong to Junior Achievement of Western PA as a whole and were not recorded as accounts of this program.

### Pittsburgh North Regional Chamber — Women's Leadership Programs
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://pghnorthchamber.com/womens-leadership/ (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Women's Leadership Brunch"
    schedule:
      frequency: annual
  - offer: "Women's Leadership After Hours mixers"
    schedule:
      frequency: irregular
  - offer: "Women's Leadership Roundtable webinars"
    schedule:
      frequency: monthly
      session_length: "90 minutes"
events_12m:
  count: 3
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-03-20
      title: "Women's Leadership Brunch"
      url: https://pghnorthchamber.com/womens-leadership/
    - date: 2026-06-23
      title: "Women's Leadership After Hours"
      url: https://pghnorthchamber.com/womens-leadership/
    - date: 2026-06-25
      title: "Women's Leadership Roundtable"
      url: https://pghnorthchamber.com/womens-leadership/
event_platforms:
  - platform: own-site
    url: https://pghnorthchamber.com/womens-leadership/
  - platform: own-site
    url: https://members.pghnorthchamber.com/events
outcomes_claimed:
  - claim: "The annual Women's Leadership Brunch brings together more than 150 women business leaders; the 2026 brunch sold out"
    kind: other
    as_of: 2026-12-29
    claimed_at: https://pghnorthchamber.com/womens-leadership/
```
- **Note:** Run by Pittsburgh North Regional Chamber. The brunch is at Pittsburgh Marriott North; the page does not state the city of the venue. Roundtable is online via Zoom. Social accounts on the page are the chamber's own and were not recorded for this program.

### Center for Women's Entrepreneurship at Chatham University (CWE)
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://www.cwe.chatham.edu/ and https://www.cwe.chatham.edu/about-us and https://www.cwe.chatham.edu/membership and https://www.cwe.chatham.edu/events (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "CWE Annual Membership"
    kind: dues-tier
    amount: 185
    period: year
    includes: "Member networking and education events; currency not stated"
    basis: claimed
  - name: "CWE gift membership discount"
    kind: dues-tier
    amount: 138.75
    period: year
    includes: "25% off the regular $185 membership; offer valid until 15 Jan 2027; currency not stated"
    basis: claimed
cost_terms:
  refund: not-stated
  refund_note: "No cancellation steps, notice window or refund terms found on the public pages read."
  free_trial: not-stated
  expensable: not-stated
career_stages:
  - founder
offer_schedules:
  - offer: "Member coffee hours"
    schedule:
      frequency: monthly
  - offer: "Business of Child Care Start-Up"
    schedule:
      frequency: cohort-based
    program_structure:
      intake: "Applications 2027-01-04 to 2027-02-01; Tuesday evenings 2027-02-23 to 2027-04-20"
      meeting_frequency: weekly
outcomes_claimed:
  - claim: "From October 2025 to September 2026: $2.7M in SBA loans and $3.3M total loans"
    kind: funding
    as_of: 2026-12-29
    claimed_at: https://www.cwe.chatham.edu/
  - claim: "From October 2025 to September 2026: 1,656 small business owners trained and 132 total training hours"
    kind: skills-confidence
    as_of: 2026-12-29
    claimed_at: https://www.cwe.chatham.edu/
event_platforms:
  - platform: own-site
    url: https://www.cwe.chatham.edu/events
next_event:
  date: 2027-01-12
  url: https://www.cwe.chatham.edu/events
  title: "CWE Open House - In-Person - Tuesday, January 12, 2027"
socials:
  - https://www.linkedin.com/company/center-for-women-s-entrepreneurship-at-chatham-university/
  - https://www.instagram.com/cwechatham/
  - https://www.facebook.com/CWEChatham/
```
- **Note:** Hosted by Chatham University but serves entrepreneurs across 11 Western Pennsylvania counties. Business counseling is free. The January 2027 calendar also lists an application window for the CWE Small Business Pitch Competition (4–29 Jan 2027) and an online Business of Child Care information session on 14 Jan 2027. The homepage publishes its Instagram and Facebook accounts as http links; recorded with https.

### Pennsylvania Women Work
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://www.pawomenwork.org/ and https://www.pawomenwork.org/job-search-assistance/ and https://www.pawomenwork.org/participant-services/ and https://www.pawomenwork.org/event/new-choices-44/ (official-site, verified_by: assistant)
```yaml
career_stages:
  - early-career
  - career-changer
  - returner
offer_schedules:
  - offer: "New Choices"
    schedule:
      frequency: cohort-based
      session_length: "Five-day virtual workshop"
    program_structure:
      intake: "Twice monthly throughout the year"
      meeting_frequency: not-stated
  - offer: "3 Cups of Coffee"
    schedule:
      frequency: not-stated
outcomes_claimed:
  - claim: "Graduates have an average 80% placement rate into new or better employment, paid training, or educational programs"
    kind: placements
    as_of: 2026-12-29
    claimed_at: https://www.pawomenwork.org/
  - claim: "More than 225 professional mentoring relationships are created each year through the 3 Cups of Coffee program"
    kind: other
    as_of: 2026-12-29
    claimed_at: https://www.pawomenwork.org/
event_platforms:
  - platform: own-site
    url: https://www.pawomenwork.org/events/
next_event:
  date: 2027-01-11
  url: https://www.pawomenwork.org/event/new-choices-44/
  title: "New Choices"
socials:
  - https://www.facebook.com/PAWomenWork/
  - https://www.linkedin.com/company/pennsylvania-women-work/
  - https://instagram.com/pa_womenwork
  - https://www.youtube.com/channel/UCRO9vqLioPRyiWkAQRw5AAA
```
- **Note:** Career stages come from the New Choices description: people beginning their career, re-entering after a break, moving up, or changing careers. The homepage invites established professionals to lend their skills but does not name a senior audience for its programs. Also lists A Closer Look: New Year Goal Setting on 19 Jan 2027 and Financial Wellness Series – Making Budgets Work on 22 Jan 2027.

### She Wins — Pittsburgh chapter
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://shewinswomensnetwork.com/find-a-chapter/united-states/pennsylvania/pittsburgh-chapter/ (official-site, verified_by: assistant)
```yaml
price_tiers:
  - name: "She Wins membership"
    kind: dues-tier
    amount: 87
    period: month
    includes: "As shown on the Pittsburgh chapter page; currency not stated"
    basis: claimed
events_12m:
  count: 0
  as_of: 2026-12-29
  coverage: not-visible
socials:
  - https://www.facebook.com/groups/shewinspittsburgh
```
- **Note:** Likely chapter of She Wins Women's Network. Instagram link on the page is sherisesstudios_llc and was left out because it is not clearly the chapter's account. The national join page shows benefits for the network; no cancellation terms were found there. The guessed terms page returned HTTP 202 to plain fetch and no terms text to the page reader.

### Delta Sigma Theta — Pittsburgh Alumnae Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Source:** https://dstpghalumnae.org/ (official-site, verified_by: assistant)
- **Source:** https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607 (event-listing, verified_by: assistant)
```yaml
price_tiers:
  - name: "Entrepreneurship Mindset Series 2026-2027"
    kind: event-ticket
    amount: 0
    period: per-event
    includes: "Free and open to the public; registration required"
    basis: claimed
career_stages:
  - founder
offer_schedules:
  - offer: "Entrepreneurship Mindset Series 2026-2027"
    schedule:
      frequency: cohort-based
      session_length: "90 minutes"
    program_structure:
      intake: "Workshops on 2026-10-29, 2026-11-30 and 2027-01-28; pitch competition on 2027-05-15"
events_12m:
  count: 2
  as_of: 2026-12-29
  coverage: partial
  events:
    - date: 2026-10-29
      title: "Entrepreneurship Mindset Series – Business Planning and Legal Foundations"
      url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
    - date: 2026-11-30
      title: "Entrepreneurship Mindset Series – Branding and Marketing Strategy"
      url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
event_platforms:
  - platform: "Eventbrite"
    url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
next_event:
  date: 2027-01-28
  url: https://www.eventbrite.com/e/entrepreneurship-mindset-series-2026-2027-tickets-2003247636607
  title: "Entrepreneurship Mindset Series – Funding Strategy and Financial Projections"
socials:
  - https://www.facebook.com/DSTPghAlumnae
  - https://www.instagram.com/dstpghalumnae
```
- **Note:** Likely chapter of Delta Sigma Theta Sorority, Inc. All listed series events are online. The homepage publishes its Facebook and Instagram accounts as http links; recorded with https.

### The Women's Collective Pittsburgh
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Status:** Lead only; directory page describes committee roles, and its current offer is unclear.
- **Source:** https://pghbusinesscollective.com/twc-committees (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "Committee meetings"
    schedule:
      frequency: not-stated
```
- **Note:** Committees meet virtually 10 times a year. The Instagram account published on the page is pittsburgh.business.collective and was not recorded as the Women's Collective's account.

### eWomenNetwork — Pittsburgh chapter
- **Section:** United States (US)
- **Checked:** 2026-12-29
- **Status:** Lead only; chapter page shows only national events.
- **Source:** https://www.ewomennetwork.com/chapters/pittsburgh-626 (official-site, verified_by: assistant)

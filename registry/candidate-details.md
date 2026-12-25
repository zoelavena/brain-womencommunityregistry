---
type: doc
---

# Candidate details (one-time backfill)

Companion to [[candidates]]. Holds the newly approved schema fields (`price_tiers`, `cost_terms`, `top_career_stage`, `access`, `events_12m`, `outcomes_claimed`, offer `schedule`, offer `program_structure`) for candidate rows, without changing the table columns in `registry/candidates.md`.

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
offer_schedules:
  - offer: "WinSTEM Week"
    schedule: {frequency: annual}
```

### IEEE Southern Alberta Section — Women in Engineering
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 403 on https://southern-alberta.ieeecanada.org/about/affinity-groups/; no fields filled.

### YYC Women Techmakers
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://www.womentechmakerscalgary.com/; no fields filled.

### YEGWIT
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://yegwit.com/; no fields filled.

### SWE Calgary Affiliate Chapter
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on calgary.swe.org).

### Women in Tech World (WiTWorld)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Fetch returned HTTP 500 on https://womenintechworld.com/; no fields filled.

### PayTech Women — Calgary, AB, Canada Chapter
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare 403 on paytechwomen.org).

### WCE Calgary (Women in Consulting Engineering)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://wcecanada.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage gives only mission statement and core values; no pricing, access terms, or dated events shown on the homepage.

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
```
- **Note:** Cohort size stated as 10–14 participants (upper bound 14 recorded); designed for "women tech founders and senior leaders" (`top_career_stage: senior`; founder is not on the ladder).

### Lean In Calgary (Lean In Canada city network)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag: Lean In / leanincanada.com bans automated access / bot challenge).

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
```
- **Note:** Page states "All are welcome. ISACA members earn 1 FREE CPE." Lists on-demand webinars available into 2027, no dated Calgary chapter events on the global page.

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

### HER Tech Connect (Calgary)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Data Calgary (a YYC Data Society stream)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.yycdata.ca/services-and-programs/yyc-data-meetup (official-site, verified_by: assistant)
```yaml
offer_schedules:
  - offer: "YYC Data Meetup (Platform Calgary)"
    schedule: {frequency: irregular}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page states "Held bi-monthly at Platform Calgary" (every two months; closest vocabulary value is `irregular`). No pricing or dated events on this page.

### Edmonton Women in Machine Learning & Data Science
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Southern Alberta Women in Business (SAWIB)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.sawib.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage states "ALL women across southern Alberta, regardless of the stage of business or industry" and lists events and mentorship; no prices or dated events shown on the homepage.

### Alberta Women Entrepreneurs (AWE)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://www.awebusiness.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes 30 years of operation, coaching, mentorship, financing, podcast and blog for women entrepreneurs; no prices, refund terms or dated events on homepage.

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
```
- **Note:** Also references a March 20 event without year stated; November 20, 2026 (12–1 PM) is explicitly dated.

### YMM STEMWomen (Fort McMurray)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### aspiHer Women's Club (AspiHer)
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Source:** https://aspiher.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes networking, mentorship and workshops open to women and male allies; no pricing, access terms or dated events on homepage.

### Women in Agile and Tech Calgary
- **Section:** Alberta (CA-AB)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

---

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
```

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
```

### SWE Toronto Affiliate
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on toronto.swe.org).

### SWE Ottawa Affiliate
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare challenge and AI-crawler block on ottawa.swe.org).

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

### Women in Product — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/toronto/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page invites newsletter subscription for upcoming events; no pricing or dated events on page.

### WCT — Greater Toronto Area, National Capital Region, Waterloo Region and London chapters
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage mentions Early Career and leadership pipeline programs across three decades; no pricing or dated events on homepage.

### Tech2Step Ottawa
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```
- **Note:** Homepage states "From senior practitioners to leaders building AI teams" and lists pitch competitions, awards and networking events; no pricing or dated events on homepage.

### Women Who Network (WWN)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.womenwhonetwork.co/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage shows 2027 teaser only; no pricing, access terms or dated events.

### WoSEC Ottawa (Women of Security)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.womenofsecurity.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** No pricing, access terms or dated events shown on the homepage.

### Leading Cyber Ladies — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://leadingcyberladies.github.io/leadingcyebrladies/chapters.html (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapters page directs Toronto events to Meetup (skipped due to Meetup terms ban).

### Ladies that UX — Toronto chapter
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://ladiesthatux.com/toronto/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page notes Toronto chapter established July 2023 and invites UX mentors and hosts; no pricing or dated events on page.

### Tech x Women (Communitech)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.communitech.ca/programs/fierce-founders/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Fierce Founders / Tech x Women page describes Intensive Track for founders and builders toward $1M revenue; no pricing or dated events on page.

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
```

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
```
- **Note:** Hybrid STEM mentorship and hands-on workshops for girls; no pricing or dated events on page.

### The Galhood (Toronto)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```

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
```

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
```

### WISE Sudbury (Women in Science, Engineering, Trades and Technology)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://wisesudbury.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes social/outreach events and board/volunteer roles; no pricing or dated events on homepage.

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
```

### Future Black Female (FBF), St. Catharines
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.futureblackfemale.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage notes $500 scholarship for Black students going to Brock University; no membership fees or dated events on homepage.

### BVZ Women Who Build (Brampton Venture Zone by TMU)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Source:** https://www.torontomu.ca/zone-learning/venture-zone-brampton/programming/bvzwomenwhobuild/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Event series for women entrepreneurs, founders, innovators and leaders; no pricing or dated 2026 events on page.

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
```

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

### Niagara Women in STEM (St. Catharines)
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women Connect (Barrie), by Beyond Giving
- **Section:** Ontario (CA-ON)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

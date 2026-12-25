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

---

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
```
- **Note:** The events page said "There are no upcoming events" and "0 events found" under past events on 2026-12-25. The homepage says "STEM Expo 2027" and "Register for free!", with no date shown.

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
    - date: 2026-10-14
      title: "Future Innovators: Empowering Women in STEM"
      url: https://www.iwist.ca/events/futureinnovators2026
    - date: 2026-08-11
      title: "iWIST presents Geeky Girls Patio Party 2026!"
      url: https://www.iwist.ca/events/geekygirlparty2026
    - date: 2026-06-25
      title: "iWIST Members Only Solstice Celebration"
      url: https://www.iwist.ca/events/membersonlyeventjune2026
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
```
- **Note:** Ticket prices are from the AGM listing; currency not stated. The October 14 event says "Register for free!". Count covers dated events listed on the events page from 2025-12-25 to 2026-12-25. The May 29 event link was not matched to its own page, so the listing URL is used.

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
    - date: 2026-02-28
      title: "AI Agent Architecture & Hands-On Workshop"
      url: https://ziliudi.io/
    - date: 2026-01-24
      title: "System Design Mock Interview"
      url: https://ziliudi.io/
```
- **Note:** "ZILIUDI operates through intentionally small circles of approximately 50 members each." Individual event links were not shown, so the homepage is used.

### VanWIT (Vancouver Women in Technology)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.

### Women in Product — Vancouver chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/vancouver/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter for upcoming events; no prices, access terms or dated events shown.

### WCT — British Columbia chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://wct-fct.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** National WCT homepage only; no BC chapter prices, access terms or dated events shown.

### IEEE Thompson Okanagan Section — Women in Engineering
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** http://www.okanagan.ieee.ca/ (official-site, verified_by: assistant)
- **Status:** The section homepage lists section-wide events and symposia, none identified as Women in Engineering events. No fields filled.

### YYJ Tech Ladies
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`; Tech Ladies is on the terms-ban list).

### PayTech Women — Vancouver Chapter
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (terms/bot flag in `candidates.md`: Cloudflare 403 on paytechwomen.org). Not opened.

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
```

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
```
- **Note:** Monthly schedule comes from the candidate row's earlier reading of the about page ("meet roughly once per month"), not re-read today.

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

### IEEE Victoria Section — Women in Engineering
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://r7.ieee.org/victoria-wie/ (official-site, verified_by: assistant; direct request failed, read through the page reader)
- **Status:** The page returned only a footer line through the page reader. No fields filled.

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
```
- **Note:** "We host events about 6 times per year." Events are listed on Meetup, which was not opened (terms ban).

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
```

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
```
- **Note:** Paid membership with member-priced tickets; membership and ticket prices not shown. Upcoming: Marketing Lab (Jan 27, 2027) and IWD2027 (Mar 31, 2027), outside the 12-month window.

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
```
- **Note:** Homepage lists free programs and info sessions ("REGISTER FREE", "ENROLL FREE") and a January 27 session, "Building Business Value", without a year. No dated events in the window could be confirmed.

### Northern BC Women in Business Association
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://northernbcwib.ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Resilient Women in Business (Nanaimo)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://resilientwomeninbusiness.com/home (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes a membership and academy; prices not shown.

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
```
- **Note:** Kootenay Connections says "Happens Twice Every Month", filed as `biweekly`.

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
```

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
```
- **Note:** Listed events are upcoming in 2027 (Jan 10, Jan 29), outside the 12-month window.

### BC Women's Business Network (BCWBN)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Failed to load (listed page returned 404; homepage returned 403). No fields filled.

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
```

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
- **Note:** `invite-only` reflects the earlier candidate note that the event "is exclusive to Langley Chamber members and invited guests"; not re-seen today.

### Chilliwack Chamber Women's Leadership Collective
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Source:** https://www.chilliwackchamber.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** The homepage lists the Collective and shows a Women in Touch recap without a date. Other dated events on the page are chamber events, not attributed to the Collective.

### Vernon Women in Business (VWIB)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Stem (Burnaby)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Workable Woman Community (Vancouver)
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Sunshine Coast Business Women's Network
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Business – Pitt Meadows & Maple Ridge
- **Section:** British Columbia (CA-BC)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```
- **Note:** "9th annual" summit for girls; no summit date shown on the page.

---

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
```

### Canada Learning Code (Career Collective)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.

### WiCyS Western Canada Affiliate
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/wicys-western-canada-affiliate/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page lists WiCyS-wide conferences and career fairs, none tied to the Western Canada affiliate with a date.

### Women in AI (WAI) Canada
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womeninai.co/canada (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page describes the WaiMentorship Canada program and calls for mentors; no prices, dates or program structure details shown.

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
```
- **Note:** Volunteer sign-up says "Someone from our team will review your application"; membership price not shown. Members get 30% off training programs.

### CanWIT (Canadian Women in Technology)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Tech® Canada
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://women-in-tech.org/ca/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Femme Alliance Network (FAN)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.femmealliancenetwork.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Describes the Reinvention Lab mentorship and career cohort; no intake, size or dates shown.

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
```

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
```
- **Note:** Employer seats "from $495" are employer prices, not candidate prices. Listed events (Feb 16, Feb 23) show no year.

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
```
- **Note:** Programs for girls and youth in STEM.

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
```

### WiSPY (Women in Software & Python)
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womeninsoftware.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Events are linked on Luma; the Luma page was not opened this session.

### WomenTech Network
- **Section:** National and multi-province
- **Checked:** 2026-12-25
- **Source:** https://www.womentech.net/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Lists Professional, Founding and Executive memberships without prices on the homepage. Global Conference 2027 (May 18-21, 2027) is upcoming.

---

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
```

### Women in Security and Privacy (WISP)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wisporg.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes mentorship, events and workshops; no prices, access terms or dated events shown.

### WiCyS NY Metro Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/event/financial-services-ai-security-forum/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** The listed page is a WiCyS event page showing WiCyS-wide conference navigation; no affiliate-specific prices or dated events captured.

### getWITit (NY & NJ chapter)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://getwitit.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes mentorship programs, networking events and workshops; no prices or dated events shown.

### Women In Product — New York City chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/new-york-city/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter for upcoming events.

### Latinas in Tech — New York City chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (HTTP 200, but the page body held only 'New York City'). No fields filled.

### New York Women's Chamber of Commerce (NYWCC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.nywcc.org/home (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Upcoming listings on Dec 29, 2026 and Jan 6, 2027 are outside the 12-month window. Mailing list described as weekly news.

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
```
- **Note:** Date read as March 14, 2026 from the post dated Feb 24, 2026.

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
    - date: 2026-03-25
      title: "The (AI) Future of Tableau Public: Roadmap & Community Discussion"
      url: https://usergroups.tableau.com/events/details/tableau-data-women-nyc-presents-the-ai-future-of-tableau-public-roadmap-amp-community-discussion/
```
- **Note:** Dates were shown in Spanish abbreviations ('2 dic 2026', '25 mar 2026').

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
```
- **Note:** Homepage mentions free guides and tools and weekly sessions; no dated events in the window captured.

### SheXTech NYC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### HERA (women's career-transition network)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women In Deep Tech (NYC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### NYC Women in Machine Learning & Data Science (NYC WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Software Engineering NYC
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Cybersecurity — Cyberjutsu — NY
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women.NYC (NYC Economic Development Corporation)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (browser-verification page returned instead of content). No fields filled.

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
```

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
```
- **Note:** Homepage describes workshops and free coding lessons on YouTube; no dated events shown.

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
```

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
```

### Lesbians Who Tech & Allies (LWT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://lwtsquad.com/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Homepage promotes LWTSUMMIT, June 7-9, 2027 (upcoming), with ticket options shown at $2000, $3000 and $800*; currency not stated. Summit tickets are not recorded as tiers because the ticket types were not clear.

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

### Brooklyn Women's Business Center (BWBC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://brooklynwomen.org/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page invites readers to register as a member of the center; no prices or dated events shown.

### BOC Women's Business Centers (BOC Network)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://bocwbc.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### She Means Business: Long Island
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### North Brooklyn Women Collective
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Products by Women (Women in Product Hub)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://productsbywomen.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Women In Product — San Francisco chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://womenpm.org/join-our-community/san-francisco/ (official-site, verified_by: assistant; robots.txt returned 403, page read through the page reader)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Chapter page points to the newsletter for upcoming events.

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
```
- **Note:** Chapter events listing; no dated events in the window captured.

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
```

### Silicon Valley Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://svwomenleaders.org/ (official-site, verified_by: assistant)
```yaml
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund' and 'View Receipt or Invoice'; terms not stated on the homepage"
  free_trial: not-stated
  expensable: receipts-only
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Women in AI (San Francisco Luma calendar)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### CoCo Noir Labs
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### National Coalition of 100 Black Women — Oakland Bay Area Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### WiCyS Silicon Valley Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (direct request returned 404; page reader showed only a short description). No fields filled.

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
```
- **Note:** Mentions the 2026 Latina Leaders in Tech: Essential Skills Cohort Program, without dates or size.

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
offer_schedules:
  - offer: "Weekly Bites live sessions (45-60 min)"
    schedule: {frequency: weekly, session_length: "45-60 min"}
  - offer: "Monthly Cohorts"
    schedule: {frequency: monthly}
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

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
```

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

### Renaissance Women's Business Center (San Francisco SoMa)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://rencenter.org/san-francisco-soma-wbc/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Listed classes (Jan 12 and Feb 18, 2027) are upcoming, outside the 12-month window.

### Women's Networking Alliance (WNA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (robots.txt disallows all general agents: 'Disallow: /'). Not opened.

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
```
- **Note:** Page has an 'Apply To Join' link; what it applies to was not clear, so access is not recorded.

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
```

### ASIS International San Francisco Bay Area Chapter — Women in Security (WIS) Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Bay Area Women in Machine Learning & Data Science (Bay Area WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### EntrepreneuHER
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Business Women's Community (BWC) — Silicon Valley, Campbell Chapter
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women in Business & Tech – Silicon Valley
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Third Street Community Center — STEM for Latina Girls Initiative
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women Tech Council (WTC)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womentechcouncil.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage lists programs including Girls in Tech Day and a Tech Innovator Series; no prices or dated events shown.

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
```
- **Note:** Hands-on tech conference for high school girls; no date shown.

### Women's Business Center of Utah (WBCUtah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wbcutah.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Homepage describes live in-person and virtual workshops. The '$0' figures on the page are impact counters (combined sales, funding accessed), not prices.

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
```

### Latinas in Tech — Utah chapter (LiT UT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (page body held almost no text, by direct request and page reader). No fields filled.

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
```

### Utah Valley Chamber — Women's Business Network (WBN)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thechamber.org/initiatives/womens-business-network/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Describes leadership events, workshops and members-only events; no prices or dated events shown.

### Ogden-Weber Chamber — Women in Business Committee
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.ogdenweberchamber.com/committees/wib/women-in-business-luncheons/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Shows a 2027 lunch schedule (January 26 onward), upcoming and outside the 12-month window.

### Women Who Go Utah
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Business in the City
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Utah County Women in Business (American Fork Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.americanforkchamber.org/women-in-business (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Cache Valley Women's Networking Group
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Society of Women Engineers — Greater Salt Lake (GSL SWE)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader said the site dropped the connection). No fields filled.

### Wasatch Women's Business Alliance (WWBA)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://thewwba.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Latest dated meeting shown is March 6, 2025, before the 12-month window.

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

### The Point Chamber — North Utah County Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader returned 404). No fields filled.

### The Point Chamber — Women's Business Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (robots.txt returned 403; page reader returned 404). No fields filled.

### Silicon Slopes Women in Leadership
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.

### Women in Business Association (Logan)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Cache Valley Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://cachechamber.com/wib/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Mentions a WIB Inspired Series in March and April without a year.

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

### Women Entrepreneurs LIFT
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```
- **Note:** Upcoming meetups listed for January to March (no year shown), outside the window or undated.

### Women in Management (Provo)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```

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
```
- **Note:** Page has a membership 'Application' link; whether joining is selective is not stated.

### Wine Women & Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Women Entrepreneurs Realizing Opportunities for Capital (WeROC, Kinect Capital)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://kinectcapital.org/weroc/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: partial
```
- **Note:** Describes a mentoring program ending in a pitch event; dated items shown are from September 2023, before the window.

### Brazil-Utah Chamber — Women in Business (Women Entrepreneurs Board)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.brazilutahchamber.org/committees/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### International Women's Forum Utah (IWF Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://iwfutah.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page lists membership levels without prices.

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
```
- **Note:** Program for girls and young women; junior mentee application for 7th-10th graders.

### Womenpreneurs (Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.womenpreneursutah.com/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Women's Leadership Institute (WLI Utah)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.segoleadership.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Leadership programs for women 'from emerging to the C-suite'.

### South Valley Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.southvalleychamber.com/women-in-business/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### South Utah County Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Southern Utah Business Women Network
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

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
```

### Utah Women in Tech (WIT)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://wit.irenes-ventures.com/ (official-site, verified_by: assistant; HTTP 404 status, page content returned)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page title reads 'WITT — Women in Tech Throughline, Utah'.

### Utah Women's Forum
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.utahwomensforum.org/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Shows '2026-27 Member Nominations'; selection process not described.

### Utah Women's Networking Group (UTWNG)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (connection failed from the box; page reader returned 500). No fields filled.

### Tooele Chamber — Women in Business
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Failed to load (direct request failed; page reader returned only the footer). No fields filled.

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
```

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
```

### Salt Lake City Women Leaders Association
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://slcwomenleaders.org/ (official-site, verified_by: assistant)
```yaml
cost_terms:
  refund: not-stated
  refund_note: "Site menu offers 'Cancel or Refund'; terms not stated on the homepage"
  free_trial: not-stated
  expensable: not-stated
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```

### Women's Executive Alliance (WEA, Utah Pacific Islander Chamber)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### AI, Her Way
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Utah SWENext
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### Salt Lake City Women in Machine Learning and Data Science (SLC WiMLDS)
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Status:** Skipped (no official URL in `candidates.md`, listed as `unverified`).

### WiCyS Western Washington Affiliate
- **Section:** United States (US)
- **Checked:** 2026-12-25
- **Source:** https://www.wicys.org/wicys-western-washington-affiliate-2/ (official-site, verified_by: assistant)
```yaml
events_12m:
  count: 0
  as_of: 2026-12-25
  coverage: not-visible
```
- **Note:** Page lists WiCyS-wide conferences; no affiliate-specific dated events captured.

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

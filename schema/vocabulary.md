---
type: doc
status: proposed
---

# Controlled vocabulary

**Status: proposed, v0.1. This is yours to shape.** Rename, merge, cut or add values, and a hand-check follows whatever this page says.

How it works:
- Every categorical field in [[SCHEMA]] draws its values from one list below. A value that isn't here doesn't belong in a record, so values can't drift (`mentorship` vs `Mentoring` vs `mentor-program`).
- Values are lowercase kebab-case slugs (except ISO codes and currencies). The text after each one is its definition: what it means, so two people would pick the same value.
- **Add a value here first, then use it.** Renaming a value later means updating every record that uses it, so try to settle names early.
- There's no free-form `tags` field on purpose. Every way you'd want to filter (offers, focus, region, audience, cost) is a typed field with its own list, which is what becomes a lookup table later.

Open questions for you are marked `# ?`.

## Freshness and provenance

```yaml
status:
  active: "Visible activity (an event, program intake, new posts) in the last 6 months"
  stale: "Still exists, but no visible activity for 6 to 18 months"
  dead: "No visible activity for 18+ months, site gone, or closure announced"
  unverified: "Added from sources, but nobody has checked its activity yet"

verified_by:
  curator: "Zoe checked it herself: joined, attended, clicked through, saw it with her own eyes"
  assistant: "Claude read the live public page on the date given"
  none: "Taken as the source states it, not checked"

found_via:
  web-search: "Found through a search"
  directory-or-list: "A published list or directory of communities"
  social-media: "A public social post"
  word-of-mouth: "Someone mentioned it (never record who)"
  event: "Came across it at or through an event"
  news: "News or press coverage"
  another-community: "Linked from or partnered with another community in the registry"

source_kind:
  official-site: "The community's own website"
  official-social: "The community's own social account"
  event-listing: "Eventbrite, Luma, Meetup or a similar listing page"
  registry-filing: "Government registry: charity listing, corporate registry (good for founded and org_type)"
  directory: "A third-party list or directory"
  news: "News or press article"
  review-site: "A review platform"
  public-post: "A public post by someone other than the community"
  other: "Anything else; say what in the record"

curator_relationship:
  none: "No tie"
  member: "Zoe is a member"
  former-member: "Zoe used to be a member"
  attended: "Zoe has attended an event"
  volunteer: "Zoe volunteers or has volunteered"
  speaker: "Zoe has spoken at one of its events"
  partner: "Zoe or her work partners with it"
```

## Who and where

```yaml
org_type:
  nonprofit: "Incorporated nonprofit"
  registered-charity: "Registered charity (CRA in Canada, 501(c)(3) in the US)"
  social-enterprise: "Mission-driven business"
  for-profit: "Company that runs a community as its product"
  professional-association: "Membership association for a profession"
  chapter: "Local chapter of a larger org; set parent_id"

region:
  CA: "Canada-wide"
  CA-AB: "Alberta"
  CA-BC: "British Columbia"
  CA-MB: "Manitoba"
  CA-NB: "New Brunswick"
  CA-NL: "Newfoundland and Labrador"
  CA-NS: "Nova Scotia"
  CA-NT: "Northwest Territories"
  CA-NU: "Nunavut"
  CA-ON: "Ontario"
  CA-PE: "Prince Edward Island"
  CA-QC: "Quebec"
  CA-SK: "Saskatchewan"
  CA-YT: "Yukon"
  US: "United States, country-wide"   # add states (US-CA, US-NY, ...) as records need them
  US-AL: "Alabama"
  US-AK: "Alaska"
  US-AZ: "Arizona"
  US-AR: "Arkansas"
  US-CA: "California"
  US-CO: "Colorado"
  US-CT: "Connecticut"
  US-DE: "Delaware"
  US-DC: "District of Columbia"
  US-FL: "Florida"
  US-GA: "Georgia"
  US-HI: "Hawaii"
  US-ID: "Idaho"
  US-IL: "Illinois"
  US-IN: "Indiana"
  US-IA: "Iowa"
  US-KS: "Kansas"
  US-KY: "Kentucky"
  US-LA: "Louisiana"
  US-ME: "Maine"
  US-MD: "Maryland"
  US-MA: "Massachusetts"
  US-MI: "Michigan"
  US-MN: "Minnesota"
  US-MS: "Mississippi"
  US-MO: "Missouri"
  US-MT: "Montana"
  US-NE: "Nebraska"
  US-NV: "Nevada"
  US-NH: "New Hampshire"
  US-NJ: "New Jersey"
  US-NM: "New Mexico"
  US-NY: "New York"
  US-NC: "North Carolina"
  US-ND: "North Dakota"
  US-OH: "Ohio"
  US-OK: "Oklahoma"
  US-OR: "Oregon"
  US-PA: "Pennsylvania"
  US-RI: "Rhode Island"
  US-SC: "South Carolina"
  US-SD: "South Dakota"
  US-TN: "Tennessee"
  US-TX: "Texas"
  US-UT: "Utah"
  US-VT: "Vermont"
  US-VA: "Virginia"
  US-WA: "Washington"
  US-WV: "West Virginia"
  US-WI: "Wisconsin"
  US-WY: "Wyoming"
  AU: "Australia, country-wide"
  GB: "United Kingdom, country-wide"
  NZ: "New Zealand, country-wide"
  global: "Open to members anywhere, no regional home"

reach:
  local: "One city or metro area"
  provincial-state: "One province or state"
  national: "One country"
  international: "Several countries"

format:
  online: "Everything happens online"
  in-person: "Everything happens in person"
  hybrid: "A real mix of both"

cost_model:
  free: "Free to join and to take part"
  freemium: "Free to join, with a paid tier for some offers"
  membership: "Paid membership to join"
  paid: "No membership; you pay per program or event"
  pay-what-you-can: "Sliding scale or pay what you can"
  unverified: "Official sources do not state a fee. Not the same as free."   # ? added 2026-12-06 so a record can be filed without inventing a cost. Confirm or revert.

currency:
  CAD: "Canadian dollars"
  USD: "US dollars"

price_period:
  year: "Per year"
  month: "Per month"
  one-time: "Once"
  per-event: "Per event or program"

who_can_join:
  women-only: "Open to women only"
  women-and-gender-diverse: "Open to women and non-binary or gender-diverse people"   # ? one value, or split them
  women-focused-open-to-all: "Centres women, but anyone can join"

career_stage:   # ladder for top_career_stage: student < early-career < mid-career < senior < executive (founder, career-changer and returner are not on the ladder)
  student: "In school or a bootcamp"
  early-career: "Roughly 0 to 5 years in"
  mid-career: "Roughly 5 to 12 years in"
  senior: "Senior individual contributors and managers"
  executive: "Directors, VPs, C-suite, board"
  founder: "Founding or running a company"
  career-changer: "Moving into the field from another one"
  returner: "Coming back after a break (caregiving, health, other)"

audience_focus:   # ? use only when the community says so itself, never inferred
  black-women: "Centres Black women"
  indigenous-women: "Centres Indigenous women"
  women-of-colour: "Centres women of colour"
  newcomers-immigrants: "Centres newcomers and immigrant women"
  lgbtq2s-plus: "Centres 2SLGBTQ+ women"
  women-with-disabilities: "Centres women with disabilities"
  mothers-caregivers: "Centres mothers and caregivers"
  francophone: "Runs in French"
  latin-identified: "Communities for Latin-identified people (Latina, Latine, Latinx, Hispanic)"

sector:   # tech and STEM first; more sectors get added here when the registry expands
  tech: "Technology and digital careers"
  stem: "Science, engineering and math beyond tech"
  cross-industry: "Open to any industry or field; not tied to one sector"

focus_area:
  general-tech: "Tech broadly, no single specialty"
  software-engineering: "Building software"
  data-ai: "Data science, analytics, machine learning, AI"
  product-management: "Product management"
  design-ux: "Design, UX, research"
  cybersecurity: "Security"
  cloud-devops: "Cloud, infrastructure, DevOps, SRE"
  hardware-engineering: "Hardware, electronics, embedded"
  tech-entrepreneurship: "Founding and funding tech companies"
  tech-leadership: "Leadership, management, boards"
  engineering: "Engineering outside software (civil, mechanical, energy...)"
  science-research: "Science and research careers"
```

## What you get, and whether it's real

```yaml
offer_type:
  mentorship: "One-to-one or small-group mentorship program"
  sponsorship: "Program where senior people actively advocate for members"
  peer-circles: "Recurring small peer groups or masterminds"
  job-board: "Job postings for members"
  career-coaching: "Coaching, resume review, interview prep"
  workshops: "Skill-building workshops"
  courses-training: "Structured courses, bootcamps, certifications"
  leadership-program: "Cohort-based leadership development"
  networking-events: "Mixers, socials, meetups"
  conference: "A conference the community runs"
  online-community: "A members' space: Slack, Discord, Circle, forum"
  speaking-opportunities: "Help getting on stages and panels"
  scholarships: "Scholarships or bursaries"
  grants-funding: "Grants, prizes, investment access"
  perks-discounts: "Discounts, free tickets, partner perks"
  resource-library: "Guides, templates, recordings"
  newsletter: "Regular newsletter"
  volunteering: "Ways to volunteer or lead"
  childcare-support: "Childcare at events or caregiver support"
  referrals-introductions: "Introductions, referrals or warm connections to jobs, clients, investors or people"

delivery:
  verified: "Exists and is accessible as described"
  partial: "Exists, but smaller, older or thinner than promised"
  members-only: "Behind a login or paywall, so it couldn't be checked from outside"
  not-found: "Promised, but no trace of it"
  broken: "The link is dead or the page is empty"
  unchecked: "Not checked yet"
```

## Cost, access, schedule and outcomes

```yaml
price_kind:
  dues-tier: "A dues level, e.g. base, premium, Platinum"
  initiation-fee: "A one-time fee to join, on top of dues"
  add-on: "An optional extra bought separately, e.g. a coaching plan"
  event-ticket: "Price of a single event or ticket type"
  program-fee: "Price of a course, cohort or program"

fact_basis:
  claimed: "Stated by the community; not checked beyond that"
  observed: "Counted or seen on a public page, listing or recap"
  unverified: "Could not be seen (behind a login or paywall, checkout-only)"

refund_terms:
  refundable: "Full refund within a stated window"
  partial: "Partial refund, credit, or refund only in some cases"
  non-refundable: "No refunds, as stated"
  not-stated: "No refund or cancellation terms found on public pages"

free_trial:
  yes: "A free trial or free first event is offered, as stated"
  no: "The community says there is no free trial"
  not-stated: "Not mentioned on public pages"

expensable:
  stated: "The community says the cost can be expensed or claimed as professional development"
  receipts-only: "Receipts or invoices are offered, with no statement about expensing"
  not-stated: "Neither is mentioned on public pages"

join_route:
  open: "Anyone who fits can join right away"
  application: "You apply and the community decides"
  invite-only: "You join only by invitation or referral"
  not-stated: "How you join is not stated"

selectivity:
  selective: "The community says it reviews or selects applicants"
  not-selective: "An application exists, but anyone who applies is accepted"
  not-applicable: "No application"
  not-stated: "Not stated"

waitlist_status:
  open: "A waitlist is open now"
  sometimes: "A waitlist is used when full, as stated"
  none: "No waitlist, as stated or seen"
  not-stated: "Not stated"

frequency:
  weekly: "About once a week"
  biweekly: "About every two weeks"
  bi-monthly: "Every two months"
  monthly: "About once a month"
  quarterly: "About every three months"
  annual: "Once a year"
  cohort-based: "Runs in intakes, not on a fixed rhythm"
  on-demand: "Available any time, e.g. recordings or a library"
  irregular: "Runs, but with no stated rhythm"
  not-stated: "How often it runs is not stated"

pairing_method:
  staff-paired: "The community pairs people"
  self-selected: "People choose their own mentor, coach or group"
  group: "Runs as a group, no one-to-one pairing"
  application-based: "Places are assigned after an application"
  not-stated: "How people are paired is not stated"

count_coverage:
  complete: "Every dated event in the window was visible and counted"
  partial: "Only some events were visible, e.g. public ones only; the count is a minimum"
  not-visible: "Events are behind a login or not listed publicly"

outcome_kind:
  promotions: "Promotions or advancement"
  placements: "Jobs or hires"
  funding: "Funding, loans or investment raised"
  skills-confidence: "Skills, confidence or leadership growth"
  business-growth: "Revenue, clients or business results"
  other: "Anything else; say what in the claim"
```

## Events

```yaml
event_type:
  workshop: "Hands-on skill session"
  panel-talk: "Panel, keynote or talk"
  networking: "Mixer, social, meetup"
  conference: "Multi-session conference"
  mentorship-session: "Mentorship circle or session"
  peer-circle: "Peer group meeting"
  hackathon: "Hackathon or build day"
  webinar: "Online talk or session"
  career-fair: "Hiring or career fair"
  awards-gala: "Awards night or gala"
  fundraiser: "Fundraising event"
  program-cohort: "Start of a cohort-based program"
  other: "Anything else"

event_status:
  upcoming: "Scheduled, hasn't happened yet"
  happened: "Took place (ideally with a recap_url as evidence)"
  cancelled: "Cancelled"
  postponed: "Postponed, no new date yet"
  unconfirmed: "Was listed, but no sign it actually took place"
```

## Reviews

```yaml
review_platform:   # ? confirm each platform's terms before the first review from it
  reddit: "Public Reddit thread"
  google-reviews: "Google Maps / Business reviews"
  linkedin-public-post: "Public LinkedIn post"
  public-blog: "A personal or company blog post"
  news-article: "Quoted in news coverage"
  youtube-public: "Public video or comment"
  other: "Anything else public; say what in the summary"

reviewer_context:
  member: "Says she's a current member"
  former-member: "Says she used to be a member"
  event-attendee: "Went to an event"
  program-participant: "Did a specific program (mentorship, cohort)"
  unknown: "Doesn't say"

sentiment:
  positive: "Mostly good"
  mixed: "Good and bad"
  negative: "Mostly bad"
  neutral: "Factual, no clear lean"

review_topic:
  mentorship-quality: "How good the mentorship actually is"
  events-quality: "What the events are like"
  career-outcomes: "Jobs, promotions, raises that came from it"
  networking-value: "Who you actually meet"
  belonging: "Feeling welcome and included"
  cost-value: "Whether it's worth the money"
  responsiveness: "Whether the organization answers and follows through"
  promises-vs-reality: "Gap between what's advertised and what's there"
  safety-moderation: "How harassment, spam or conflict is handled"
  accessibility: "Physical, financial or schedule accessibility"
  organization-health: "How the organization is run, as a whole (never about one named person)"
```

## People a community publicly names

Added 2026-12-31 for `past_speakers`, `coaches_mentors` and `city_ambassadors` (see [[decisions]]).

```yaml
people_basis:
  community_page: "Published by the community itself on an allowed page"
  unverified: "Any other source. Stays internal."

listing_status:
  listed: "The community still lists it"
  no_longer_listed: "A successful check of the same complete list no longer shows it"
  withdrawn_confirmed: "The community explicitly says the role or listing ended"
  suppressed: "Hidden because of a removal request; the personal details are deleted"

coach_mentor_role:
  coach: "Listed as a coach"
  mentor: "Listed as a mentor"
  coach_and_mentor: "Listed as both a coach and a mentor"
```

Added 2026-12-31, later the same day (Zoe), for moderator roles and cohorts.

```yaml
past_speaker_role:
  speaker: "Listed as a speaker, panelist or keynote speaker"
  moderator: "Listed as a moderator"

cohort_kind:
  cohort: "Published as a cohort"
  program: "Published as a program or program intake"

cycle_status:
  announced: "Published but not yet open"
  open: "Applications or registration are open"
  closed: "Applications or registration have closed"
  started: "The cohort or program has started"
  cancelled: "The community cancelled it"
  unknown: "The community does not say and the dates do not establish it"
```

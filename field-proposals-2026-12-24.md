---
type: doc
status: reviewed
---

# Field proposals, 2026-12-24

**Status: reviewed by Zoe on 2026-12-25.** Approved items (including `program_structure`, renamed from `program_details`) were added to `schema/SCHEMA.md` and `schema/vocabulary.md`. `led_by_roles` was dropped. See [[decisions]].

The goal is to help anyone compare communities: what it costs in full, how much time it takes, what you actually get, and how hard it is to get in. The proposals keep to a few well-defined fields rather than many small ones.

## What is already covered, and what is proposed

| Fact to record | Already covered by | Proposed new |
|---|---|---|
| Cost model (free, freemium, paid dues, paid, pay what you can) | `cost_model` | |
| Headline price, currency, billing period | `price`, `currency`, `price_period` | |
| Every tier, initiation fees, add-ons, ticket prices | `price_notes` (free text today) | **1. `price_tiers`**, a structured list |
| Cancellation and refund terms, free trial | `price_notes` (free text today) | **2. `cost_terms`** |
| Whether it says it can be expensed, or gives receipts | `price_notes` (free text today) | **2. `cost_terms`** |
| Format and city | `format`, `cities`; event `format`, `cities` | |
| How often things run, session length | offer `note` (free text today) | **3. `schedule`** on each offer |
| Dated events in the last 12 months | event records (one per occurrence, last 12 months) | **4. `events_12m`**, a count with how complete it is |
| Recaps, recordings, photos | event `recap_url`; offer `evidence` | |
| Seniority of speakers, mentors and coaches, by role | offer `note` (free text today) | **5. `led_by_roles`** on each offer |
| How programs run (intake dates, cohort size, pairing, coaching frequency) | offer `note` (free text today) | **6. `program_details`** on each offer |
| Job board activity (newest posting, count) | `job-board` offer `note`, e.g. "3 postings, newest from 2024" | |
| Published outcomes, as the community's own claim | body notes only | **7. `outcomes_claimed`** |
| Career stage served, as stated | `career_stages` (empty means every stage) | |
| Top career stage | none | **8. `top_career_stage`** (optional; see the note there) |
| Who can join, by gender | `who_can_join` | |
| How you get in (open, application, invite-only), selectivity, waitlist, time to first event | body notes and `price_notes` today | **9. `access`** |
| Cohort size or capacity | none | **9. `access`** (community) and **6. `program_details`** (one program) |
| Peer groups, workshops, speaking, volunteering, sponsorship, coaching | offer types `peer-circles`, `workshops`, `speaking-opportunities`, `volunteering`, `sponsorship`, `career-coaching`, `mentorship`, each with `claim` vs `delivered` | none; one optional offer type, **10. `referrals-introductions`** |
| Source URL, date checked, who checked | `sources` (`url`, `accessed`, `supports`, `verified_by`); offer `claimed_at`, `checked`, `verified_by` | none; each new field is listed in `sources.supports` |
| Claim vs evidence | offer `claim` / `delivered` / `evidence`; the claimed count field is labelled as a claim | none; new fields follow the same pattern (see below) |

## How every proposed field keeps its source and its claim-or-evidence label

- **Source and date.** Each new field is named in the `supports` list of the `sources` row it came from. That row already carries the URL, the date checked (`accessed`) and who checked it (`verified_by`). No separate source fields are needed.
- **Claim vs evidence.** A fact the community states about itself is a claim, the same way the claimed count is. Where a field can also be checked from outside, it gets a companion `_basis` value: `claimed` (stated by the community, not checked), `observed` (counted or seen on a public page, listing or recap), or `unverified` (couldn't be seen). Offer-level fields inherit the offer's own `delivered` value, so they don't need one.
- **No people.** Roles only, never names, handles or employers of speakers, mentors, coaches or organizers.
- **Update (Zoe, 2026-12-31):** names of speakers, mentors and coaches a community itself publicly lists may now be recorded in `past_speakers` and `coaches_mentors`, and city ambassadors in `city_ambassadors`. Organizers are still recorded by role only.

## Proposals

### 1. `price_tiers` — Approved (2026-12-25)

- **Type:** `list<object>`, child table `community_price_tiers`.
- **Row fields:**
  - `name` (string): the tier or item as the community names it, e.g. "Core", "Platinum", "Initiation fee".
  - `kind` (enum `price_kind`, proposed): `dues-tier`, `initiation-fee`, `add-on`, `event-ticket`, `program-fee`.
  - `amount` (number), `currency` (enum `currency`), `period` (enum `price_period`).
  - `includes` (string, optional): what this tier adds, in a few words.
  - `basis` (enum `fact_basis`, proposed): `claimed`, `observed`, `unverified`.
- **Proposed vocabulary:**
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
  ```
- **Definition:** One row per price the community publishes: each dues tier, any initiation fee, each paid add-on, and typical event or program prices. `price`, `currency` and `price_period` stay as the headline price.
- **Why it's needed:** `price` holds one number, so other tiers end up as prose in `price_notes`. Rows let anyone compare the full cost, not just the headline rate.
- **Example:** Monday Girl, from its record's notes: `{name: "Core", kind: dues-tier, amount: 21, currency: USD, period: month}`, `{name: "Initiation fee", kind: initiation-fee, amount: 50, currency: USD, period: one-time}`, `{name: "Coaching plan", kind: add-on, amount: 250, currency: USD, period: year}`. The Platinum tier would be `unverified` until seen on the live page.
- **Public pages?** Often, on pricing or join pages. Caveats: some prices appear only at checkout or after signing up; early-bird and dues-holder discounts vary; sites whose terms ban automated access are read by hand only. Anything not seen is `unverified`, never guessed. `currency` today lists only CAD and USD, so other currencies would need new values.

### 2. `cost_terms` — Approved (2026-12-25)

- **Type:** `object` with four parts:
  - `refund` (enum `refund_terms`, proposed)
  - `refund_note` (string, optional): the terms in a few words, e.g. "cancel any time, no refund for the current year"
  - `free_trial` (enum `free_trial`, proposed)
  - `expensable` (enum `expensable`, proposed)
- **Proposed vocabulary:**
  ```yaml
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
  ```
- **Definition:** What happens if you cancel, whether you can try before paying, and whether the community says the cost can go through an employer.
- **Why it's needed:** These change the real cost of joining, and none of them has a field today.
- **Example:** `cost_terms: {refund: not-stated, free_trial: not-stated, expensable: not-stated}` when the public pages say nothing.
- **Public pages?** Sometimes, in FAQs or terms pages. Caveats: refund terms often sit only in checkout or the terms you accept when paying; expensing statements are rare. `not-stated` means not found, not "no".

### 3. `schedule` on each offer — Approved (2026-12-25)

- **Type:** `object` on the `offer` row:
  - `frequency` (enum `frequency`, proposed)
  - `session_length` (string, optional): as stated, e.g. "90 minutes", "half day"
- **Proposed vocabulary:**
  ```yaml
  frequency:
    weekly: "About once a week"
    biweekly: "About every two weeks"
    monthly: "About once a month"
    quarterly: "About every three months"
    annual: "Once a year"
    cohort-based: "Runs in intakes, not on a fixed rhythm"
    on-demand: "Available any time, e.g. recordings or a library"
    irregular: "Runs, but with no stated rhythm"
    not-stated: "How often it runs is not stated"
  ```
- **Definition:** How often one offer runs and how long a session lasts. Format and city stay in the existing `format` and `cities` fields.
- **Why it's needed:** Time is part of what joining costs. Today it only appears in free-text notes, if at all.
- **Example:** Toast's `networking-events` offer: `schedule: {frequency: monthly}`, from "Monthly IRL meetups in major cities".
- **Public pages?** Often, on program or event pages and public calendars. Caveats: programs behind a login often don't state it publicly; a stated rhythm is a claim until dated events back it up.

### 4. `events_12m` — Approved (2026-12-25; records each dated event with its link)

- **Type:** `object`:
  - `count` (integer): dated events found in the last 12 months
  - `as_of` (date): when the count was made
  - `coverage` (enum `count_coverage`, proposed)
  - `with_recap` (integer, optional): how many of those have a recap, recording or photos
- **Proposed vocabulary:**
  ```yaml
  count_coverage:
    complete: "Every dated event in the window was visible and counted"
    partial: "Only some events were visible, e.g. public ones only; the count is a minimum"
    not-visible: "Events are behind a login or not listed publicly"
  ```
- **Definition:** How many dated events the community held in the last 12 months, counted from event records, listings or recaps. Kept apart from claims like "exclusive meetups throughout the year", which stay in the offer's `claim`.
- **Why it's needed:** It is evidence of delivery, and a claim of regular events can be checked against it.
- **Example:** `events_12m: {count: 26, as_of: 2026-12-24, coverage: partial, with_recap: 4}`.
- **Public pages?** Often, on public calendars (Luma, Eventbrite, Meetup) and recap posts. Caveats: events behind a login aren't listed publicly, so counts are often `partial`; a low count can mean poor visibility, not low activity.

### 5. `led_by_roles` on each offer — Dropped (2026-12-25; dated event links in `events_12m` are enough)

- **Type:** `list<enum>`, vocab `guide_role` (proposed).
- **Proposed vocabulary:**
  ```yaml
  guide_role:   # ? roles only, never names
    executive: "Directors, VPs, C-suite, board seats"
    hiring-manager: "People who hire or manage teams"
    investor: "Investors, funders, angels"
    coach: "Professional coaches"
    expert-practitioner: "Specialists presenting their craft"
    peer: "People at a similar career stage"
    not-stated: "Who leads or speaks is not stated"
  ```
- **Definition:** The roles of the speakers, mentors, coaches or facilitators of one offer, as the community describes them. Never names.
- **Why it's needed:** Who is in the room, and who leads it, is a big part of what an offer is worth, and no field records it.
- **Example:** Toast's `sponsorship` offer (Champions Program): `led_by_roles: [executive]`, from "senior leaders trained to actively advocate".
- **Public pages?** Sometimes, on program pages and public event listings. Caveats: names are often listed but roles aren't, so the role may have to be left `not-stated` rather than inferred; programs behind a login rarely show it.

### 6. `program_details` -> `program_structure` on each offer — Renamed & Approved (2026-12-25)

- **Type:** `object` on the `offer` row:
  - `intake` (string, optional): intake dates or windows, as stated
  - `cohort_size` (integer, optional): as stated
  - `pairing` (enum `pairing_method`, proposed)
  - `meeting_frequency` (enum `frequency`, proposed, same list as proposal 3)
- **Proposed vocabulary:**
  ```yaml
  pairing_method:
    staff-paired: "The community pairs people"
    self-selected: "People choose their own mentor, coach or group"
    group: "Runs as a group, no one-to-one pairing"
    application-based: "Places are assigned after an application"
    not-stated: "How people are paired is not stated"
  ```
- **Definition:** How a structured program (mentorship, coaching, leadership cohort, sponsorship program) actually runs.
- **Why it's needed:** Two programs with the same name can run very differently. Today these details sit in free-text notes.
- **Example:** Toast's `career-coaching` offer: `program_details: {meeting_frequency: not-stated}`, with the note "annual plans include 3:1 career coaching sessions".
- **Public pages?** Sometimes, on program pages. Caveats: intake dates and cohort sizes are often shared only with applicants or inside the program.

### 7. `outcomes_claimed` — Approved (2026-12-25)

- **Type:** `list<object>`, child table `community_outcomes`.
- **Row fields:** `claim` (string, the community's own words or a short paraphrase), `kind` (enum `outcome_kind`, proposed), `as_of` (date, when the claim was published or read), `claimed_at` (url).
- **Proposed vocabulary:**
  ```yaml
  outcome_kind:
    promotions: "Promotions or advancement"
    placements: "Jobs or hires"
    funding: "Funding, loans or investment raised"
    skills-confidence: "Skills, confidence or leadership growth"
    business-growth: "Revenue, clients or business results"
    other: "Anything else; say what in the claim"
  ```
- **Definition:** Results the community publishes about itself. Always a claim, never checked as fact, and labelled that way. Individual testimonials are not collected.
- **Why it's needed:** Communities publish results, and readers should see them next to the evidence, clearly marked as the community's own claim.
- **Example:** Coralus: `{claim: "more than $21 million CAD in zero-interest loans", kind: funding, as_of: 2026-12-06, claimed_at: "https://coralus.world/about"}`.
- **Public pages?** Sometimes, on about or impact pages and annual reports. Caveats: claims are rarely dated or sourced by the community; surveys behind them are usually not published.

### 8. `top_career_stage` — Approved (2026-12-25; ladder: student < early-career < mid-career < senior < executive; founder, career-changer and returner are not on the ladder)

- **Type:** `enum`, vocab `career_stage` (existing).
- **Definition:** The highest career stage the community says it serves, as one value from `career_stages`.
- **Why it's needed:** `career_stages` lists every stage served, but not which one the community is built around. Optional: if Zoe would rather not rank stages, this can be skipped.
- **Example:** Monday Girl: `career_stages: [early-career, mid-career, senior, executive, founder]`, `top_career_stage: executive`.
- **Public pages?** Only when the community says so. Caveat: `founder`, `career-changer` and `returner` don't sit on a seniority ladder, so "top" needs Zoe's definition. `# ?` how should founder rank against executive?

### 9. `access` — Approved (2026-12-25)

- **Type:** `object`:
  - `join_route` (enum `join_route`, proposed)
  - `selective` (enum `selectivity`, proposed)
  - `asks_for` (string, optional): what an application asks for, e.g. "LinkedIn profile, short statement"
  - `capacity` (integer, optional): stated cap on places
  - `waitlist` (enum `waitlist_status`, proposed)
  - `time_to_first` (string, optional): stated time from joining to the first event, pairing or program, e.g. "next monthly meetup", "paired within 2 weeks"
- **Proposed vocabulary:**
  ```yaml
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
  ```
- **Definition:** How you get in, how selective it is, and how long until you get something out of it. Whether it costs money stays in `cost_model`.
- **Why it's needed:** `who_can_join` covers gender only. Nothing records whether joining needs an application, an invitation, or a wait.
- **Example:** Monday Girl: `access: {join_route: application, selective: not-stated}`, from "joining is by application".
- **Public pages?** Partly. Join pages often say "apply" but not whether they select, what they ask, or how long it takes. Caveats: acceptance rates are almost never public; time to first event is rarely stated and is best left blank rather than estimated.

### 10. Offer type `referrals-introductions` — Approved (2026-12-25)

- **Type:** new value in the existing `offer_type` vocabulary. No new field.
- **Proposed vocabulary:**
  ```yaml
  referrals-introductions: "Introductions, referrals or warm connections to jobs, clients, investors or people"
  ```
- **Definition:** Adds one offer type for introductions and referrals.
- **Why it's needed:** The kinds of support listed for comparison are already covered by existing offer types, each with its own `claim`, `delivered`, `evidence` and `note`: peer groups by `peer-circles`, practice workshops by `workshops`, chances to speak by `speaking-opportunities`, volunteer leadership by `volunteering`, sponsorship by `sponsorship`, coaching and office hours by `career-coaching` and `mentorship`. Introductions and referrals have no close fit; `sponsorship` means senior people advocating for someone, which is different.
- **Example:** An offer row `{type: referrals-introductions, claim: "Warm introductions to investors", delivered: unchecked}`.
- **Public pages?** As for any offer: the claim is usually public; delivery often isn't.

## Open questions for Zoe

- `# ?` Approve all, some, or none of these? Nothing changes in `schema/` until you say.
- `# ?` Should approved fields be filled only on new first touches, as decided on 2026-12-24, or also on existing records later?
- `# ?` For `top_career_stage`: how should `founder`, `career-changer` and `returner` rank?

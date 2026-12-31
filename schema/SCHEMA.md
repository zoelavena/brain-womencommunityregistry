---
type: doc
---

# Schema

This is the contract between the registry today (markdown files in Obsidian) and the registry later (a database). Every record's frontmatter follows it. Check every touched record by hand against this page and [[vocabulary]]. The ```yaml blocks below are the rules, so **editing this page changes the rules**.

When the registry moves to a database, each table here becomes a table there, each field becomes a column, and each `list<object>` becomes a child table keyed by its parent's ID.

Categorical values come from [[vocabulary]]. Add a value there before using it in a record.

## Ground rules

- **IDs never change and are never reused.** `com-0001`, `evt-0001`, `rev-0001`. The next ID is the highest existing number plus one. A rename changes `name` and the slug in the file name, never the `id`.
- **File name** is `<id>-<slug>.md`, for example `com-0007-chic-geek.md`. The slug is lowercase kebab-case and may change on a rename. Obsidian updates the links.
- **Never delete a record.** A community that folds becomes `status: dead`. A duplicate gets `merged_into` the record that keeps going. Both stay, so links and history don't break.
- **Events and reviews link back two ways that must agree:** `community_id` (the database key) and `community` (the Obsidian link, so backlinks work). Check they point at the same record.
- **No people.** There is no field for a person's name, handle, email or photo, on purpose. Communities are recorded, individuals aren't.
- **Exception (Zoe, 2026-12-31):** `past_speakers`, `coaches_mentors` and `city_ambassadors` may hold the names of people a community itself publicly lists in those roles. No other field holds a person's name. See [[decisions]].
- **Plain YAML only:** one value per line, `YYYY-MM-DD` dates, quotes around anything containing `: ` or a wikilink, no multi-line strings. Empty optional fields can be left blank or removed.

### Types

| Type | Means | Database column |
|---|---|---|
| `id` | `com-0001` style, prefix per table | primary key, text |
| `ref` | an ID in another table | foreign key |
| `string` | short single-line text | text |
| `url` | full `https://` address | text |
| `date` | `YYYY-MM-DD` | date |
| `integer` / `number` | whole number / any number | integer / numeric |
| `boolean` | `true` / `false` | boolean |
| `enum` | one value from a vocabulary | text with a check constraint (or lookup table) |
| `wikilink` | `"[[file-name]]"`, Obsidian only | dropped at migration (the `ref` beside it is the real key) |
| `list<enum>` / `list<string>` / `list<url>` | several values | array column, or a join table |
| `object` | grouped optional sub-fields on one record | prefixed columns (e.g. `access_join_route`) or a 1:1 child table |
| `list<object>` | rows of a child table | child table with `<parent>_id` and `position` |

Field options: `required: true`, `required_unless: "field=value"`, `min` (list length), `max_words`, `future_ok` (dates that may be in the future), `const` (fixed value).

## Tables

```yaml
tables:
  community: {prefix: com, folder: registry/communities}
  event: {prefix: evt, folder: registry/events}
  review: {prefix: rev, folder: registry/reviews}
```

```yaml
rules:
  rollout: [CA-AB, CA-ON, CA-BC, US]   # research order: Alberta, then Ontario, then British Columbia, then the US
  recheck_after_days: 180       # a record (or an offer check) older than this is due for a re-check
  active_window_days: 183       # 'active' means visible activity within this window
  stale_after_days: 183         # no visible activity for this long: 'stale'
  dead_after_days: 548          # no visible activity for ~18 months, site gone, or closure announced: 'dead'
  unverified_grace_days: 30     # how long a new record may sit unverified before it's flagged
  events_lookback_days: 365     # log past events from the last 12 months, plus everything upcoming
  quote_max_words: 30           # longest member quote we keep; paraphrase the rest
```

## community

One organization, network, association or chapter that women can join. Chapters of a national org get their own record, with `parent_id` pointing at the parent.

```yaml
community:
  # Identity
  id: {type: id, required: true, desc: "Stable ID, com-0001. Never changes."}
  type: {type: string, required: true, const: community}
  name: {type: string, required: true, desc: "Current public name"}
  aliases: {type: list<string>, desc: "Former names, acronyms, other spellings. Obsidian links resolve through these."}
  url: {type: url, required: true, desc: "Official website"}
  parent_id: {type: ref, ref: community, desc: "For a chapter: the parent organization's ID"}
  merged_into: {type: ref, ref: community, desc: "Set only on a duplicate: the ID of the record that replaces it"}
  org_type: {type: enum, vocab: org_type, required: true}
  founded: {type: integer, desc: "Year founded, from an official or registry source"}

  # Where and how
  regions: {type: list<enum>, vocab: region, required: true, min: 1, desc: "Where it serves members. ISO 3166-2 codes."}
  cities: {type: list<string>, desc: "Cities with chapters or regular in-person activity"}
  reach: {type: enum, vocab: reach, required: true}
  format: {type: enum, vocab: format, required: true}

  # Cost
  cost_model: {type: enum, vocab: cost_model, required: true}
  price: {type: number, desc: "Membership or typical price, in the currency below"}
  currency: {type: enum, vocab: currency}
  price_period: {type: enum, vocab: price_period}
  price_notes: {type: string, desc: "Tiers, student rates, scholarships for the fee, as stated by the community"}
  price_tiers: {type: list<object>, object: price_tier, desc: "Structured list of published prices: tiers, initiation fees, add-ons, tickets. Child table community_price_tiers."}
  cost_terms: {type: object, object: cost_terms, desc: "Refund and cancellation terms, free trial, and whether it says it can be expensed"}

  # Who it's for
  who_can_join: {type: enum, vocab: who_can_join, required: true}
  career_stages: {type: list<enum>, vocab: career_stage, desc: "Leave empty if it's for every stage"}
  top_career_stage: {type: enum, vocab: career_stage, desc: "Highest stage on the ladder (student < early-career < mid-career < senior < executive) stated by the community; founder, career-changer and returner are not on the ladder"}
  audience_focus: {type: list<enum>, vocab: audience_focus, desc: "Only when the community itself says it centres this group"}
  sectors: {type: list<enum>, vocab: sector, required: true, min: 1}
  focus_areas: {type: list<enum>, vocab: focus_area, required: true, min: 1}
  access: {type: object, object: access, desc: "How you join (open, application, invite-only), selectivity, capacity, waitlist, and time to first event"}

  # Size and reach, as the community claims it
  members_claimed: {type: integer, desc: "Member count the community claims. A claim, not a fact: back it with a source."}
  members_claimed_as_of: {type: date, desc: "When that claim was published or read"}
  chapters_count: {type: integer}

  # How to reach them (the organization's own channels, never a person's)
  join_url: {type: url}
  contact_url: {type: url, desc: "Contact page or general inbox page. No personal emails."}
  newsletter_url: {type: url}
  socials: {type: list<url>, desc: "Official public social accounts"}
  event_platforms: {type: list<object>, object: event_platform, desc: "Where the community posts events and sells or gives out tickets, separate from socials. Child table community_event_platforms."}

  # What you get: promised vs delivered
  offers: {type: list<object>, object: offer, desc: "One row per thing they promise. Child table community_offers."}
  events_12m: {type: object, object: events_12m, desc: "Count of dated events found in the last 12 months, with each dated event and its link"}
  next_event: {type: object, object: next_event, desc: "The earliest upcoming dated event published when the record was checked"}
  outcomes_claimed: {type: list<object>, object: outcome_claim, desc: "Results the community publishes about itself. Always a claim, never testimonials. Child table community_outcomes."}

  # Who's in the community: people the community itself publicly names (narrow exception to "No people", Zoe, 2026-12-31)
  past_speakers: {type: list<object>, object: past_speaker, desc: "Speakers and moderators the community lists for its past events. Empty list when none are published."}
  coaches_mentors: {type: list<object>, object: coach_mentor, desc: "Coaches and mentors the community lists publicly. Empty list when none are published."}
  city_ambassadors: {type: list<object>, object: city_ambassador, desc: "Ambassadors the community lists publicly, for a city, region or country. Empty list when none are published."}
  cohorts: {type: list<object>, object: cohort, desc: "Cohorts and program intakes the community publishes, with their dates. Empty list when none are published."}

  # Freshness
  status: {type: enum, vocab: status, required: true}
  last_verified: {type: date, required_unless: "status=unverified", desc: "Last time anyone checked this record against live sources"}
  last_verified_by: {type: enum, vocab: verified_by, required_unless: "status=unverified"}

  # Provenance
  added: {type: date, required: true}
  found_via: {type: enum, vocab: found_via, required: true}
  found_via_note: {type: string, desc: "Which list, search or event. No names of people who mentioned it."}
  curator_relationship: {type: enum, vocab: curator_relationship, desc: "Disclosure, for honesty: any tie the curator has to this community"}
  sources: {type: list<object>, object: source, required: true, min: 1, desc: "Where each fact came from. Child table community_sources."}
```

## event

Something a community held or has scheduled. Log past events from the last 12 months and everything upcoming. One record per occurrence; a monthly series shares a `series` name.

```yaml
event:
  id: {type: id, required: true, desc: "Stable ID, evt-0001"}
  type: {type: string, required: true, const: event}
  community_id: {type: ref, ref: community, required: true}
  community: {type: wikilink, required: true, desc: "\"[[com-0001-slug]]\" for Obsidian backlinks. Must match community_id."}
  title: {type: string, required: true}
  event_type: {type: enum, vocab: event_type, required: true}
  series: {type: string, desc: "Name of a recurring series, e.g. a monthly mentorship circle"}
  start: {type: date, required: true, future_ok: true}
  end: {type: date, future_ok: true, desc: "Only for multi-day events"}
  status: {type: enum, vocab: event_status, required: true}
  format: {type: enum, vocab: format, required: true}
  cities: {type: list<string>}
  regions: {type: list<enum>, vocab: region}
  cost_model: {type: enum, vocab: cost_model}
  price: {type: number}
  currency: {type: enum, vocab: currency}
  url: {type: url, desc: "Listing or registration page"}
  recap_url: {type: url, desc: "Evidence it actually happened: recap post, photos, recording"}
  sold_out: {type: boolean}
  attendance_claimed: {type: integer, desc: "Attendance the community claims, with a source"}
  last_verified: {type: date, required: true}
  added: {type: date, required: true}
  sources: {type: list<object>, object: source, required: true, min: 1}
```

## review

What a member said about a community in public. It records the community's side of the story, **never the reviewer**: no names, handles, photos, employers or other details, even if they're on the original post. Always link the source.

```yaml
review:
  id: {type: id, required: true, desc: "Stable ID, rev-0001"}
  type: {type: string, required: true, const: review}
  community_id: {type: ref, ref: community, required: true}
  community: {type: wikilink, required: true, desc: "Must match community_id"}
  platform: {type: enum, vocab: review_platform, required: true}
  source_url: {type: url, required: true, desc: "Link to the public post or review"}
  posted: {type: date, required: true, desc: "When the member posted it (use the 1st of the month if only the month is shown)"}
  captured: {type: date, required: true, desc: "When it was read and logged here"}
  reviewer_context: {type: enum, vocab: reviewer_context, required: true, desc: "Their relationship to the community, as they describe it. Nothing more."}
  sentiment: {type: enum, vocab: sentiment, required: true}
  topics: {type: list<enum>, vocab: review_topic, required: true, min: 1}
  summary: {type: string, required: true, desc: "Paraphrase of what they said about the community, in neutral words"}
  quote: {type: string, max_words: 30, desc: "Optional short exact quote about the community. Nothing that identifies the writer."}
  terms_ok: {type: boolean, required: true, desc: "The platform's terms allow linking and short quoting, checked for this platform"}
  added: {type: date, required: true}
```

## Child tables

### offer (community_offers)

One thing a community promises you get by joining, and whether it's real. This is the heart of the registry.

```yaml
offer:
  type: {type: enum, vocab: offer_type, required: true}
  claim: {type: string, required: true, desc: "What they say you get, paraphrased or a very short quote"}
  claimed_at: {type: url, desc: "The page where they promise it"}
  delivered: {type: enum, vocab: delivery, required: true}
  checked: {type: date, required_unless: "delivered=unchecked", desc: "When it was last checked"}
  verified_by: {type: enum, vocab: verified_by, required_unless: "delivered=unchecked"}
  evidence: {type: url, desc: "What shows it exists (or doesn't): the board, the program page, a recap"}
  note: {type: string, desc: "What was found, in plain words, e.g. '3 postings, newest from 2024'"}
  schedule: {type: object, object: offer_schedule, desc: "How often this offer runs and how long a session lasts"}
  program_structure: {type: object, object: program_structure, desc: "How a structured program runs: intake, cohort size, pairing, meeting frequency"}
```

### source (community_sources, event_sources)

Provenance. Every fact in a record should trace back to a source row.

```yaml
source:
  url: {type: url, required: true}
  kind: {type: enum, vocab: source_kind, required: true}
  accessed: {type: date, required: true}
  supports: {type: list<field>, desc: "The field names this source backs up, e.g. [founded, members_claimed]"}
  verified_by: {type: enum, vocab: verified_by, required: true, desc: "curator: Zoe checked it herself. assistant: Claude read the live page. none: taken as stated."}
```

### price_tier (community_price_tiers)

One row per price the community publishes: dues tier, initiation fee, add-on, event ticket or program fee.

```yaml
price_tier:
  name: {type: string, required: true, desc: "Tier or fee name as the community states it"}
  kind: {type: enum, vocab: price_kind, required: true}
  amount: {type: number, required: true}
  currency: {type: enum, vocab: currency, required: true}
  period: {type: enum, vocab: price_period, required: true}
  includes: {type: string, desc: "What this tier adds, in a few words"}
  basis: {type: enum, vocab: fact_basis, required: true}
```

### cost_terms

Refund and cancellation terms, free trial, and whether the community says the cost can be expensed.

```yaml
cost_terms:
  refund: {type: enum, vocab: refund_terms}
  refund_note: {type: string, desc: "Refund or cancellation terms in a few words"}
  free_trial: {type: enum, vocab: free_trial}
  expensable: {type: enum, vocab: expensable}
```

### access

How you get in, whether joining is selective, capacity, waitlist, and stated time to first event or pairing.

```yaml
access:
  join_route: {type: enum, vocab: join_route}
  selective: {type: enum, vocab: selectivity}
  asks_for: {type: string, desc: "What an application asks for"}
  capacity: {type: integer, desc: "Stated cap on places"}
  waitlist: {type: enum, vocab: waitlist_status}
  time_to_first: {type: string, desc: "Stated time from joining to first event, pairing or program"}
```

### offer_schedule

How often an offer runs and how long a session lasts.

```yaml
offer_schedule:
  frequency: {type: enum, vocab: frequency}
  session_length: {type: string, desc: "Stated session length, e.g. '90 minutes', 'half day'"}
```

### program_structure

How a structured program runs, from the program's own public pages.

```yaml
program_structure:
  intake: {type: string, desc: "Intake dates or windows, as stated"}
  cohort_size: {type: integer, desc: "Stated cohort size"}
  pairing: {type: enum, vocab: pairing_method}
  meeting_frequency: {type: enum, vocab: frequency}
```

### events_12m (child table community_events_12m)

Dated events found in the last 12 months, kept separate from claims. Each event includes its date and link.

```yaml
events_12m:
  count: {type: integer, required: true, desc: "Dated events found in the last 12 months"}
  as_of: {type: date, required: true, desc: "When the count was made"}
  coverage: {type: enum, vocab: count_coverage, required: true}
  with_recap: {type: integer, desc: "How many of those have a recap, recording or photos"}
  events: {type: list<object>, object: dated_event, desc: "Each dated event found in the last 12 months, with its link"}
```

```yaml
dated_event:
  date: {type: date, required: true}
  title: {type: string, required: true}
  url: {type: url, required: true}
  recap_url: {type: url, desc: "Recap post, photos or recording, when found"}
  city: {type: string, desc: "City where this event took place, only when the event page, its link or its title states it. Leave out for online events or when unknown."}
```

### event_platform (community_event_platforms)

Where the community posts events and tickets: a Luma or Eventbrite organizer page, or its own events page or calendar. Kept separate from `socials`.

```yaml
event_platform:
  platform: {type: string, required: true, desc: "Platform name as commonly written, e.g. Luma, Eventbrite, Meetup, or own-site for the community's own events page or calendar"}
  url: {type: url, required: true, desc: "Organizer page, events page or calendar"}
```

### next_event

The earliest upcoming dated event published when checked. A snapshot, not kept current by recurring re-checks.

```yaml
next_event:
  date: {type: date, future_ok: true}
  city: {type: string, desc: "City where the event takes place, when stated. Leave out for online events or when unknown."}
  url: {type: url, desc: "Event listing or registration page"}
  title: {type: string, desc: "Event title as published. No names of individual people."}
```

### outcome_claim (community_outcomes)

Results the community publishes about itself. Always a claim, never individual testimonials.

```yaml
outcome_claim:
  claim: {type: string, required: true, desc: "The community's own words or a short paraphrase"}
  kind: {type: enum, vocab: outcome_kind, required: true}
  as_of: {type: date, required: true, desc: "When the claim was published or read"}
  claimed_at: {type: url, required: true}
```

### past_speaker, coach_mentor, city_ambassador, cohort

People a community itself publicly names as speakers, moderators, coaches, mentors or ambassadors, and the cohorts and program intakes it publishes. Added 2026-12-31 as a narrow exception to "No people" (see [[decisions]]). Only past_speakers, coaches_mentors and city_ambassadors may hold a person's name. Never list members. Do not use LinkedIn or Instagram, and do not fill in a missing company, title or date from anywhere else. No email addresses, phone numbers or photos. Copy names, companies and titles as the community lists them. When a list is empty, the community has not published it.

Candidates have no registry ID yet, so their entries leave out `entry_id` until the candidate is filed and gets an ID.

```yaml
past_speaker:
  entry_id: {type: string, required: true, desc: "<community id>-spk-<number>, counting from 001. Never reused."}
  name: {type: string, required: true, desc: "Name as listed"}
  company: {type: string, desc: "Company as listed"}
  title: {type: string, desc: "Job title as listed"}
  role: {type: enum, vocab: past_speaker_role, desc: "speaker or moderator, as the community lists the person. Added 2026-12-31 (Zoe). Left out on entries recorded before then, which are speakers."}
  event_date: {type: date, required_unless: "event_date_as_published is present", desc: "Full date of the past event"}
  event_date_as_published: {type: string, desc: "Partial date copied exactly as published, when it includes a year but is not a full date, e.g. 2025 or Fall 2026. Added 2026-12-31 (Zoe). Leave out when event_date is present. An entry with no year at all is not recorded."}
  event_title: {type: string, desc: "Event title as published"}
  source_url: {type: url, required: true, desc: "The page published by the community itself where the entry was found. No LinkedIn or Instagram addresses."}
  checked_date: {type: date, required: true, desc: "The latest date that page was successfully checked"}
  basis: {type: enum, vocab: people_basis, required: true}
  listing_status: {type: enum, vocab: listing_status, required: true}
  collected_by: {type: string, required: true, desc: "Always gigi"}

coach_mentor:
  entry_id: {type: string, required: true, desc: "<community id>-cm-<number>, counting from 001. Never reused."}
  name: {type: string, required: true, desc: "Name as listed"}
  role: {type: enum, vocab: coach_mentor_role, required: true}
  company: {type: string, desc: "Company as listed"}
  title: {type: string, desc: "Job title as listed"}
  focus: {type: string, desc: "Only what the community lists about that person's coaching or mentoring"}
  source_url: {type: url, required: true, desc: "The page published by the community itself where the entry was found. No LinkedIn or Instagram addresses."}
  checked_date: {type: date, required: true, desc: "The latest date that page was successfully checked"}
  basis: {type: enum, vocab: people_basis, required: true}
  listing_status: {type: enum, vocab: listing_status, required: true}
  collected_by: {type: string, required: true, desc: "Always gigi"}

city_ambassador:
  entry_id: {type: string, required: true, desc: "<community id>-amb-<number>, counting from 001. Never reused."}
  city: {type: string, desc: "City as listed. Since 2026-12-31 (Zoe), at least one of city, region or country is required."}
  region: {type: string, desc: "Region as listed, when the ambassador is listed for a region. Added 2026-12-31 (Zoe)."}
  country: {type: string, desc: "Country as listed, when the ambassador is listed for a country. Added 2026-12-31 (Zoe)."}
  name: {type: string, required: true, desc: "Name exactly as listed"}
  active_as_of: {type: date, required: true, desc: "The latest date the community's own page confirmed this person is an ambassador for that place"}
  source_url: {type: url, required: true, desc: "The page published by the community itself where the entry was found. No LinkedIn or Instagram addresses."}
  checked_date: {type: date, required: true, desc: "The latest date that page was successfully checked"}
  basis: {type: enum, vocab: people_basis, required: true}
  listing_status: {type: enum, vocab: listing_status, required: true}
  collected_by: {type: string, required: true, desc: "Always gigi"}
```

One entry per speaker or moderator per past event, one entry per coach or mentor on the public list, and one entry per ambassador per place. `basis: unverified` entries stay internal. If a page cannot be reached, keep the previous entries with their last `checked_date`. If a person is no longer listed after a successful check of the same complete list, set `listing_status: no_longer_listed`. If the community or the person asks for a name to be removed, set `listing_status: suppressed` and delete the personal details.

cohort:

```yaml
cohort:
  entry_id: {type: string, required: true, desc: "<community id>-coh-<number>, counting from 001. Never reused."}
  name: {type: string, required: true, desc: "Name as published"}
  kind: {type: enum, vocab: cohort_kind, required: true}
  city: {type: string, desc: "City, if the community limits it to one"}
  opens_date: {type: date, desc: "When applications or registration open"}
  closes_date: {type: date, desc: "When they close"}
  starts_date: {type: date, desc: "When the cohort or program starts"}
  dates_note: {type: string, desc: "Dates or timing as published when exact dates are unavailable. At least one of opens_date, closes_date, starts_date or dates_note must be present."}
  cycle_status: {type: enum, vocab: cycle_status, required: true}
  source_url: {type: url, required: true, desc: "The page published by the community itself where the entry was found. No LinkedIn or Instagram addresses."}
  checked_date: {type: date, required: true, desc: "The latest date that page was successfully checked"}
  basis: {type: enum, vocab: people_basis, required: true}
  listing_status: {type: enum, vocab: listing_status, required: true}
  collected_by: {type: string, required: true, desc: "Always gigi"}
```

One entry per cohort or program intake. If only part of a date is published, such as "Spring 2027", save the wording in dates_note and leave the exact date empty. Do not invent a date or infer an opening day.

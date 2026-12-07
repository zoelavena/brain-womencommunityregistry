---
type: doc
---

# Schema

This is the contract between the registry today (markdown files in Obsidian) and the registry later (a database). Every record's frontmatter follows it, and `scripts/registry.py validate` enforces it. The ```yaml blocks below are read by that script, so **editing this page changes the rules**.

When the registry moves to a database, each table here becomes a table there, each field becomes a column, and each `list<object>` becomes a child table keyed by its parent's ID. `python3 scripts/registry.py export` already writes them that way (`exports/*.jsonl`).

Categorical values come from [[vocabulary]]. Add a value there before using it in a record.

## Ground rules

- **IDs never change and are never reused.** `com-0001`, `evt-0001`, `rev-0001`. Get the next one with `python3 scripts/registry.py next-id com`. A rename changes `name` and the slug in the file name, never the `id`.
- **File name** is `<id>-<slug>.md`, for example `com-0007-chic-geek.md`. The slug is lowercase kebab-case and may change on a rename. Obsidian updates the links.
- **Never delete a record.** A community that folds becomes `status: dead`. A duplicate gets `merged_into` the record that keeps going. Both stay, so links and history don't break.
- **Events and reviews link back two ways that must agree:** `community_id` (the database key) and `community` (the Obsidian link, so backlinks work). The validator checks they point at the same record.
- **No people.** There is no field for a person's name, handle, email or photo, on purpose. Communities are recorded, individuals aren't.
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

  # Who it's for
  who_can_join: {type: enum, vocab: who_can_join, required: true}
  career_stages: {type: list<enum>, vocab: career_stage, desc: "Leave empty if it's for every stage"}
  audience_focus: {type: list<enum>, vocab: audience_focus, desc: "Only when the community itself says it centres this group"}
  sectors: {type: list<enum>, vocab: sector, required: true, min: 1}
  focus_areas: {type: list<enum>, vocab: focus_area, required: true, min: 1}

  # Size and reach, as the community claims it
  members_claimed: {type: integer, desc: "Member count the community claims. A claim, not a fact: back it with a source."}
  members_claimed_as_of: {type: date, desc: "When that claim was published or read"}
  chapters_count: {type: integer}

  # How to reach them (the organization's own channels, never a person's)
  join_url: {type: url}
  contact_url: {type: url, desc: "Contact page or general inbox page. No personal emails."}
  newsletter_url: {type: url}
  socials: {type: list<url>, desc: "Official public social accounts"}

  # What you get: promised vs delivered
  offers: {type: list<object>, object: offer, desc: "One row per thing they promise. Child table community_offers."}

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

---
type: doc
---

# The registry

Every community, what they promise, what they deliver, and how fresh it is. The tables are live in Obsidian with the Dataview plugin. On GitHub, browse the folders: [communities](communities/), [events](events/), [reviews](reviews/).

## Communities

```dataview
TABLE WITHOUT ID file.link AS "Community", regions AS "Region", format AS "Format", cost_model AS "Cost", status AS "Status", last_verified AS "Verified"
FROM "registry/communities"
WHERE type = "community" AND !merged_into
SORT name ASC
```

## Coming up

```dataview
TABLE WITHOUT ID file.link AS "Event", start AS "Date", community AS "Community", event_type AS "Type", format AS "Format"
FROM "registry/events"
WHERE status = "upcoming" AND date(start) >= date(today)
SORT start ASC
```

## Promised but not delivered

```dataview
TABLE WITHOUT ID file.link AS "Community", o.type AS "Offer", o.claim AS "They say", o.delivered AS "Found", o.note AS "Details"
FROM "registry/communities"
FLATTEN offers AS o
WHERE o.delivered = "partial" OR o.delivered = "not-found" OR o.delivered = "broken"
SORT file.name ASC
```

## Due for a re-check

```dataview
TABLE WITHOUT ID file.link AS "Community", status AS "Status", last_verified AS "Last verified"
FROM "registry/communities"
WHERE status = "unverified" OR !last_verified OR date(last_verified) < date(today) - dur(180 days)
SORT last_verified ASC
```

## Latest reviews

```dataview
TABLE WITHOUT ID file.link AS "Review", community AS "Community", posted AS "Posted", sentiment AS "Vibe", summary AS "What they said"
FROM "registry/reviews"
SORT posted DESC
LIMIT 20
```

## Closed or dormant

Dead records stay in the table above. Each one should also have a story in [[stories]] about what happened and what the brain can learn.

```dataview
TABLE WITHOUT ID file.link AS "Community", regions AS "Region", last_verified AS "Verified"
FROM "registry/communities"
WHERE type = "community" AND status = "dead"
SORT name ASC
```

See also: [[candidates]], [[patterns]], [[gaps]], [[delivers-vs-looks-good]], [[digests]], [[what-shes-learning]], [[stories]], [[campus]].

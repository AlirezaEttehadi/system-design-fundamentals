---
layout: section
---

<div class="kicker">06</div>

# Invalidation

The copy is easy. Keeping it honest is not.

<!--
Phil Karlton's line is optional here if the room will enjoy it: there are only two hard things in computer science...

Stay grounded in the doc: the original data can change while the cached copy stays the same.
-->

---

<div class="kicker">Source of truth</div>

# A cached value is only a copy

The database, object store, or another service still holds the real data.

<div class="panel mt-6">
  <span class="gold">Cache invalidation</span> removes or updates stale copies so users do not keep receiving outdated results.
</div>

<div class="mt-6 muted">Perfect freshness is rarely the goal. Most systems choose <span class="teal">bounded staleness</span> — how old a value is allowed to be.</div>

<!--
Make "source of truth" a term of art. Then bounded staleness: product description vs inventory vs payment state are different answers.
-->

---

<div class="kicker">Three moves</div>

# When the source changes, you can

1. **Expire** it after a fixed time, with a TTL
2. **Delete** it, so the next read reloads
3. **Update** it with the new value

<!--
Everything else in this section is a variation of these three.
-->

---

<div class="kicker">Why it is hard</div>

# The sentence is simple. The system is not.

<div class="grid-2 mt-6">
<div class="panel">Two separate operations</div>
<div class="panel">Concurrent requests</div>
<div class="panel">Many copies</div>
<div class="panel">Many layers</div>
</div>

<!--
Expand each:

1. Database write and cache delete are not one transaction.
2. A reader can refill the cache with the old value while a writer is in flight.
3. In-process, Redis, CDN, browser — all can be stale independently.
4. Invalidating one layer is not invalidating all of them.
-->

---
layout: two-cols
---

<div class="kicker">TTL invalidation</div>

# The simplest strategy

Give stale data a maximum lifetime.

Choose the TTL per data type.

::right::

<div class="panel panel-gold mb-3">
  <div class="font-semibold">Short</div>
  Less stale time. More misses. More database traffic.
</div>
<div class="panel panel-teal">
  <div class="font-semibold">Long</div>
  Higher hit ratio. Lower load. Stale values live longer.
</div>

<!--
TTL is eventual freshness. It is also the safety net later, when explicit deletes fail.
-->

---

<div class="kicker">Explicit invalidation</div>

# React when the data actually changes

Common with Cache-Aside: do not patch the cached copy.

Remove it. Let the next read rebuild it.

<div class="panel mt-6">Deletion is simpler than keeping two copies synchronized exactly.</div>

<!--
This pairs with the stale price story. They should feel the through-line.
-->

---
layout: two-cols
---

<div class="kicker">Update vs delete</div>

# Delete is usually safer

Updating means you must reconstruct the exact cached shape, for every key that embeds this data.

::right::

<div class="kicker">Order of operations</div>

# Database first, then delete

Updating the database, then deleting the cache, is safer than deleting first.

A failed delete still needs a TTL so the stale copy cannot live forever.

<!--
If you delete the cache first, a reader can reload the old database value, then you write the new one — and the cache is stale again.

If you write the database first, then delete, a concurrent reader might still sneak an old copy in. TTL covers the remaining window.
-->

---

<div class="kicker">Related data</div>

# One write, many keys

A product update may touch:

- `product:123`
- a category listing
- search snippets
- a recommendation card

<div class="panel mt-6">Keep the map from each write to every affected cache key in one place in code, next to the write.</div>

<!--
This is where invalidation gets messy in real codebases: the write is in one service, the keys are invented in four others.

A single function that knows "when product X changes, delete these keys" is boring and invaluable.
-->

---

<div class="kicker">Key versioning</div>

# Do not delete everything. Change the name.

Instead of scanning and deleting old keys, change the version used to build new ones.

<div class="panel mt-6">
  <code>product:v3:123</code> &nbsp;← reads move here. Old <code>v2</code> keys rot.
</div>

<div class="mt-6 muted">Useful for invalidating a large group, or deploying a new cache format, without carefully deleting every existing key.</div>

<!--
Memory will still hold the old keys until eviction or TTL. That is fine if you planned for it.

This is also how you survive a bad cached schema after a deploy.
-->

---

<div class="kicker">Events</div>

# Spread invalidation across services

Product service updates product 123, then publishes "product 123 changed".

- Search drops cached results
- Recommendations drop product metadata
- An API layer clears its response cache

<div class="grid-3 mt-6 tiny">
<div class="panel panel-rose"><b>Lost</b><br>Durable broker + TTL safety net</div>
<div class="panel"><b>Duplicate</b><br>Deletes are safe to run twice</div>
<div class="panel panel-gold"><b>Out of order</b><br>Prefer "delete 123" over sending the new value</div>
</div>

<!--
If an event must carry a value, include an increasing version and ignore older ones.

Event-driven invalidation is how microservices stay loosely coupled. It is not free.
-->

---
layout: quote
---

# Stale data is sometimes acceptable

A profile image that is thirty seconds old is usually fine.

A payment that is thirty seconds old is not.

<!--
Give them permission to be pragmatic. Invalidation effort should match user harm.
-->

---

<div class="kicker">Invalidation summary</div>

# Keep copies from lying for too long

- **TTL** — simplest cap on staleness, chosen per data type
- **Explicit delete** after the database update, with TTL as a safety net
- **Related keys** mapped next to the write
- **Key versioning** to abandon old groups
- **Events** to fan out — delayed, duplicated, or lost unless you design for that
- **Every layer** needs its own freshness policy: process, Redis, CDN, browser

<!--
End with layers. It connects back to the beginning of the talk and forward to CDN.
-->

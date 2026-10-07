---
layout: section
---

<div class="kicker">08</div>

# Cache stampede

The herd, the miss, and the database on fire.

<!--
A cache protects a database by handling repeated reads from memory. When a popular value disappears, that protection can invert.
-->

---
layout: statement
---

# The danger is not one miss.<br>It is many misses for the same hot key, all racing to rebuild it.

<!--
Also called the thundering herd.

The miss opens a short rebuild window. Every request in that window may do the same expensive work.
-->

---

<div class="kicker">What it is</div>

# One key, many rebuilds

```mermaid {scale: 0.7}
sequenceDiagram
  participant Users
  participant Cache
  participant DB
  Users->>Cache: GET hot-key
  Cache-->>Users: miss
  Users->>DB: rebuild
  Users->>DB: rebuild
  Users->>DB: rebuild
  Note over DB: Same query, over and over
```

<!--
Draw this with your hands if the diagram is small: one expiry, a thousand identical queries.

The system still has the same user traffic. The backend suddenly does not.
-->

---

<div class="kicker">Why stampedes happen</div>

# A hot key disappears, and nobody owns the rebuild

<div class="grid-2 mt-5">
<div class="panel"><b>TTL expiration</b><br><span class="tiny muted">The most common trigger.</span></div>
<div class="panel"><b>Explicit invalidation</b><br><span class="tiny muted">Delete-on-write opens the same window.</span></div>
<div class="panel"><b>Cold cache</b><br><span class="tiny muted">Deploy, restart, reshuffle, flush.</span></div>
<div class="panel"><b>Hot key failure</b><br><span class="tiny muted">The node holding that key is slow or down. The key did not even expire.</span></div>
</div>

<div class="panel panel-rose mt-4">Synchronized expiration: the same TTL, applied at the same moment, becomes a scheduled outage. Jitter spreads it out.</div>

<!--
Count these off. People remember "TTL" and forget that their own delete-on-write and their own deploys cause the same shape.
-->

---

<div class="kicker">Why it hurts</div>

# Same users. Much more work.

Symptoms you will see together:

- Database QPS rises without a matching traffic increase
- Connection pools fill
- Latency jumps
- Clients retry and add more traffic
- Cache refill slows down, or fails entirely

<div class="mt-6 gold">The fix is to control rebuild work.</div>

<!--
This is a diagnosis slide. If QPS on the origin moves and edge traffic does not, look for a stampede before you scale the database blindly.
-->

---

<div class="kicker">Strategy 1 & 2</div>

# Lock, or share the in-flight rebuild

<div class="grid-2 mt-6">
<div class="panel panel-gold">
  <div class="font-semibold">Per-key locking</div>
  <p class="tiny muted mt-2">The first miss takes a lock. It rebuilds. Everyone else waits, retries, or serves a fallback.</p>
</div>
<div class="panel panel-teal">
  <div class="font-semibold">Request coalescing</div>
  <p class="tiny muted mt-2">Single-flight: many callers share one rebuild that is already running.</p>
</div>
</div>

<!--
Locking and coalescing are cousins. Coalescing is often cleaner in process. Distributed locks are what you need across many app servers.

Fallback matters: waiting forever is just another outage.
-->

---

<div class="kicker">Strategy 3</div>

# Stale-while-revalidate

Keep serving a recently expired value while one background refresh updates the cache.

<div class="grid-2 mt-6">
<div class="panel">
  <div class="gold">Fresh TTL</div>
  Serve the cached value normally.
</div>
<div class="panel">
  <div class="teal">Stale TTL</div>
  Serve the old value while refreshing in the background.
</div>
</div>

<div class="mt-6 muted">Use this where brief staleness is acceptable. It turns a stampede into a slightly old answer.</div>

<!--
This is one of the highest-leverage patterns in the whole talk.

HTTP already has stale-while-revalidate. The same idea applies to Redis if you store an expiry you honor in application code.
-->

---

<div class="kicker">Strategy 4 & 5 & 6</div>

# Refresh before the cliff

<div class="panel mb-3">
  <b>Early refresh</b> — scheduled jobs for known hot keys, or probabilistic refresh as expiry approaches.
</div>
<div class="panel mb-3">
  <b>TTL jitter</b> — a small random offset so many keys do not die in the same second.
</div>
<div class="panel">
  <b>Background refresh</b> — do not wait for users to discover that a famous key is gone.
</div>

<!--
Probabilistic early refresh is elegant: as remaining TTL shrinks, a request has a rising chance to refresh, so one of them does it before the expiry cliff.
-->

---
layout: statement
---

# Layer two or three of these.<br>Coalesce the hot keys. Jitter the rest.

<!--
Real deployments do not pick one strategy. A common setup is coalescing or locking for hot keys, plus jitter so many keys do not expire together.
-->

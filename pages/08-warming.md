---
layout: section
---

<div class="kicker">09</div>

# Cache warming

Do not let the first users of a new deploy be your load test.

<!--
Caching works when the data is already close. The risky moment is the first few minutes after a deploy, restart, scale-out, or large delete.
-->

---

<div class="kicker">The cold cache problem</div>

# Healthy app. Empty memory.

Requests that usually return from RAM fall through to the database.

<div class="panel mt-6">
  <span class="gold">Cache warming</span> loads important data before full production traffic depends on it.
</div>

<div class="mt-6 muted">Warming is not "load the entire database". That is wasteful and sometimes dangerous. Warm the small set that protects the hottest paths.</div>

<!--
A cache can be running correctly and still be cold: empty, partly empty, or empty for this application version.
-->

---

<div class="kicker">How a cache goes cold</div>

# The system is up. The answers are not.

<div class="grid-2 mt-6">
<div class="panel">New application instances</div>
<div class="panel">Cache restart or replacement</div>
<div class="panel">New cache key version</div>
<div class="panel">Large cache delete</div>
</div>
<div class="panel panel-rose mt-4">Many keys expiring together — the stampede's quieter cousin</div>

<!--
Key versioning, which we praised for invalidation, is a cold-cache event. Mention that so they do not ship v4 without a warm plan.
-->

---

<div class="kicker">When to bother</div>

# Warming is not free

It adds deployment steps, extra code, and another path that can fail.

Use it when a cold cache is likely to hurt users or overload a database or service.

<!--
If the miss path is cheap, skip it. If the miss path is a five-way join on the homepage, do not skip it.
-->

---

<div class="kicker">How to warm</div>

# Five ways to fill the cache on purpose

<div class="panel mb-2"><b>1. Pre-deployment</b> — load known hot keys before the new version takes traffic.</div>
<div class="panel mb-2"><b>2. Instance startup</b> — for process-local caches, warm before the instance is marked ready.</div>
<div class="panel mb-2"><b>3. Gradual traffic shift</b> — increase share while watching cache and database metrics.</div>
<div class="panel mb-2"><b>4. Shadow traffic</b> — copy production reads to the new version. Users still get the old path's response.</div>
<div class="panel"><b>5. Lazy warming + coalescing</b> — allow misses, but collapse them so one rebuild serves many waiters.</div>

<!--
Walk 1–3 as the default playbook. Shadow traffic is the grown-up version when you cannot list hot keys.

Strategy 5 is also called request collapsing or single-flight. It does not remove the first miss. It prevents hundreds of identical misses from becoming hundreds of identical queries.
-->

---
layout: two-cols
---

<div class="kicker">The through-line</div>

# Every cache trick is a trade

| You want | You pay |
| --- | --- |
| Latency | Staleness |
| Hit ratio | Memory, complexity |
| Fast writes | Durability risk |
| Simple TTLs | Stampedes |
| Freshness | Invalidation bugs |

::right::

<div class="panel h-full flex flex-col justify-center">
  <p class="text-2xl font-semibold leading-snug">Decide the bound on staleness first.</p>
  <p class="muted mt-4">Then pick the layer, the key, the TTL, the write path, and the rebuild control to match.</p>
</div>

<!--
This is the closing argument. Caching is not a checkbox. It is a set of explicit trade-offs.

Invite one question from the room: "What is the hottest key in your system, and who rebuilds it?"
-->

---

<div class="kicker">Takeaways</div>

# If you remember six things

1. Size the origin for **misses**, not for total traffic
2. Cache what is **expensive and reused**, with keys that match the answer
3. Combine **one read strategy** with **one write strategy**
4. Expiration is freshness. Eviction is memory. Start with **LRU + TTL jitter**
5. Invalidate with **database-then-delete**, and keep TTL as a safety net
6. Control rebuilds: **coalesce, stale-while-revalidate, warm before the crowd**

<!--
Read these slowly. They are the deck in six lines.

Leave the last minute for questions.
-->

---
layout: end
---

# Questions?

<div class="mt-6 muted">Hits, misses, and the hard parts.</div>

<!--
Stay on this slide. Repeat a question before answering. If time is short, take stampede and invalidation questions first — those are the ones that page people at night.
-->

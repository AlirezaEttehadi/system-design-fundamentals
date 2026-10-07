---
layout: statement
---

# Reading from a database takes time.<br>Under traffic, that cost compounds.

<!--
This is the whole reason caches exist. Every extra round trip, every disk read, every join is cheap once and expensive a million times.

Do not rush. Let the room feel the problem before you show the solution.
-->

---
layout: two-cols
---

<div class="kicker">What it is</div>

# A cache is a fast storage layer

It keeps copies of frequently used data.

When the application needs that data again, it reads from the cache instead of going all the way back to a slower system.

::right::

<div class="panel h-full flex flex-col justify-center">
  <div class="text-sm muted mb-4">The contract</div>
  <div class="text-2xl font-semibold leading-snug">
    Same answer.<br>
    Faster path.<br>
    <span class="gold">Not the source of truth.</span>
  </div>
</div>

<!--
Emphasize that a cache is a copy. The database, object store, or another service still holds the real data.

That distinction becomes the entire second half of the talk: invalidation, stampedes, and staleness.
-->

---
layout: section
---

<div class="kicker">01</div>

# Hits and misses

<!--
Section beat. "At its core, caching is simply storing data in a faster location so you can reuse it later."
-->

---

<div class="kicker">The two outcomes</div>

# Every lookup is one of two things

<div class="grid-2 mt-8">
<div class="panel panel-teal">
  <div class="text-sm teal tracking-widest uppercase mb-2">Cache hit</div>
  <div class="text-xl font-semibold">The data is already there.</div>
  <p class="mt-3 muted">Return it immediately. Do not touch the database.</p>
</div>
<div class="panel panel-rose">
  <div class="text-sm rose tracking-widest uppercase mb-2">Cache miss</div>
  <div class="text-xl font-semibold">The data is not there.</div>
  <p class="mt-3 muted">Fetch from the database, store it, then return it.</p>
</div>
</div>

<!--
Walk this slowly. Hit = we saved work. Miss = we paid the slow path and hopefully paid it only once.
-->

---

<div class="kicker">The flow</div>

# Check cache first

```mermaid {scale: 0.72}
flowchart LR
  A[Request] --> B{In cache?}
  B -->|Hit| C[Return copy]
  B -->|Miss| D[Read database]
  D --> E[Store in cache]
  E --> F[Return value]
```

<!--
This is the mental model for the whole talk. Later strategies only change who does this work, and when writes update the copy.
-->

---
layout: two-cols-header
---

<div class="kicker">Why we bother</div>

# Three benefits, one goal: performance

::left::

<div class="panel mb-3 panel-gold">
  <div class="font-semibold">Lower latency</div>
  <div class="tiny muted mt-1">Reads come from fast storage, often memory, instead of a database or another service.</div>
</div>
<div class="panel mb-3 panel-teal">
  <div class="font-semibold">Reduced load</div>
  <div class="tiny muted mt-1">Fewer requests reach the database or downstream services.</div>
</div>
<div class="panel panel-gold">
  <div class="font-semibold">Higher throughput</div>
  <div class="tiny muted mt-1">The same infrastructure can handle much more traffic.</div>
</div>

::right::

<div class="panel h-full flex flex-col justify-center">
  <div class="text-5xl font-serif gold leading-none">fast</div>
  <p class="mt-6 muted">Caching does not make the database smarter. It makes the popular path cheaper.</p>
</div>

<!--
Name the three benefits out loud: latency, load, throughput. They are related but not the same.

A cache that is fast but barely used is a latency win for a few users. A cache with a high hit ratio is a capacity win for the whole system.
-->

---
layout: fact
---

# Hit ratio

<div class="big-formula mt-4">
hits / total cache requests
</div>

<div class="mt-6 text-xl muted">
The higher it is, the more work the cache is saving.
</div>

<!--
This is the metric they should remember. Cache Hit Ratio = Cache Hits / Total Cache Requests.

Then the punchline on the next slide: size the database for the misses.
-->

---
layout: statement
---

# Size the database for the misses,<br>not for the total traffic.

<!--
Even a relatively small miss rate can create significant load at scale.

Example you can use: 1 million QPS with a 95% hit ratio still sends 50,000 QPS at the database. That is the number that matters for capacity.
-->

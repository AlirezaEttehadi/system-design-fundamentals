---
layout: section
---

<div class="kicker">02</div>

# Caching lives in layers

<!--
Caches are not one box. They sit at several distances from the user, from the browser all the way down to the database buffer pool.
-->

---

<div class="kicker">The stack</div>

# Closer to the user is faster — and more local

<div class="grid-5 mt-6">
  <Layer name="Browser" where="Client">Images, JS, CSS, even API responses. Closest cache to the user.</Layer>
  <Layer name="CDN" where="Edge">Shared copies near users worldwide. Best for content many people can share.</Layer>
  <Layer name="App memory" where="Process">Extremely fast. Each instance has its own copy.</Layer>
  <Layer name="Redis / Memcached" where="Shared">Network hop, but every server sees the same data.</Layer>
  <Layer name="Database" where="Origin">Hot pages stay in memory instead of hitting disk.</Layer>
</div>

<!--
Walk left to right: browser, CDN, application memory, distributed cache, database cache.

Point out the trade-off that repeats at every layer: locality versus sharing.
-->

---
layout: two-cols
---

<div class="kicker">Browser</div>

# The closest cache

Your browser can cache images, JavaScript, CSS, and even API responses.

Behavior is controlled through HTTP headers like `Cache-Control` and `ETag`.

::right::

<div class="panel h-full">
  <div class="kicker mb-4">CDN</div>
  <div class="text-2xl font-semibold leading-snug">Content from a nearby edge, not from Virginia if the user is in Sydney.</div>
  <p class="mt-4 muted">Best for static content, media, public pages, and anything many users can share.</p>
</div>

<!--
Distance matters even when the origin is fast. A CDN is the first shared cache most products already have, whether they designed for it or not.
-->

---
layout: two-cols
---

<div class="kicker">Application cache</div>

# Fast because it is already in the process

Keep frequently accessed data in memory on the application server.

The trade-off: each instance has its own local cache. That duplicates memory and can produce different answers on different instances.

::right::

<div class="kicker">Distributed cache</div>

# One shared copy

Multiple servers share Redis or Memcached.

Lookups are slower than local memory because they cross the network. In return, every server sees the same cached data, and the cache can hold much more of it.

<!--
If they only remember one thing from this slide: in-process is fastest and least consistent. Redis is slower and shared.
-->

---

<div class="kicker">Database cache</div>

# The origin has a cache too

<div class="panel mt-6 max-w-190">
  Repeated reads of the same pages are served from memory on the database server instead of from disk.
</div>

<div class="mt-8 muted">
A miss at every layer above still might hit RAM in Postgres or MySQL. Disk is the last resort, not the default.
</div>

<!--
Useful reminder so people do not talk as if "the database" always means "disk". Buffer pools are caches. They just are not under application control in the same way.
-->

---
layout: section
---

<div class="kicker">03</div>

# What belongs in a cache

<!--
Before strategies and eviction, decide whether caching is even the right move.
-->

---

<div class="kicker">Good candidates</div>

# Cache what is expensive and reused

<div class="grid-3 mt-6">
<div class="panel">Product details</div>
<div class="panel">Expensive queries</div>
<div class="panel">API responses</div>
<div class="panel">Configuration</div>
<div class="panel">User sessions</div>
<div class="panel">Heavy computations</div>
</div>

<div class="mt-8 muted">The more frequently a value is reused, the more useful caching becomes.</div>

<!--
Give a concrete example: a product page requested thousands of times a minute is a great cache. A unique report for one admin, computed once, is not.
-->

---

<div class="kicker">Before you add a cache</div>

# Ask four questions

1. How expensive is this data to retrieve?
2. How often is it requested?
3. How frequently does it change?
4. How much staleness can the application tolerate?

<!--
Read these as a checklist. If it is cheap, rare, rapidly changing, and cannot be stale — skip the cache.

Question 4 is the one teams skip, and it is the one that later becomes invalidation.
-->

---
layout: two-cols
---

<div class="kicker">Keys</div>

# Every value needs an identifier

Too **broad**: different requests accidentally share the same data.

Too **specific**: you store many duplicate entries and the hit ratio collapses.

::right::

<div class="panel h-full">
  <div class="text-sm muted mb-3">A useful shape</div>
  <pre class="text-sm leading-relaxed">product:v2:123
user:42:profile
feed:home:region=eu</pre>
  <p class="tiny muted mt-4">Include what changes the answer. Leave out what does not.</p>
</div>

<!--
Keys are a product decision disguised as a string.

If the key ignores locale, a French user gets English copy. If the key includes a timestamp, nothing ever hits.

Version prefixes help later with key versioning.
-->

---
layout: two-cols
---

<div class="kicker">TTL</div>

# Cached values should not live forever

TTL — Time To Live — is how long an entry stays valid before it expires.

::right::

<div class="panel panel-gold mb-3">
  <div class="font-semibold">Short TTL</div>
  <div class="tiny muted mt-1">Fresher data. More misses. More backend traffic.</div>
</div>
<div class="panel panel-teal">
  <div class="font-semibold">Long TTL</div>
  <div class="tiny muted mt-1">Higher hit ratio. Lower load. More stale reads.</div>
</div>

<!--
TTL is a freshness knob, not a memory strategy. We will come back to jitter, eviction, and TTL as a safety net.

Invite the room: "What is an acceptable age for a product price vs a profile photo?"
-->

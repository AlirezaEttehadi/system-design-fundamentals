---
layout: section
---

<div class="kicker">04</div>

# Caching strategies

Cache-Aside · Read-Through · Write-Through · Write-Behind · Write-Around

<!--
The names sound like a catalog. The real question underneath is: who moves data between cache and database, and when?
-->

---

<div class="kicker">Why so many?</div>

# Reads and writes ask different questions

<div class="grid-2 mt-6">
<div class="panel">
  <div class="gold mb-2">On read</div>
  <p>Does the application check the cache itself?</p>
  <p class="mt-2">Or does the cache fetch missing data from the database?</p>
</div>
<div class="panel">
  <div class="gold mb-2">On write</div>
  <p>Database first?</p>
  <p class="mt-2">Cache and database together?</p>
  <p class="mt-2">Cache now, database later?</p>
</div>
</div>

<div class="mt-8 muted">Pick for read performance, write performance, consistency, simplicity, or durability. You rarely get all five.</div>

<!--
Do not dump all five strategies at once. Frame the decision, then walk one strategy at a time.
-->

---

<div class="kicker">Cache-Aside · Lazy Loading</div>

# The application owns the cache

<div class="grid-2 mt-6">
<div class="panel panel-teal">
  <div class="font-semibold">Hit</div>
  <p class="tiny muted mt-1">Product 123 is in the cache. Return it immediately.</p>
</div>
<div class="panel panel-rose">
  <div class="font-semibold">Miss</div>
  <p class="tiny muted mt-1">Query the database, store the product, then return it.</p>
</div>
</div>

<div class="mt-6 muted">Reads are straightforward: check cache, fall back, populate.</div>

<!--
This is the strategy most teams already have, even if they never named it.

Walk product 123 as a story. It makes the later write problem concrete.
-->

---

<div class="kicker">Cache-Aside writes</div>

# The stale price problem

Product 123 is cached. Someone changes the price in the database.

If you update only the database, the cache still has the old price.

<div class="panel panel-gold mt-6">
  Common fix: update the database, then <span class="gold">delete</span> the cache entry.
  The next read misses, loads the latest value, and repopulates.
</div>

<!--
This is the most important operational detail of Cache-Aside.

Updating the cache in place looks tempting. Deleting is usually safer because you do not have to reconstruct the exact cached shape.

We will return to "database first, then delete" in invalidation.
-->

---
layout: two-cols
---

<div class="kicker">Cache-Aside</div>

# Why teams like it

- Only requested data gets cached
- The cache is optional
- Works with any key-value store

::right::

<div class="kicker">The bill</div>

# What you pay

- The first request is slower
- Stale data is possible
- More caching logic lives in the application

<div class="panel mt-6 tiny">Best for read-heavy work the team can own: catalogs, profiles, config.</div>

<!--
Optional cache is a feature: if Redis is down, you can still read the database. That is not true of every strategy.
-->

---

<div class="kicker">Read-Through</div>

# The cache loads the miss for you

The application talks to the cache as if the cache were the data access layer.

- If product 123 is cached, the cache returns it
- If it is missing, the cache reads the database, stores it, and returns it

<div class="mt-6 muted">The application does not implement miss logic. It just asks for the data.</div>

<!--
From the outside it looks like Cache-Aside. The difference is responsibility.

Useful when many services share the same read pattern and you want one loading path.
-->

---
layout: two-cols
---

<div class="kicker">The real difference</div>

# Who handles the miss?

<div class="panel mt-6">
  <div class="text-2xl font-semibold">Cache-Aside</div>
  <p class="muted mt-2">The application notices the miss and loads the database.</p>
</div>

::right::

<div class="panel mt-6 panel-teal">
  <div class="text-2xl font-semibold">Read-Through</div>
  <p class="muted mt-2">The cache notices the miss and loads the database.</p>
</div>

<!--
Read-Through makes application code cleaner. It requires a cache or abstraction that knows how to load from the source.

Do not oversell it as "automatically consistent". Writes are a separate decision.
-->

---

<div class="kicker">Write-Through</div>

# Every write goes through the cache

1. Application writes the new price to the cache
2. The cache writes that value to the database in the same operation
3. Success only after the database is updated

<div class="grid-2 mt-6">
<div class="panel panel-teal">Cache and database stay closely synchronized. The next read already has the new value.</div>
<div class="panel panel-rose">Every write still waits on the database. All writers must use the same cache path.</div>
</div>

<!--
Write-Through is for "we write it, then we immediately read it".

Slower writes are the price of fewer stale reads. If any writer bypasses the cache, the promise breaks.
-->

---

<div class="kicker">Write-Behind · Write-Back</div>

# Acknowledge the cache. Persist later.

The application writes to the cache first. The cache replies quickly. The database update happens asynchronously.

<div class="grid-2 mt-6">
<div class="panel">
  <div class="gold mb-1">Win</div>
  Write throughput. The app is not waiting on the database every time.
</div>
<div class="panel panel-rose">
  <div class="rose mb-1">Cost</div>
  Durability and a consistency delay. Direct database readers see old data until flush.
</div>
</div>

<!--
Say this clearly: if the cache node dies before flush, an acknowledged write can vanish.

Anything that reads the database directly — reports, analytics, another service — is looking at the past.
-->

---
layout: statement
---

# Not for payments, audit logs, orders,<br>or any write you cannot afford to lose.

<!--
This is the "do not get clever" slide. Write-Behind is a narrow tool for high-volume, low-risk paths — not a default.
-->

---

<div class="kicker">Write-Around</div>

# Write the database. Leave the cache alone.

A new product goes straight to the database. It enters the cache only if someone later reads it.

<div class="panel mt-6">
  The cache does not fill with values merely because they were written.
  Only values that are actually read take up space.
</div>

<div class="mt-6 muted">The later read path is usually Cache-Aside.</div>

<!--
Write-Through: we wrote it, so we will probably read it — put it in the cache.

Write-Around: do not spend cache memory yet. Wait until somebody actually reads it.

Large write sets that are rarely read are the classic Write-Around case.
-->

---
layout: two-cols
---

<div class="kicker">Write-Through vs Write-Around</div>

# Two opposite bets

<div class="panel panel-gold mt-6">
  <div class="font-semibold">Write-Through</div>
  If we write it, cache it, because we expect a read.
</div>

::right::

<div class="panel panel-teal mt-6">
  <div class="font-semibold">Write-Around</div>
  Do not waste cache space yet. Wait until somebody reads it.
</div>

<!--
This comparison is the clean takeaway. Pause here. Let people map it to their own write patterns.
-->

---

<div class="kicker">In practice</div>

# You combine a read strategy with a write strategy

A system picks **one of each**.

<div class="panel mt-6">
  <span class="gold">Most common:</span> Cache-Aside reads + database update + invalidate the key.
</div>
<div class="panel mt-4">
  <span class="teal">Cache as the interface:</span> Read-Through + Write-Through.
</div>
<div class="panel mt-4">
  <span class="rose">Narrow and hot:</span> Write-Behind on a high-volume, low-risk path — not the whole system.
</div>

<!--
Push back on "we use Redis" as an architecture. Ask: what happens on miss, and what happens on write?
-->

---

<div class="kicker">Strategy summary</div>

# Who moves the data, and when?

| Strategy | What happens |
| --- | --- |
| **Cache-Aside** | App loads data only when it needs it |
| **Read-Through** | Cache handles missing reads |
| **Write-Through** | Cache and database update together |
| **Write-Behind** | Cache first, database later |
| **Write-Around** | Writes skip the cache; reads may fill it |

<!--
This is a recap slide. Do not re-explain. Point at the table and move.
-->

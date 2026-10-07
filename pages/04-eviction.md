---
layout: section
---

<div class="kicker">05</div>

# Eviction

When the cache is full, something has to leave.

<!--
Caches have limited memory. Even if every cached value is useful, eventually you run out of room.
-->

---

<div class="kicker">A full cache</div>

# Two options, then a policy

A new object needs space. You can:

1. Reject the new object and leave the cache unchanged
2. Remove an existing entry and use that space

<div class="mt-8 muted">An eviction policy decides which existing entry loses.</div>

<!--
Most production caches choose option 2. The interesting part is which victim they pick.
-->

---
layout: two-cols
---

<div class="kicker">Do not confuse these</div>

# Expiration is not eviction

<div class="panel panel-gold mt-4">
  <div class="font-semibold">Expiration</div>
  <p class="tiny muted mt-2">The entry is no longer valid. A five-minute TTL ends. Freshness.</p>
</div>

::right::

<div class="panel panel-teal mt-4">
  <div class="font-semibold">Eviction</div>
  <p class="tiny muted mt-2">The entry may still be valid. Memory is needed for something else.</p>
</div>

<!--
Say it twice: expiration is freshness. Eviction is memory management.

TTL alone does not save you when the cache fills in two minutes and every TTL is ten.
-->

---
layout: statement
---

# The job of an eviction policy<br>is to keep the most useful data.

<!--
There is no perfect prediction. Policies use different signals: recency, frequency, insertion order, or no signal at all.
-->

---

<div class="kicker">LRU</div>

# Least Recently Used

When the cache is full, remove the entry that has not been accessed for the longest time.

<div class="panel mt-6">
  Many applications have <span class="gold">temporal locality</span>: data accessed recently tends to be accessed again soon.
</div>

<div class="mt-6 muted">Weakness: LRU only sees recency. A one-time scan looks as "hot" as a true favorite, until it ages out.</div>

<!--
LRU is the default you should start with unless you have a reason not to.

The scan problem is cache pollution: a bulk read of rarely used keys can push out the working set.
-->

---

<div class="kicker">LFU</div>

# Least Frequently Used

Not "which item was touched last?" — "which item was touched the fewest times?"

<div class="panel mt-6">
  A requested 100 times, B 50, C twice. Need space? Evict C.
</div>

<div class="mt-6 muted">
Problem: yesterday's viral product still has a huge counter. Pure LFU keeps it.
Real systems add aging. Redis LFU uses a small logarithmic counter that decays.
</div>

<!--
LRU values recent activity. LFU values repeated activity.

If the working set is stable — the same SKUs, the same config keys — LFU can beat LRU. If popularity moves, you need decay.
-->

---
layout: two-cols
---

<div class="kicker">Simpler policies</div>

# FIFO

Removes the oldest inserted entry first.

A read changes nothing. The cache can be a plain queue.

Cheap, and it will evict a hot key just because it is old.

::right::

<div class="kicker">Even simpler</div>

# Random

Almost no access tracking.

A useful baseline, and sometimes enough when bookkeeping is the expensive part.

<div class="panel mt-6 tiny">MRU exists too: evict what was just used. Only when the last item is the one least likely to be needed again.</div>

<!--
FIFO and Random are not jokes. They are honest about how little they know.

MRU is a cameo: sequential scans through data you will not reread. Mention it so they recognize the name, then move on.
-->

---

<div class="kicker">TTL is not an eviction policy</div>

# Freshness still needs a memory plan

Every object expires in ten minutes. The cache fills in two.

None of the TTLs have fired. You still need LRU, LFU, FIFO, or Random.

<div class="panel panel-rose mt-6">
  Trap: many keys cached at once with the same TTL expire together.
  The database receives all of those misses at once.
  Add jitter.
</div>

<!--
This is a preview of stampede. Plant the idea of synchronized expiration now so the later section feels earned.
-->

---

<div class="kicker">Side effects</div>

# Pollution, hit ratio, eviction rate

<div class="grid-2 mt-6">
<div class="panel">
  <div class="font-semibold">Cache pollution</div>
  <p class="tiny muted mt-2">Low-value data pushes useful data out. One-time scans are the classic LRU poison.</p>
</div>
<div class="panel">
  <div class="font-semibold">Measure both</div>
  <p class="tiny muted mt-2">Hit ratio tells you if the policy is helping. Eviction rate tells you if the cache is too small or the workload has no reuse.</p>
</div>
</div>

<!--
If you change LRU to LFU and hit ratio jumps, backend traffic should drop. That is the experiment.

If the cache is constantly evicting, entries die before they can help. Size or workload, not just policy.
-->

---

<div class="kicker">How to choose</div>

# Start with LRU. Specialize with evidence.

- **LRU** — default when recent data will be reused
- **LFU** — stable hot set of the same objects
- **FIFO** — simplicity, insertion order is good enough
- **Random** — almost no bookkeeping
- **TTL** — combine with one of the above, do not replace them

<!--
Give them permission to start simple. Policy shopping is a later optimization.
-->

---

<div class="kicker">Eviction summary</div>

# Valid data can still be removed

| Policy | Evicts | Remembers |
| --- | --- | --- |
| **LRU** | Idle the longest | Recency |
| **LFU** | Fewest accesses | Frequency, needs decay |
| **FIFO** | Oldest insert | Arrival time |
| **Random** | Anyone | Nothing |
| **TTL** | Expired entries | Age, not memory |

<!--
One-line recap and go. Expiration vs eviction is the distinction to leave ringing.
-->

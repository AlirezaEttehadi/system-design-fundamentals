---
layout: section
---

<div class="kicker">07</div>

# Content Delivery Networks

Put the cache closer than your origin.

<!--
When users are spread across the world, distance starts to matter. A request from Sydney to a server in Virginia is slow even if the server itself is very fast.
-->

---

<div class="kicker">The idea</div>

# Edge servers, not one central box

A CDN is a network of edge locations — points of presence.

Each edge can accept the request, serve a cached response, or fetch from the **origin** and store the copy for the next user.

<div class="panel mt-6">
  Faster pages, less origin load, help during spikes, and a chance to block unwanted traffic before it reaches the app.
</div>

<!--
The origin is the real source. The edge is a cache with geography.

Routing is not always "closest on a map". CDNs also consider network speed, capacity, health, and your rules.
-->

---

<div class="kicker">Routing</div>

# Closest on a map is not the whole story

A CDN also considers:

- Network speed
- Edge capacity
- Server health
- Routing rules
- Your configuration

<div class="mt-8 muted">The user should get a fast, healthy edge — not merely a nearby one.</div>

<!--
This surprises people who think CDN = DNS geo. Worth one slide so later "why did I hit this PoP?" debugging makes sense.
-->

---
layout: two-cols
---

<div class="kicker">What CDNs cache well</div>

# Shared, public, repeatable

Images, CSS, JavaScript, fonts, video segments, audio, documents, installers, game patches.

Also some HTML and API responses — only when everyone who shares the cache key should get the same body.

::right::

<div class="kicker">Poor fits</div>

# Private or one-of-a-kind

<div class="panel panel-rose mt-4">
  Account pages, carts, payment flows, admin, anything that depends heavily on private cookies or login state.
</div>

<div class="muted mt-6">If two users must not see each other's response, do not put that response on a shared edge.</div>

<!--
The test is simple: is this answer safe to reuse across users who present the same cache key?

Static assets almost always yes. Personalized HTML almost always no — unless you vary the key with care.
-->

---

<div class="kicker">Why teams put a CDN in front</div>

# More than speed

<div class="grid-3 mt-6">
<div class="panel"><b>Lower latency</b><br><span class="tiny muted">Bytes travel fewer kilometers.</span></div>
<div class="panel"><b>Less origin load</b><br><span class="tiny muted">Most requests never reach you.</span></div>
<div class="panel"><b>Better availability</b><br><span class="tiny muted">An edge can still serve cached content if origin is unhappy.</span></div>
<div class="panel"><b>Spike absorption</b><br><span class="tiny muted">Launches and viral traffic hit the cache first.</span></div>
<div class="panel"><b>Security at the edge</b><br><span class="tiny muted">Unwanted traffic can die before the app.</span></div>
<div class="panel"><b>Protocol and media</b><br><span class="tiny muted">TLS, HTTP/2/3, and video segment delivery at the rim.</span></div>
</div>

<!--
The doc lists these as the benefit set. Tell a short story: a product launch is a CDN problem before it is a database problem — unless the cache key is wrong.
-->

---

<div class="kicker">What goes wrong</div>

# The same cache problems, plus geography

<div class="grid-3 mt-6 tiny">
<div class="panel">Stale content</div>
<div class="panel">Cache key bugs</div>
<div class="panel">Origin overload on misses</div>
<div class="panel">Debugging complexity</div>
<div class="panel">Cost</div>
<div class="panel">Regional and privacy rules</div>
</div>

<div class="mt-8 muted">A global cache with a bad key is a global incident. Purge tools and versioned asset URLs are part of the design.</div>

<!--
Cache key bugs deserve a spoken example: forgetting to vary on Accept-Language, or caching a logged-in HTML page as if it were public.

Origin overload on misses is the stampede, at the edge.
-->

---

<div class="kicker">When a CDN shines</div>

# Many users, same bytes

<div class="grid-2 mt-6">
<div class="panel">Static web assets</div>
<div class="panel">Video and audio streaming</div>
<div class="panel">Software and game downloads</div>
<div class="panel">Public API and HTML caching</div>
</div>
<div class="panel mt-4">Security front door — TLS, bot filtering, and caching in one place</div>

<!--
Close CDN on use cases. Then we go to failure modes that apply to every cache, starting with stampedes.
-->

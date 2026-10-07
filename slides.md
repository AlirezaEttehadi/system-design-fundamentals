---
theme: default
title: Caches
info: |
  A practical talk on caching: hits and misses, layers, strategies,
  eviction, invalidation, CDNs, stampedes, and cache warming.
highlighter: shiki
colorSchema: dark
transition: fade
clickAnimation: fade,up
lineNumbers: false
drawings:
  persist: false
canvasWidth: 980
aspectRatio: 16/9
fonts:
  sans: Outfit
  serif: Fraunces
  mono: JetBrains Mono
presenter: true
record: dev
twoslash: false
wakeLock: true
duration: 50min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Caches
  ogDescription: Making systems fast without guessing
layout: cover
class: text-left
---

<div class="kicker">System design · performance</div>

# Caches

<div class="mt-4 max-w-180 text-2xl muted leading-snug">
A fast copy of data you will need again — and all the ways that copy can go wrong.
</div>

<div class="mt-12 flex gap-8 text-sm muted">
  <div>Hits · Misses · Strategies</div>
  <div>Eviction · Invalidation</div>
  <div>CDN · Stampede · Warming</div>
</div>

<!--
Welcome people in. This talk is about caching as a systems problem, not a Redis tutorial.

Open with the tension: reading from a database or another service takes time, and under heavy traffic that cost adds up quickly.

Promise the audience: by the end they will know what to cache, how to read and write through a cache, and how to survive the failure modes — stampedes, stale data, and cold starts.
-->

---
layout: center
---

<div class="kicker">Agenda</div>

# Nine movements

<div class="grid-3 mt-8 text-left">
<div class="panel"><span class="num">01</span><br>Hits and misses</div>
<div class="panel"><span class="num">02</span><br>Layers</div>
<div class="panel"><span class="num">03</span><br>What to cache</div>
<div class="panel"><span class="num">04</span><br>Read / write strategies</div>
<div class="panel"><span class="num">05</span><br>Eviction</div>
<div class="panel"><span class="num">06</span><br>Invalidation</div>
<div class="panel"><span class="num">07</span><br>CDN</div>
<div class="panel"><span class="num">08</span><br>Stampede</div>
<div class="panel"><span class="num">09</span><br>Warming</div>
</div>

<!--
Do not linger. Point at 04, 06, and 08 as the parts that usually surprise people.

If you are short on time: keep foundations, strategies, invalidation, stampede. Compress eviction and CDN.
-->

---
src: ./pages/01-foundations.md
---

---
src: ./pages/02-layers.md
---

---
src: ./pages/03-strategies.md
---

---
src: ./pages/04-eviction.md
---

---
src: ./pages/05-invalidation.md
---

---
src: ./pages/06-cdn.md
---

---
src: ./pages/07-stampede.md
---

---
src: ./pages/08-warming.md
---

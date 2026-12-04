---
theme: default
title: GraphQL Fundamentals
info: |
  GraphQL Fundamentals — System Design Fundamentals, Session 26.
  A Persian-narrated educational video covering client-driven data fetching,
  schema & operations, resolvers, N+1 & DataLoader, partial errors,
  caching, server protection, deprecation, and federation.
  All slide text is English; speaker notes are Persian.
highlighter: shiki
colorSchema: dark
transition: fade
clickAnimation: fade-in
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
duration: 16min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: GraphQL Fundamentals
  ogDescription: Schema, Resolvers, N+1 DataLoader, Security & Federation
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 54%">
<div class="sc-kicker">System Design Foundations · Session 26</div>
<h1 style="font-size: 2.35rem; line-height: 1.05">GraphQL Fundamentals:<br>Client-Driven Data Fetching</h1>
<div class="mt-4 text-lg muted leading-snug">Schema, Resolvers, N+1 DataLoader, Security &amp; Federation</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(34,211,238,0.55); color: #67e8f9">Query</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(52,211,153,0.55); color: #6ee7b7">Mutation</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(251,191,36,0.55); color: #fcd34d">Subscription</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 420 300" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="120" height="90" rx="16" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="100" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Client</text>
<text x="100" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">exact shape</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="170" :y1="85" :x2="235" :y2="85" color="#5eead4" :width="2.2" flow />
<text x="205" y="72" text-anchor="middle" fill="#99f6e4" style="font-size: 11px">query</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="255" y="40" width="130" height="90" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="320" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">GraphQL</text>
<text x="320" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">/graphql</text>
</g>
<g class="sc-in" style="--d:.4s">
<ScArrow :x1="320" :y1="140" :x2="320" :y2="170" color="#7dd3fc" :width="2" flow />
<rect x="80" y="180" width="260" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="210" y="212" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Server runtime · schema contract</text>
<text x="210" y="235" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">response mirrors the query</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام و خوش اومدید به جلسه‌ی بیست‌وششم از مجموعه‌ی ⁨System Design Foundations⁩. موضوع این ویدیو ⁨GraphQL Fundamentals⁩ است: واکشی داده‌ی کلاینت‌محور.

فلسفه‌ی اصلی ساده است. در مدل کلاسیک، سرور شکل پاسخ را از قبل ثابت می‌کند و کلاینت همان ⁨Payload⁩ را می‌گیرد—گاهی کم، گاهی زیاد. در ⁨GraphQL⁩ کلاینت دقیقاً شکل داده‌ای را که برای ⁨UI⁩ لازم دارد مشخص می‌کند و سرور همان ساختار را برمی‌گرداند.

در این جلسه ⁨Schema⁩، ⁨Resolver⁩ها، مشکل ⁨N+1⁩ و ⁨DataLoader⁩، خطاهای جزئی، کش، امنیت کوئری، و ⁨Federation⁩ را می‌بینیم. سه عملیات اصلی را هم با برچسب‌های رنگی دنبال کنید: ⁨Query⁩، ⁨Mutation⁩ و ⁨Subscription⁩.

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation · Social Profile</div>

# The Limitations of Fixed REST Responses

<div class="sc-lead">Under-fetching = roundtrips · Over-fetching = wasted mobile bandwidth</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="20" y="20" width="200" height="70" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="120" y="48" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">1 · User</text>
<text x="120" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">GET /users/123</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="230" :y1="55" :x2="270" :y2="55" color="#fb7185" :width="2" />
<rect x="280" y="20" width="220" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="390" y="48" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">2 · Posts</text>
<text x="390" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">GET /users/123/posts</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="510" :y1="55" :x2="550" :y2="55" color="#fb7185" :width="2" />
<rect x="560" y="20" width="340" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="730" y="48" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">3..N · Comments waterfall</text>
<text x="730" y="70" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">GET /posts/:id/comments</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="20" y="120" width="880" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="150" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Over-fetching</text>
<text x="460" y="175" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">20 user fields returned · UI only needs name &amp; avatar</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="20" y="210" width="880" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="460" y="240" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Bespoke REST endpoints per screen → backend maintenance debt</text>
<text x="460" y="262" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Under-fetching · multiple network roundtrips</text>
</g>
</svg>

<!--
<div dir="rtl">

صفحه‌ی پروفایل اجتماعی را تصور کنید. با ⁨REST⁩ ثابت، معمولاً چند رفت‌وبرگشت می‌زنید: ⁨`GET /users/123`⁩ برای کاربر، بعد ⁨`GET /users/123/posts`⁩ برای پست‌ها، و برای هر پست ⁨`GET /posts/:id/comments`⁩. این ⁨Under-fetching⁩ است: داده‌ی لازم در یک پاسخ نیست و آبشار درخواست ساخته می‌شود.

هم‌زمان ممکن است ⁨Over-fetching⁩ رخ بدهد؛ مثلاً بیست فیلد کاربر برگردد در حالی که ⁨UI⁩ فقط نام و آواتار می‌خواهد. روی موبایل این پهنای باند هدررفته گران است.

اگر برای هر صفحه ⁨Endpoint⁩ اختصاصی بسازید، بدهی نگهداری بک‌اند بالا می‌رود. هر تغییر ⁨UI⁩ ممکن است قرارداد سرور را عوض کند؛ همین درد، انگیزه‌ی مدل کلاینت‌محور ⁨GraphQL⁩ است.

</div>
-->

---
layout: default
class: sc
section: What Is GraphQL
---

<div class="sc-kicker">Definition</div>

# What Is GraphQL?

<div class="sc-lead">A query language for APIs + a server-side execution runtime</div>

<div class="sc-grid-2 mt-2" style="gap: 0.75rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">REST · multi-endpoint</div>
<div class="mt-3 flex flex-col gap-2 sc-mono" style="font-size: 0.95rem; color: #fda4af">
<div>GET /users</div>
<div>GET /posts</div>
<div>GET /comments</div>
</div>
<div class="sc-card-sub mt-3">Waterfall of fixed payloads</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.45)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">GraphQL · single endpoint</div>
<div class="mt-3 sc-mono" style="font-size: 1.05rem; color: #99f6e4">POST /graphql</div>
<div class="sc-card-sub mt-3">One request · response mirrors query shape</div>
</div>
</div>

<div class="sc-chips mt-3 sc-in" style="--d:.28s">
<span class="sc-chip gold">Facebook 2012 · mobile app</span>
<span class="sc-chip">Open-sourced 2015</span>
<span class="sc-chip teal">Architectural shift</span>
</div>

<!--
<div dir="rtl">

⁨GraphQL⁩ هم‌زمان یک زبان کوئری برای ⁨API⁩هاست و یک ⁨Runtime⁩ سمت سرور برای اجرای همان کوئری. ریشه‌اش در فیسبوک سال ۲۰۱۲ برای اپ موبایل است و در ۲۰۱۵ متن‌باز شد.

جابه‌جایی معماری مهم است: به‌جای چند ⁨Endpoint⁩ مثل ⁨`/users`⁩ و ⁨`/posts`⁩ و آبشار درخواست‌ها، یک درگاه واحد دارید—معمولاً ⁨`POST /graphql`⁩. کلاینت در بدنه‌ی درخواست می‌گوید چه فیلدهایی می‌خواهد.

پاسخ تقریباً آینه‌ی همان ساختار کوئری است. این قراردادِ شکل‌به‌شکل، هم پیش‌بینی‌پذیری ⁨UI⁩ را بالا می‌برد هم وابستگی به ⁨Endpoint⁩های اختصاصی هر صفحه را کم می‌کند.

</div>
-->

---
layout: default
class: sc
section: Schema
---

<div class="sc-kicker">Schema · SDL</div>

# The Schema: The Type Contract

<div class="sc-lead">Strict contract between client and server · <span class="sc-mono">!</span> = non-null guarantee</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.5rem 0.65rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Entities · indigo</div>

```graphql
type User {
  id: ID!
  name: String!
  avatarUrl: String
  posts(first: Int): [Post!]!
}

type Post {
  id: ID!
  title: String!
  commentCount: Int
  author: User!
}
```

</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 1rem">
<div class="sc-list" style="gap: 0.65rem">
<div class="item sc-in" style="--d:.22s">
<div class="sc-card-title" style="font-size: 1.05rem">Scalars</div>
<div class="sc-card-sub"><span class="sc-mono">ID</span> · <span class="sc-mono">String</span> · <span class="sc-mono">Int</span></div>
</div>
<div class="item sc-in" style="--d:.3s">
<div class="sc-card-title" style="font-size: 1.05rem">Non-null <span class="sc-mono">!</span></div>
<div class="sc-card-sub">Field must resolve to a value</div>
</div>
<div class="item sc-in" style="--d:.38s">
<div class="sc-card-title" style="font-size: 1.05rem">Field arguments</div>
<div class="sc-card-sub"><span class="sc-mono">posts(first: 5)</span></div>
</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Schema⁩ قرارداد تایپی سخت‌گیرانه بین کلاینت و سرور است و معمولاً با ⁨SDL⁩—یعنی ⁨Schema Definition Language⁩—نوشته می‌شود. تایپ‌هایی مثل ⁨`User`⁩ و ⁨`Post`⁩ گراف دامنه را تعریف می‌کنند.

اسکالرهایی مثل ⁨`ID`⁩، ⁨`String`⁩ و ⁨`Int`⁩ بلوک‌های پایه هستند. علامت تعجب ⁨`!`⁩ یعنی ⁨Non-null⁩: فیلد نباید ⁨null⁩ برگردد. آرگومان فیلد هم قدرت فیلتر و صفحه‌بندی می‌دهد؛ مثلاً ⁨`posts(first: Int)`⁩ یا فراخوانی ⁨`posts(first: 5)`⁩.

این قرارداد، اعتبارسنجی ایستا و ابزارسازی را ممکن می‌کند؛ کلاینت و سرور روی یک زبان مشترک تایپ حرف می‌زنند، نه روی ⁨JSON⁩ بی‌ساختار.

</div>
-->

---
layout: default
class: sc
section: Operations
---

<div class="sc-kicker">Root Types · Introspection</div>

# Root Operation Types & Introspection

<div class="sc-lead">Three entry points into the graph · schema that can query itself</div>

<div class="sc-grid-3 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 0.95rem; border-color: rgba(34,211,238,0.5)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(34,211,238,0.55); color: #67e8f9">Query</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Read</div>
<div class="sc-card-sub mt-1">Fetch without mutating state</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.85rem 0.95rem; border-color: rgba(52,211,153,0.5)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(52,211,153,0.55); color: #6ee7b7">Mutation</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Write</div>
<div class="sc-card-sub mt-1">Create · Update · Delete</div>
</div>
<div class="sc-card sc-in" style="--d:.24s; padding: 0.85rem 0.95rem; border-color: rgba(251,191,36,0.5)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(251,191,36,0.55); color: #fcd34d">Subscription</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">Push</div>
<div class="sc-card-sub mt-1">Real-time event streams</div>
</div>
</div>

<div class="sc-card sc-in mt-3" style="--d:.36s; padding: 0.85rem 1.1rem; border-color: rgba(165,180,252,0.4); text-align: center">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Introspection</div>
<div style="margin-top: 0.5rem; font-size: 1.15rem; font-weight: 650; color: #eaf0f8">Schema queries itself → autocomplete · GraphiQL</div>
</div>

<!--
<div dir="rtl">

سه ریشه‌ی ورود به گراف دارید. ⁨Query⁩ برای خواندن است؛ ⁨Mutation⁩ برای نوشتن—ایجاد، به‌روزرسانی، حذف؛ و ⁨Subscription⁩ برای رویدادهای بلادرنگ که سرور به کلاینت می‌فرستد.

چون این ریشه‌ها قویاً تایپ‌شده‌اند، اعتبارسنجی در زمان کامپایل، تولید خودکار تایپ، و ابزارهای توسعه‌دهنده ممکن می‌شود. ⁨Introspection⁩ یعنی خودِ ⁨Schema⁩ قابل کوئری است؛ همان قابلیت، ⁨Autocomplete⁩ و ابزارهایی مثل ⁨GraphiQL⁩ را تغذیه می‌کند.

نتیجه: قرارداد نه فقط برای انسان، بلکه برای ماشین و ⁨IDE⁩ هم قابل کشف است و اصطکاک کشف ⁨API⁩ پایین می‌آید.

</div>
-->

---
layout: default
class: sc
section: Queries
---

<div class="sc-kicker">Queries</div>

# Queries: Navigating the Graph

<div class="sc-lead">Nesting = graph traversal · response shape matches the request</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.55rem; border-color: rgba(34,211,238,0.45)">
<div class="sc-chip" style="font-size: 0.66rem; padding: 0.05rem 0.4rem; border-color: rgba(34,211,238,0.55); color: #67e8f9">Query</div>

```graphql
query {
  user(id: 123) {
    name
    avatarUrl
    posts(first: 2) {
      title
      commentCount
    }
  }
}
```

</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.45rem 0.55rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.66rem; padding: 0.05rem 0.4rem">JSON response</div>

```json
{
  "data": {
    "user": {
      "name": "Alice",
      "avatarUrl": "...",
      "posts": [
        { "title": "Hello", "commentCount": 3 }
      ]
    }
  }
}
```

</div>
</div>

<!--
<div dir="rtl">

در ⁨Query⁩، تودرتویی یعنی پیمایش گراف: از ⁨`user`⁩ به ⁨`posts`⁩ می‌روید و فقط فیلدهای لازم را می‌خواهید—مثلاً نام، آواتار، عنوان و ⁨`commentCount`⁩ با ⁨`posts(first: 2)`⁩.

پاسخ ⁨JSON⁩ دقیقاً همان شکل را در ⁨`data.user`⁩ برمی‌گرداند؛ نه فیلد اضافه، نه ساختار غافلگیرکننده. وقتی نیاز ⁨UI⁩ عوض شود، معمولاً فقط کوئری کلاینت را عوض می‌کنید و نیازی به ⁨Endpoint⁩ جدید سمت سرور نیست.

این همان انعطاف کلاینت‌محور است: قرارداد تایپی ثابت می‌ماند، شکل واکشی برای هر صفحه آزادانه تنظیم می‌شود.

</div>
-->

---
layout: default
class: sc
section: Mutations
---

<div class="sc-kicker">Mutations</div>

# Mutations: Modifying Server State

<div class="sc-lead">Mutate and query the result in one roundtrip</div>

<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.65rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip" style="font-size: 0.66rem; padding: 0.05rem 0.4rem; border-color: rgba(52,211,153,0.55); color: #6ee7b7">Mutation</div>

```graphql
mutation {
  createPost(input: { title: "Hello", body: "..." }) {
    id
    title
  }
}
```

</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.18s; padding: 0.75rem 0.9rem; border-color: rgba(34,211,238,0.4)">
<div class="sc-chip" style="font-size: 0.68rem; padding: 0.06rem 0.4rem; border-color: rgba(34,211,238,0.5); color: #67e8f9">Top-level Query</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">PARALLEL</div>
<div class="sc-card-sub mt-1">Root query fields resolve concurrently</div>
</div>
<div class="sc-card sc-in" style="--d:.26s; padding: 0.75rem 0.9rem; border-color: rgba(251,191,36,0.45)">
<div class="sc-chip gold" style="font-size: 0.68rem; padding: 0.06rem 0.4rem">Top-level Mutation</div>
<div class="sc-card-title mt-2" style="font-size: 1.05rem">SERIES</div>
<div class="sc-card-sub mt-1">Root mutation fields run sequentially</div>
</div>
</div>

<!--
<div dir="rtl">

⁨Mutation⁩ حالت سرور را عوض می‌کند و معمولاً نتیجه‌ی همان تغییر را در یک رفت‌وبرگشت می‌خوانید. در مثال ⁨`createPost`⁩، ورودی عنوان و بدنه را می‌فرستید و بلافاصله ⁨`id`⁩ و ⁨`title`⁩ را می‌گیرید—بدون ⁨GET⁩ جداگانه.

قانون اجرا مهم است: فیلدهای سطح‌بالای ⁨Query⁩ موازی ⁨resolve⁩ می‌شوند؛ فیلدهای سطح‌بالای ⁨Mutation⁩ به‌صورت سریالی و پشت‌سرهم اجرا می‌شوند. این ترتیب از شرط مسابقه بین چند ⁨Mutation⁩ مستعار در یک درخواست جلوگیری می‌کند.

پس نوشتن و خواندن نتیجه، در یک قرارداد واحد جمع می‌شود، با تضمین ترتیب در ریشه‌ی جهش‌ها.

</div>
-->

---
layout: default
class: sc
section: Subscriptions
---

<div class="sc-kicker">Subscriptions</div>

# Subscriptions: Real-Time Event Streams

<div class="sc-lead">Persistent push channel · higher server complexity</div>

<div class="sc-card sc-in" style="--d:.08s; padding: 0.45rem 0.65rem; border-color: rgba(251,191,36,0.45)">
<div class="sc-chip gold" style="font-size: 0.66rem; padding: 0.05rem 0.4rem">Subscription</div>

```graphql
subscription {
  newComment(postId: 456) {
    id
    text
    author { name }
  }
}
```

</div>

<svg viewBox="0 0 920 160" class="sc-svg mt-2">
<g class="sc-in" style="--d:.16s">
<rect x="40" y="35" width="200" height="90" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.7" />
<text x="140" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Server</text>
<text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">events</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="250" :y1="80" :x2="420" :y2="80" color="#fcd34d" :width="2.4" dashed />
<text x="335" y="65" text-anchor="middle" fill="#fde68a" style="font-size: 12px">WebSocket / SSE</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="450" y="35" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="550" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Client</text>
<text x="550" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">live feed</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="680" y="35" width="200" height="90" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="780" y="70" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">Cost</text>
<text x="780" y="95" text-anchor="middle" fill="#d5e0ee" style="font-size: 11px">reconnect · routing</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Subscription⁩ برای فید زنده است: مثلاً ⁨`newComment(postId: 456)`⁩ هر کامنت جدید را با متن و نام نویسنده به کلاینت می‌فرستد. برخلاف ⁨Query⁩ یک‌باره، اینجا اتصال پایدار می‌ماند.

حمل‌ونقل معمول ⁨WebSocket⁩ یا ⁨Server-Sent Events⁩ است. سمت سرور پیچیده‌تر می‌شود: مدیریت اتصال، وصل مجدد، و مسیریابی حالت‌دار برای مشترکین فعال. برای لایو فید ارزش دارد، ولی سربار سوکت‌های باز را نباید دست‌کم گرفت.

اگر محصول به رویداد بلادرنگ نیاز دارد، ⁨Subscription⁩ قرارداد واحد گراف را حفظ می‌کند؛ در غیر این صورت هزینه‌ی عملیاتی‌اش را با نیاز واقعی بسنجید.

</div>
-->

---
layout: default
class: sc
section: Execution
---

<div class="sc-kicker">Execution Pipeline</div>

# Query Execution Pipeline: Parse, Validate, Execute

<div class="sc-lead">Schema gates the request before any database work begins</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g v-click class="sc-in" style="--d:.08s">
<rect x="30" y="60" width="250" height="140" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="155" y="110" text-anchor="middle" fill="#bae6fd" style="font-size: 18px" font-weight="800">1 · Parse</text>
<text x="155" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Query text → AST</text>
<text x="155" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Abstract Syntax Tree</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="290" :y1="130" :x2="340" :y2="130" color="#5eead4" :width="2.2" flow />
<rect x="360" y="60" width="250" height="140" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="485" y="110" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">2 · Validate</text>
<text x="485" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">AST ↔ Schema</text>
<text x="485" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">early rejection</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="620" :y1="130" :x2="670" :y2="130" color="#5eead4" :width="2.2" flow />
<rect x="690" y="60" width="200" height="140" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="790" y="110" text-anchor="middle" fill="#a7f3d0" style="font-size: 18px" font-weight="800">3 · Execute</text>
<text x="790" y="145" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Walk AST</text>
<text x="790" y="170" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">invoke resolvers</text>
</g>
</svg>

<!--
<div dir="rtl">

قبل از این‌که کاری با پایگاه‌داده شروع شود، سرور سه مرحله را طی می‌کند. اول ⁨Parse⁩: متن کوئری به ⁨AST⁩—درخت نحو انتزاعی—تبدیل می‌شود. ساختار نحوی اینجا شکل می‌گیرد.

دوم ⁨Validate⁩: همان ⁨AST⁩ در برابر تایپ‌ها و فیلدهای ⁨Schema⁩ چک می‌شود. کوئری نامعتبر زود رد می‌شود؛ بک‌اند از سینتکس یا فیلد اشتباه محافظت می‌شود.

سوم ⁨Execute⁩: درخت را پیمایش می‌کند و ⁨Resolver⁩ها را صدا می‌زند. این چرخه توضیح می‌دهد چرا اعتبارسنجی ⁨Schema⁩ خط دفاعی اول در برابر درخواست‌های خراب است، نه فقط لایه‌ی دسترسی به داده.

</div>
-->

---
layout: default
class: sc
section: Resolvers
---

<div class="sc-kicker">Resolvers</div>

# The Engine: Understanding Resolvers

<div class="sc-lead">A resolver returns the value for one field · then children recurse</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(165,180,252,0.45)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Signature</div>
<div class="sc-mono mt-3" style="font-size: 1.05rem; color: #c7d2fe">(parent, args, context, info)</div>
<div class="sc-card-sub mt-3">context → auth user · DB · shared utilities</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 1rem; border-color: rgba(125,211,252,0.4)">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.45rem; border-color: rgba(125,211,252,0.5); color: #bae6fd">Tree walk</div>
<svg viewBox="0 0 360 150" class="sc-svg mt-2">
<rect x="120" y="8" width="120" height="36" rx="8" fill="rgba(34,211,238,0.15)" stroke="#22d3ee" />
<text x="180" y="32" text-anchor="middle" fill="#67e8f9" style="font-size: 12px" font-weight="700">user</text>
<ScArrow :x1="180" :y1="44" :x2="180" :y2="58" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="100" :y1="58" :x2="260" :y2="58" color="#5eead4" :width="1.6" />
<ScArrow :x1="180" :y1="44" :x2="100" :y2="70" color="#5eead4" :width="1.6" flow />
<ScArrow :x1="180" :y1="44" :x2="260" :y2="70" color="#5eead4" :width="1.6" flow />

<rect x="40" y="70" width="120" height="32" rx="8" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" />
<text x="100" y="91" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px">name</text>
<rect x="200" y="70" width="120" height="32" rx="8" fill="rgba(165,180,252,0.15)" stroke="#a5b4fc" />
<text x="260" y="91" text-anchor="middle" fill="#c7d2fe" style="font-size: 11px">posts</text>
<ScArrow :x1="260" :y1="102" :x2="260" :y2="114" color="#5eead4" :width="1.6" flow />
<rect x="200" y="114" width="120" height="28" rx="8" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" />
<text x="260" y="133" text-anchor="middle" fill="#bae6fd" style="font-size: 11px">title</text>
</svg>
</div>
</div>

<!--
<div dir="rtl">

⁨Resolver⁩ تابعی است که مقدار یک فیلد مشخص را برمی‌گرداند. امضای استاندارد معمولاً ⁨`(parent, args, context, info)`⁩ است. ⁨context⁩ جای اشیای مشترک درخواست است: کاربر احراز هویت‌شده، اتصال پایگاه‌داده، و ابزارهای کمکی.

اجرا مثل پیمایش درخت است: اول فیلدهای ریشه ⁨resolve⁩ می‌شوند، بعد به‌صورت بازگشتی فرزندان تودرتو. همین جداسازی اجازه می‌دهد فیلدهای مختلف مستقلاً از ⁨SQL⁩، ⁨Redis⁩ یا میکروسرویس داده بگیرند.

قدرت ⁨GraphQL⁩ از همین موتور فیلدمحور می‌آید؛ هزینه‌اش هم وقتی هر فیلد ساده‌لوحانه کوئری جدا بزند، ظاهر می‌شود—موضوع اسلاید بعد.

</div>
-->

---
layout: default
class: sc
section: N+1
---

<div class="sc-kicker">Hazard · N+1</div>

# The N+1 Problem in Field Resolvers

<div class="sc-lead">Naive per-field resolvers explode into one query per nested object</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="860" height="50" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="460" y="50" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Fetch 10 posts + author name for each</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="420" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="240" y="125" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">1 query</text>
<text x="240" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">SELECT * FROM posts LIMIT 10</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="470" y="90" width="420" height="80" rx="14" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="680" y="125" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">N queries</text>
<text x="680" y="150" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">SELECT * FROM users WHERE id = ?</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="30" y="195" width="860" height="85" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.7" />
<text x="460" y="230" text-anchor="middle" fill="#fda4af" style="font-size: 18px" font-weight="800">Total = 1 + 10 = 11 queries</text>
<text x="460" y="258" text-anchor="middle" fill="#d5e0ee" style="font-size: 13px">For 100 posts → 101 queries · classic N+1 explosion</text>
</g>
</svg>

<!--
<div dir="rtl">

مشکل کلاسیک ⁨N+1 Problem⁩ از ⁨Resolver⁩های مستقل و ساده‌لوح می‌آید. کوئری می‌خواهد ده پست و نام نویسنده‌ی هر کدام را بگیرد. مرحله‌ی اول یک کوئری است: ⁨`SELECT * FROM posts LIMIT 10`⁩.

بعد برای هر پست، ⁨Resolver⁩ نویسنده جداگانه ⁨`SELECT * FROM users WHERE id = ?`⁩ می‌زند—ده کوئری اضافه. جمع می‌شود یازده؛ برای صد پست می‌شود صدویک. حلقه‌ی تودرتوی فیلدها، بدون دسته‌بندی، پایگاه‌داده را منفجر می‌کند و تأخیر صفحه بالا می‌رود.

این هزینه‌ی واقعی انعطاف فیلدمحور است اگر بچینگ نداشته باشید. اسلاید بعد همان راه‌حل را نشان می‌دهد: ⁨DataLoader⁩ و تجمیع شناسه‌ها.

</div>
-->

---
layout: default
class: sc
section: DataLoader
---

<div class="sc-kicker">Solution · DataLoader</div>

# The Solution: Batching with DataLoader

<div class="sc-lead">Defer · batch <span class="sc-mono">IN (...)</span> · per-request cache · fresh loader each request</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card bad sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Before</div>
<div class="mt-3 sc-mono" style="font-size: 0.9rem; color: #fda4af; line-height: 1.55">
10 × SELECT … WHERE id = ?
</div>
<div class="sc-card-sub mt-2">One SQL trip per author</div>
</div>
<div class="sc-card good sc-in" style="--d:.18s; padding: 0.85rem 1rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">After · DataLoader</div>
<div class="mt-3 sc-mono" style="font-size: 0.88rem; color: #a7f3d0; line-height: 1.55">
SELECT * FROM users<br/>WHERE id IN (17, 42, 8, …)
</div>
<div class="sc-card-sub mt-2">One batched trip · de-duped IDs</div>
</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.75rem 1rem; border-color: rgba(45,212,191,0.4); text-align: center">
<div style="font-size: 1.05rem; color: #99f6e4; font-weight: 650">Fresh DataLoader per request → no cross-user cache leaks</div>
</div>

<!--
<div dir="rtl">

⁨DataLoader⁩ شناسه‌هایی را که در یک ⁨Tick⁩ اجرا جمع شده‌اند عقب می‌اندازد و یک‌جا می‌خواند. به‌جای ده ⁨`SELECT`⁩ تکی، یک کوئری دسته‌ای می‌زنید: ⁨`SELECT * FROM users WHERE id IN (17, 42, 8, …)`⁩.

داخل همان درخواست، کش داخلی شناسه‌های تکراری را حذف می‌کند تا دوباره‌خوانی نشود. نکته‌ی امنیتی حیاتی: برای هر درخواست ورودی یک ⁨DataLoader⁩ تازه بسازید تا کش بین کاربران نشت نکند و ایزوله بماند.

پس بچینگ با ⁨IN⁩، حذف تکرار شناسه، و ایزوله‌سازی حافظه‌ی هر درخواست، سه‌گانه‌ی عملی حل ⁨N+1 Problem⁩ در سرور ⁨GraphQL⁩ است و باید پیش‌فرض تولید باشد.

</div>
-->

---
layout: default
class: sc
section: Errors
---

<div class="sc-kicker">Errors · Partial Results</div>

# Error Handling: Partial Results

<div class="sc-lead">Both <span class="sc-mono">data</span> and <span class="sc-mono">errors</span> · often HTTP 200 even with failures</div>

<div class="sc-card sc-in" style="--d:.08s; padding: 0.4rem 0.55rem; border-color: rgba(251,113,133,0.35)">

```json
{
  "data": {
    "user": {
      "name": "Alice",
      "posts": [{ "title": "...", "commentCount": null }]
    }
  },
  "errors": [{
    "message": "Comments service down",
    "path": ["user", "posts", 0, "commentCount"]
  }]
}
```

</div>

<div class="sc-chips mt-2 sc-in" style="--d:.2s">
<span class="sc-chip good">UI degrades gracefully</span>
<span class="sc-chip bad">Do not trust HTTP status alone</span>
</div>

<!--
<div dir="rtl">

⁨GraphQL⁩ می‌تواند هم‌زمان ⁨`data`⁩ و ⁨`errors`⁩ برگرداند. در مثال، نام کاربر سالم است، اما ⁨`commentCount`⁩ به‌خاطر ازکارافتادن سرویس کامنت ⁨null⁩ شده و مسیر خطا در آرایه‌ی ⁨`errors`⁩ آمده است.

مزیتش ⁨UI⁩ تاب‌آور است: صفحه کاملاً نمی‌میرد، بخش‌های سالم نمایش داده می‌شوند. نکته‌ی مانیتورینگ: خیلی وقت‌ها حتی با خطا، وضعیت ⁨HTTP⁩ برابر ⁨200⁩ است. ابزارهای پایش نباید فقط به کد وضعیت تکیه کنند؛ باید آرایه‌ی ⁨`errors`⁩ را هم بخوانند.

پس خطای جزئی قرارداد رسمی پاسخ است، نه استثنای نادر.

</div>
-->

---
layout: default
class: sc
section: Nullability
---

<div class="sc-kicker">Nullability · Bubbling</div>

# Nullability and Null Bubbling

<div class="sc-lead">Error on a <span class="sc-mono">!</span> field nulls parents until a nullable boundary</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="200" height="55" rx="12" fill="rgba(251,113,133,0.15)" stroke="#fb7185" stroke-width="1.7" />
<text x="140" y="62" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="800">commentCount: Int!</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="250" :y1="57" :x2="310" :y2="57" color="#fb7185" :width="2.2" />
<rect x="320" y="30" width="160" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="400" y="62" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Post! → null</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="490" :y1="57" :x2="550" :y2="57" color="#fb7185" :width="2.2" />
<rect x="560" y="30" width="180" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="650" y="62" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">[Post!]! → null</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="750" :y1="57" :x2="790" :y2="57" color="#fb7185" :width="2.2" />
<rect x="800" y="30" width="90" height="55" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="845" y="62" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="800">stop?</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="40" y="120" width="850" height="140" rx="16" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="465" y="170" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700">Null ripples upward until a nullable parent absorbs it</text>
<text x="465" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">Best practice: keep independently failing services on nullable fields</text>
<text x="465" y="235" text-anchor="middle" fill="#a7f3d0" style="font-size: 13px">Overusing ! can wipe an entire response tree</text>
</g>
</svg>

<!--
<div dir="rtl">

قانون ⁨Non-null⁩ سخت است: فیلد با ⁨`!`⁩ نباید ⁨null⁩ برگردد. اگر ⁨Resolver⁩ فیلدی مثل ⁨`commentCount: Int!`⁩ خطا بدهد، ⁨null⁩ به بالا حباب می‌زند: پست ⁨`Post!`⁩ تهی می‌شود، بعد لیست ⁨`[Post!]!`⁩، و همین‌طور تا به والد قابل‌تهی برسد.

اگر زنجیره‌ی والدها همه غیرتهی باشند، بخش بزرگی از درخت پاسخ از بین می‌رود—گاهی کل صفحه. بهترین عمل: سرویس‌ها یا مؤلفه‌هایی که مستقلاً ممکن است شکست بخورند را روی فیلدهای ⁨nullable⁩ بگذارید تا خطا محلی بماند.

پس ⁨`!`⁩ قرارداد قوی است، نه تزئین بی‌هزینه؛ سوءاستفاده‌اش درخت پاسخ را می‌سوزاند.

</div>
-->

---
layout: default
class: sc
section: Client Cache
---

<div class="sc-kicker">Client Caching</div>

# Client-Side Caching: Normalized Cache

<div class="sc-lead">URL caching fails on <span class="sc-mono">/graphql</span> · flatten by entity key instead</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="280" height="200" rx="16" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.6" />
<text x="170" y="80" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="800">Nested response</text>
<text x="170" y="120" text-anchor="middle" fill="#d5e0ee" style="font-size: 12px" font-family="var(--slidev-font-mono)">user { posts {…} }</text>
<text x="170" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">HTTP cache by URL?</text>
<text x="170" y="190" text-anchor="middle" fill="#fda4af" style="font-size: 12px">Fails · shared /graphql</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="330" :y1="140" :x2="400" :y2="140" color="#5eead4" :width="2.2" flow />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="430" y="40" width="460" height="200" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.7" />
<text x="660" y="80" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Normalized store</text>
<text x="660" y="125" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-family="var(--slidev-font-mono)">User:123</text>
<text x="660" y="155" text-anchor="middle" fill="#eaf0f8" style="font-size: 15px" font-family="var(--slidev-font-mono)">Post:456</text>
<text x="660" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Apollo Client · Relay · mutation updates all screens</text>
</g>
</svg>

<!--
<div dir="rtl">

کش کلاسیک ⁨HTTP⁩ بر اساس ⁨URL⁩ برای ⁨GraphQL⁩ ضعیف است، چون تقریباً همه‌چیز به ⁨`/graphql`⁩ می‌رود و شکل کوئری در بدنه است. راه‌حل سمت کلاینت، ⁨Normalized Cache⁩ است—مثل ⁨Apollo Client⁩ و ⁨Relay⁩.

پاسخ تودرتو به موجودیت‌های تخت با کلیدهایی مثل ⁨`User:123`⁩ و ⁨`Post:456`⁩ شکسته می‌شود. وقتی ⁨Mutation⁩ همان کاربر را به‌روز کند، همه‌ی صفحه‌هایی که به ⁨`User:123`⁩ ارجاع می‌دهند خودکار هم‌گام می‌شوند.

پس تفاوت کلیدی این است: کش سندی در برابر کش موجودیتی نرمال‌شده که نمای ⁨UI⁩ را یکپارچه نگه می‌دارد.

</div>
-->

---
layout: default
class: sc
section: Persisted Queries
---

<div class="sc-kicker">Persisted Queries · CDN</div>

# Persisted Queries and CDN Caching

<div class="sc-lead">Register once · send hash · cacheable GET at the edge</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="220" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="140" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">1 · Register query</text>
<text x="140" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">server stores document</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="260" :y1="85" :x2="310" :y2="85" color="#5eead4" :width="2" />
<rect x="320" y="40" width="260" height="90" rx="14" fill="rgba(34,211,238,0.12)" stroke="#22d3ee" stroke-width="1.6" />
<text x="450" y="75" text-anchor="middle" fill="#67e8f9" style="font-size: 14px" font-weight="800">2 · Client sends hash</text>
<text x="450" y="100" text-anchor="middle" fill="#eaf0f8" style="font-size: 12px" font-family="var(--slidev-font-mono)">hash: "a1b2c3d4"</text>
</g>
<g class="sc-in" style="--d:.24s">
<ScArrow :x1="590" :y1="85" :x2="640" :y2="85" color="#5eead4" :width="2" />
<rect x="650" y="40" width="240" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="770" y="75" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">3 · CDN hit</text>
<text x="770" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">edge cache</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="30" y="160" width="860" height="100" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="200" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-family="var(--slidev-font-mono)">GET /graphql?hash=a1b2c3d4&amp;variables={"id":123}</text>
<text x="460" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Less bandwidth · faster parse · REST-like CDN caching</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Persisted Queries⁩ کوئری را یک‌بار روی سرور ثبت می‌کنند؛ بعد کلاینت فقط هش می‌فرستد، مثلاً ⁨`hash: "a1b2c3d4"`⁩. با ⁨GET⁩ می‌توانید همان را کش کنید: ⁨`GET /graphql?hash=a1b2c3d4&variables={"id":123}`⁩.

فایده‌ها روشن است: پهنای باند کمتر، پارس سریع‌تر چون متن کامل هر بار نمی‌آید، و کش در لبه‌ی ⁨CDN⁩ شبیه مزایای کش ⁨GET⁩ در ⁨REST⁩. در عمل، انعطاف ⁨GraphQL⁩ را با رفتار کش‌پذیر شبکه‌ی توزیع‌شده آشتی می‌دهد و حمله‌ی تزریق کوئری خودسرانه را هم سخت‌تر می‌کند.

برای ترافیک خواندنی پرتکرار، این الگو یکی از قوی‌ترین بهینه‌سازی‌های عملیاتی سمت لبه است.

</div>
-->

---
layout: default
class: sc
section: Security Risk
---

<div class="sc-kicker">Security · Deep Queries</div>

# Server Protection: The Risk of Deep Queries

<div class="sc-lead">Client-specified queries can amplify into exponential DB work</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="840" height="55" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.6" />
<text x="460" y="62" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-family="var(--slidev-font-mono)">user &#123; friends &#123; friends &#123; friends &#123; friends &#123; … &#125;&#125;&#125;&#125;&#125;</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<rect x="40" y="110" width="180" height="70" rx="12" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.5" />
<text x="130" y="140" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">10</text>
<text x="130" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">records</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="230" :y1="145" :x2="270" :y2="145" color="#fb7185" :width="2" />
<rect x="280" y="110" width="180" height="70" rx="12" fill="rgba(251,113,133,0.12)" stroke="#fb7185" stroke-width="1.5" />
<text x="370" y="140" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">100</text>
<text x="370" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">records</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="470" :y1="145" :x2="510" :y2="145" color="#fb7185" :width="2" />
<rect x="520" y="110" width="180" height="70" rx="12" fill="rgba(251,113,133,0.14)" stroke="#fb7185" stroke-width="1.5" />
<text x="610" y="140" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">1,000</text>
<text x="610" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">records</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="710" :y1="145" :x2="750" :y2="145" color="#fb7185" :width="2" />
<rect x="760" y="110" width="120" height="70" rx="12" fill="rgba(251,113,133,0.18)" stroke="#fb7185" stroke-width="1.6" />
<text x="820" y="140" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">10k</text>
<text x="820" y="162" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">DB</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="240" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Malicious attackers · or accidental client runaway queries</text>
<text x="460" y="270" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Without safeguards → denial-of-service risk</text>
</g>
</svg>

<!--
<div dir="rtl">

چون کلاینت شکل کوئری را تعیین می‌کند، سرور در برابر تودرتویی عمیق آسیب‌پذیر است. کوئری‌ای مثل ⁨`user { friends { friends { … } } }`⁩ می‌تواند دایره‌ای یا بسیار عمیق شود و بار را نمایی کند: ده، بعد صد، بعد هزار، بعد ده هزار رکورد پایگاه‌داده.

تهدید فقط مهاجم بدخواه نیست؛ کلاینت خطادار هم می‌تواند کوئری فراری بسازد و منابع را مصرف کند. بدون محافظ صریح، مدل کلاینت‌محور به بردار ⁨Denial-of-Service⁩ تبدیل می‌شود.

انعطاف بدون سقف هزینه، بدهی امنیتی است؛ اسلاید بعد سپرهای عملی عمق، هزینه و فهرست مجاز را می‌چیند.

</div>
-->

---
layout: default
class: sc
section: Safeguards
---

<div class="sc-kicker">Safeguards</div>

# Server Safeguards: Depth, Cost & Allowlisting

<div class="sc-lead">Five shields around the GraphQL engine</div>

<div class="sc-grid-3 mt-2" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.7rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">1</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Depth limiting</div>
<div class="sc-card-sub mt-1">Reject deeper than N</div>
</div>
<div class="sc-card good sc-in" style="--d:.14s; padding: 0.7rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">2</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Query cost analysis</div>
<div class="sc-card-sub mt-1">Points per field / list</div>
</div>
<div class="sc-card good sc-in" style="--d:.2s; padding: 0.7rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">3</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Cost rate limits</div>
<div class="sc-card-sub mt-1">Point budgets · GitHub</div>
</div>
</div>
<div class="sc-grid-2 mt-2" style="gap: 0.55rem">
<div class="sc-card good sc-in" style="--d:.26s; padding: 0.7rem 0.8rem">
<div class="sc-chip good" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">4</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Enforced pagination</div>
<div class="sc-card-sub mt-1">max_page_size · no unbounded lists</div>
</div>
<div class="sc-card good sc-in" style="--d:.32s; padding: 0.7rem 0.8rem">
<div class="sc-chip teal" style="font-size: 0.65rem; padding: 0.05rem 0.4rem">5</div>
<div class="sc-card-title mt-2" style="font-size: 0.98rem">Persisted allowlisting</div>
<div class="sc-card-sub mt-1">Execute only pre-registered queries</div>
</div>
</div>

<!--
<div dir="rtl">

در تولید، چند سپر دور موتور ⁨GraphQL⁩ می‌گذارند. ⁨Query Depth Limiting⁩ کوئری عمیق‌تر از ⁨N⁩ سطح را رد می‌کند. ⁨Query Cost Analysis⁩ به فیلدها و لیست‌ها امتیاز می‌دهد و اگر مجموع از سقف بگذرد درخواست را قطع می‌کند.

⁨Cost-based Rate Limiting⁩ بودجه‌ی امتیازی می‌دهد—نمونه‌ی شناخته‌شده‌اش ⁨API⁩ گیت‌هاب است. صفحه‌بندی اجباری، کوئری بدون کران را ممنوع و ⁨`max_page_size`⁩ را اعمال می‌کند. و ⁨Persisted Query Allowlisting⁩ فقط کوئری‌های ازپیش‌ثبت‌شده را اجرا می‌کند.

این‌ها دفاع عملی‌اند، نه تئوری لوکس؛ بدون آن‌ها انعطاف کلاینت به هزینه‌ی غیرقابل‌کنترل سرور تبدیل می‌شود.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Schema Evolution</div>

# Versionless Evolution: Schema Deprecation

<div class="sc-lead">Add fields freely · retire with <span class="sc-mono">@deprecated</span> · delete after telemetry</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">REST forks</div>
<div class="sc-mono mt-3" style="font-size: 1.05rem; color: #fda4af">/v1 · /v2</div>
<div class="sc-card-sub mt-2">Breaking changes need path versions</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.55rem 0.7rem; border-color: rgba(52,211,153,0.45)">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">GraphQL continuous schema</div>

```graphql
type User {
  avatar: String
    @deprecated(reason: "Use avatarUrl instead")
  avatarUrl: String
}
```

</div>
</div>

<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.75rem 1rem; text-align: center; border-color: rgba(244,193,74,0.4)">
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 650">Field-level telemetry → safe deletion when traffic hits zero</div>
</div>

<!--
<div dir="rtl">

در ⁨REST⁩ تغییر شکننده اغلب به انشعاب مسیر مثل ⁨`/v1`⁩ و ⁨`/v2`⁩ می‌انجامد. در ⁨GraphQL⁩ معمولاً یک ⁨Schema⁩ پیوسته تکامل می‌یابد. افزودن فیلد جدید به‌طور پیش‌فرض کوئری‌های موجود را نمی‌شکند.

بازنشستگی با ⁨`@deprecated(reason: "Use avatarUrl instead")`⁩ اعلام می‌شود. قبل از حذف نهایی، تله‌متری سطح فیلد نشان می‌دهد کدام کلاینت‌ها هنوز فیلد قدیمی را می‌خوانند؛ وقتی مصرف به صفر رسید، حذف امن است.

پس نسخه‌بندی مسیر جای خود را به تکامل فیلدمحور و اندازه‌گیری مصرف واقعی می‌دهد—حدس زدن لازم نیست.

</div>
-->

---
layout: default
class: sc
section: Gateway
---

<div class="sc-kicker">Architecture · Gateway</div>

# Architecture at Scale: Microservices Gateway

<div class="sc-lead">One front door for clients · backend services stay decoupled</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="110" width="150" height="80" rx="14" fill="rgba(165,180,252,0.14)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="115" y="155" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Clients</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="200" :y1="150" :x2="260" :y2="150" color="#5eead4" :width="2.2" flow />
<rect x="280" y="95" width="220" height="110" rx="16" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.8" />
<text x="390" y="140" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">GraphQL Gateway</text>
<text x="390" y="168" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">unified BFF front door</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="500" :y1="120" :x2="560" :y2="120" color="#7dd3fc" :width="2" />
<ScArrow :x1="500" :y1="150" :x2="560" :y2="150" color="#7dd3fc" :width="2" />
<ScArrow :x1="500" :y1="180" :x2="560" :y2="180" color="#7dd3fc" :width="2" />
<rect x="570" y="30" width="310" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="725" y="65" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">User · gRPC / REST</text>
<rect x="570" y="110" width="310" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="725" y="145" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Content · gRPC / REST</text>
<rect x="570" y="190" width="310" height="60" rx="12" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="725" y="225" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Engagement · gRPC / REST</text>
</g>
</svg>

<!--
<div dir="rtl">

در مقیاس، الگوی رایج این است: کلاینت‌ها به یک ⁨GraphQL Gateway⁩ واحد می‌رسند و آن درگاه به میکروسرویس‌های داخلی مثل ⁨User⁩، ⁨Content⁩ و ⁨Engagement⁩ با ⁨gRPC⁩ یا ⁨REST⁩ وصل می‌شود. برای کلاینت یک درِ جلو دارید؛ سرویس‌های بک‌اند از هم جدا می‌مانند.

این در عمل نقش ⁨BFF⁩—⁨Backend-For-Frontend⁩—را بازی می‌کند. گلوگاه سازمانی وقتی ظاهر می‌شود که مالکیت کل ⁨Schema⁩ درگاه دست یک تیم بماند؛ هماهنگی تغییر دامنه کند و صف تغییرات طولانی می‌شود.

پس مزیت قرارداد واحد را دارید، ولی باید گلوگاه تیمی روی ⁨Schema⁩ مرکزی را بشناسید—مقدمه‌ی ⁨Federation⁩.

</div>
-->

---
layout: default
class: sc
section: Federation
---

<div class="sc-kicker">Apollo Federation</div>

# Apollo Federation: Distributed Schemas

<div class="sc-lead">One supergraph · domain teams own subgraphs · router plans &amp; stitches</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="280" y="15" width="360" height="55" rx="14" fill="rgba(94,234,212,0.14)" stroke="#5eead4" stroke-width="1.7" />
<text x="460" y="48" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Router / Supergraph</text>
</g>
<g class="sc-in" style="--d:.18s">
<ScArrow :x1="340" :y1="70" :x2="340" :y2="95" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="460" :y1="70" :x2="460" :y2="95" color="#5eead4" :width="1.8" flow />
<ScArrow :x1="580" :y1="70" :x2="580" :y2="95" color="#5eead4" :width="1.8" flow />
<rect x="40" y="100" width="260" height="150" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="170" y="145" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">User Team</text>
<text x="170" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-family="var(--slidev-font-mono)">owns User</text>
<text x="170" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">subgraph</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="330" y="100" width="260" height="150" rx="14" fill="rgba(167,139,250,0.12)" stroke="#a78bfa" stroke-width="1.6" />
<text x="460" y="145" text-anchor="middle" fill="#ddd6fe" style="font-size: 14px" font-weight="800">Content Team</text>
<text x="460" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-family="var(--slidev-font-mono)">Post · User.posts</text>
<text x="460" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">extends User</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="620" y="100" width="260" height="150" rx="14" fill="rgba(45,212,191,0.12)" stroke="#2dd4bf" stroke-width="1.6" />
<text x="750" y="145" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Engagement</text>
<text x="750" y="175" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px" font-family="var(--slidev-font-mono)">commentCount</text>
<text x="750" y="205" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">owns field</text>
</g>
</svg>

<!--
<div dir="rtl">

⁨Apollo Federation⁩ مالکیت دامنه‌محور را با یک گراف واحد برای کلاینت آشتی می‌دهد. ⁨Router⁩ یا ⁨Supergraph⁩ درگاه یکپارچه است. تیم ⁨User⁩ تایپ ⁨`User`⁩ را دارد؛ تیم ⁨Content⁩ تایپ ⁨`Post`⁩ و گسترش ⁨`User.posts`⁩ را؛ تیم ⁨Engagement⁩ فیلدهایی مثل ⁨`commentCount`⁩ را مالک است.

⁨Query Planning⁩ یعنی روتر کوئری کلاینت را به زیر‌درخواست‌ها می‌شکند و نتایج را می‌دوزد. کلاینت یک گراف می‌بیند؛ سازمان می‌تواند میکروسرویس‌ها را جداگانه مالک شود و گلوگاه تک‌تیمی ⁨Schema⁩ مرکزی را کم کند.

این پاسخ معماری به مقیاس تیمی است، نه فقط مقیاس ترافیک.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision Matrix</div>

# Decision Matrix: When to Choose GraphQL

<div class="sc-lead">Pragmatic fit — not dogma</div>

<div class="sc-grid-2 mt-2" style="gap: 0.7rem">
<div class="sc-card good sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Ideal for</div>
<div class="sc-list pros mt-3" style="gap: 0.45rem">
<div class="item" style="font-size: 0.95rem">Multiple clients · Web, iOS, Android</div>
<div class="item" style="font-size: 0.95rem">Screens spanning related domains</div>
<div class="item" style="font-size: 0.95rem">Fast frontend iteration without backend choke</div>
</div>
</div>
<div class="sc-card bad sc-in" style="--d:.18s; padding: 0.85rem 1rem">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Not recommended</div>
<div class="sc-list cons mt-3" style="gap: 0.4rem">
<div class="item" style="font-size: 0.92rem">Simple CRUD · single client → REST simpler</div>
<div class="item" style="font-size: 0.92rem">File upload / download streaming</div>
<div class="item" style="font-size: 0.92rem">High-throughput S2S → prefer gRPC</div>
<div class="item" style="font-size: 0.92rem">Heavy default HTTP caching without tooling</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

⁨GraphQL⁩ را دگم نکنید. جایی می‌درخشد که چند کلاینت—وب، ⁨iOS⁩، ⁨Android⁩—نیاز داده‌ی متفاوت دارند؛ صفحه‌ها داده را از چند دامنه‌ی مرتبط جمع می‌کنند؛ و فرانت می‌خواهد سریع تکرار شود بدون این‌که هر تغییر ⁨UI⁩ به گلوگاه بک‌اند تبدیل شود.

برای ⁨CRUD⁩ ساده‌ی تک‌کلاینت، ⁨REST⁩ معمولاً ساده‌تر است. آپلود و دانلود فایل و استریم، انتخاب خوبی برای گراف نیستند. ارتباط پرترافیک سرویس‌به‌سرویس اغلب با ⁨gRPC⁩ بهتر است. اگر به کش پیش‌فرض ⁨HTTP⁩ بدون ابزار اضافه وابسته باشید، مدل ⁨POST /graphql⁩ دردسر می‌سازد.

انتخاب مهندسی یعنی تناسب مسئله، نه وفاداری به یک سبک ⁨API⁩.

</div>
-->

---
layout: default
class: sc
section: Hybrid
---

<div class="sc-kicker">Hybrid Architecture</div>

# The Pragmatic Hybrid Architecture

<div class="sc-lead">Use each protocol where it excels</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="260" height="220" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="170" y="100" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">GraphQL</text>
<text x="170" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Client-facing</text>
<text x="170" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Web &amp; mobile</text>
<text x="170" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">aggregations</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="330" y="40" width="260" height="220" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="460" y="100" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">gRPC</text>
<text x="460" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Service-to-service</text>
<text x="460" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">high throughput</text>
<text x="460" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Protobuf binary</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="620" y="40" width="260" height="220" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="750" y="100" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">REST</text>
<text x="750" y="140" text-anchor="middle" fill="#eaf0f8" style="font-size: 13px">Partners · files</text>
<text x="750" y="175" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">CDN caching</text>
<text x="750" y="200" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">simple webhooks</text>
</g>
</svg>

<!--
<div dir="rtl">

واقعیت صنعت مقیاس‌بالا اغلب ترکیبی است، نه خالص. رو به کلاینت—تجمیع وب و موبایل—⁨GraphQL⁩ خوب می‌نشیند. بین سرویس‌های داخلی، ⁨gRPC⁩ با ⁨Protobuf⁩ برای توان عملیاتی بالا و کارایی باینری مناسب‌تر است.

برای ⁨API⁩های عمومی شریک، فایل‌ها، کش ⁨CDN⁩، و ⁨Webhook⁩های ساده، ⁨REST⁩ و استانداردهای ⁨HTTP⁩ هنوز انتخاب عملی‌اند. معماری پخته هر پروتکل را جایی می‌گذارد که می‌درخشد، نه این‌که یک سبک را به همه‌ی مرزها تحمیل کند.

این نگاه هیبریدی، جمع‌بندی مهندسی فصل است قبل از اسلاید نهایی بده‌بستان.

</div>
-->

---
layout: default
class: sc
section: Summary
---

<div class="sc-kicker">Closing</div>

# Summary: The Trade-off of Client Flexibility

<div class="sc-lead">GraphQL shifts power to the client, but moves complexity to the server.</div>

<div class="sc-grid-2 mt-2" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.1s; padding: 0.85rem 1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Client gains</div>
<div class="sc-card-sub mt-2" style="font-size: 1rem; color: #d5e0ee">Exact shape · fewer roundtrips · faster UI iteration</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.85rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Server costs</div>
<div class="sc-card-sub mt-2" style="font-size: 1rem; color: #d5e0ee">Resolvers · DataLoader · depth/cost limits · ops</div>
</div>
</div>

<div class="sc-chips mt-3 sc-in" style="--d:.26s">
<span class="sc-chip">Schema contract</span>
<span class="sc-chip teal">DataLoader batching</span>
<span class="sc-chip">Partial errors</span>
<span class="sc-chip gold">Cost limits</span>
</div>

<div class="sc-card sc-in mt-3" style="--d:.34s; padding: 0.9rem 1.1rem; border-color: rgba(244,193,74,0.45); text-align: center">
<div style="font-size: 1.12rem; color: #fde68a; font-weight: 700; line-height: 1.4">
Does your application's client flexibility<br/>justify the server-side architectural investment?
</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی عینی است: ⁨GraphQL⁩ قدرت را به کلاینت می‌دهد، ولی پیچیدگی را به سرور منتقل می‌کند. دستاورد کلاینت شکل دقیق داده، رفت‌وبرگشت کمتر، و تکرار سریع‌تر ⁨UI⁩ است؛ هزینه‌ی سرور ⁨Resolver⁩ها، بچینگ با ⁨DataLoader⁩، محدودیت عمق و هزینه، و عملیات پایدار است.

یادآوری‌های اصلی جلسه: قرارداد ⁨Schema⁩، بچینگ ⁨DataLoader⁩، خطاهای جزئی با آرایه‌ی ⁨`errors`⁩، و سقف هزینه برای دفاع. سؤال پایانی را برای طراح سیستم نگه دارید: آیا انعطاف کلاینت در محصول شما، سرمایه‌گذاری معماری سمت سرور را توجیه می‌کند؟

اگر پاسخ روشن و مبتنی بر محدودیت‌های واقعی باشد، انتخاب ⁨GraphQL⁩ مهندسی است، نه مد روز.

</div>
-->

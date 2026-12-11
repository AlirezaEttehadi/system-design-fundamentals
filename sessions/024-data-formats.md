---
theme: default
title: Data Formats
info: |
  Data Formats — System Design Fundamentals, Session 24.
  A Persian-narrated educational video covering JSON, XML, Protobuf,
  Avro, MessagePack, and Thrift: trade-offs, schemas, and evolution.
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
duration: 14min
timer: countdown
defaults:
  layout: default
seoMeta:
  ogTitle: Data Formats
  ogDescription: Choosing the right language between systems
layout: cover
class: sc text-left
---

<div class="flex items-center gap-8 h-full">
<div style="flex: 0 0 46%">
<div class="sc-kicker">System Design Foundations · Session 24</div>
<h1 style="font-size: 2.85rem; line-height: 1.05">Data Formats:<br>Choosing the Right<br>Language</h1>
<div class="mt-4 text-lg muted leading-snug">Performance · Readability · Evolution</div>
<div class="mt-5 flex flex-wrap gap-2 text-sm">
<span class="sc-chip teal" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">JSON</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">XML</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Protobuf</span>
<span class="sc-chip gold" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">Avro</span>
<span class="sc-chip bad" style="font-size: 0.72rem; padding: 0.12rem 0.55rem">MessagePack</span>
<span class="sc-chip" style="font-size: 0.72rem; padding: 0.12rem 0.55rem; border-color: rgba(216,180,254,0.5); color: #e9d5ff">Thrift</span>
</div>
</div>
<div style="flex: 1">
<svg viewBox="0 0 480 340" class="sc-svg">
<g class="sc-in" style="--d:.06s">
<rect x="18" y="28" width="140" height="88" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.8" />
<text x="88" y="68" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">JSON</text>
<text x="88" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">text · APIs</text>
</g>
<g class="sc-in" style="--d:.12s">
<rect x="170" y="28" width="140" height="88" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="240" y="68" text-anchor="middle" fill="#bae6fd" style="font-size: 16px" font-weight="800">XML</text>
<text x="240" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">docs · contracts</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="322" y="28" width="140" height="88" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="392" y="68" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">Protobuf</text>
<text x="392" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">binary · gRPC</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="18" y="140" width="140" height="88" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.8" />
<text x="88" y="180" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">Avro</text>
<text x="88" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">streams · schema</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="170" y="140" width="140" height="88" rx="14" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.8" />
<text x="240" y="180" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="800">MessagePack</text>
<text x="240" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">JSON-like · compact</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="322" y="140" width="140" height="88" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="392" y="180" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">Thrift</text>
<text x="392" y="204" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RPC + protocols</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="60" y="260" width="360" height="48" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="240" y="290" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">No universal winner — only trade-offs</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

سلام، خوش اومدید به جلسه‌ی بیست‌وچهارم از System Design Foundations. موضوع این ویدیو Data Formats هست: زبانی که سیستم‌ها برای رد و بدل کردن داده انتخاب می‌کنن.

وقتی سرویس‌ها، صف‌ها، یا کلاینت و سرور با هم حرف می‌زنن، باید روی شکل بایت‌ها با هم یکی بشن. JSON، XML، Protobuf، Avro، MessagePack و Thrift هر کدوم یه راه برای همون توافقن. هیچ‌کدوم برنده‌ی مطلق نیست. تصمیم بین Performance، خوانایی، و تکامل قرارداد توی طول زمانه.

توی این جلسه هر فرمت رو با کاربرد و هزینه‌ش می‌بینیم، بعد می‌رسیم به Schema Evolution و معیار انتخاب. سؤال راهنما اینه: مصرف‌کننده‌ی بعدی هنوز باید چه چیزی رو بتونه بخونه؟

</div>
-->

---
layout: default
class: sc
section: Motivation
---

<div class="sc-kicker">Motivation</div>

# Why Format Choice Matters

<div class="sc-lead">Every exchanged message is encoded, then decoded.</div>

<svg viewBox="0 0 920 300" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="110" width="150" height="90" rx="16" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="105" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 17px" font-weight="800">Producer</text>
<text x="105" y="176" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Encode</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="190" :y1="155" :x2="280" :y2="155" color="#5eead4" :width="2.4" flow />
<rect x="300" y="105" width="220" height="100" rx="16" fill="rgba(52,211,153,0.1)" stroke="#34d399" stroke-width="1.8" />
<text x="410" y="145" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">Encoded message</text>
<text x="410" y="172" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">bytes on the wire / disk</text>
</g>
<g class="sc-in" style="--d:.22s">
<ScArrow :x1="530" :y1="155" :x2="620" :y2="155" color="#a5b4fc" :width="2.4" flow />
<rect x="640" y="110" width="150" height="90" rx="16" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.8" />
<text x="715" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 17px" font-weight="800">Consumer</text>
<text x="715" y="176" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Decode</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="40" y="30" width="170" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="125" y="60" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Speed</text>
<rect x="250" y="30" width="200" height="48" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="350" y="60" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Bandwidth &amp; storage</text>
<rect x="490" y="30" width="180" height="48" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="580" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="700">Interoperability</text>
<rect x="700" y="30" width="180" height="48" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="60" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Schema evolution</text>
</g>
<g class="sc-in" style="--d:.45s">
<text x="410" y="260" text-anchor="middle" fill="#93a6bd" style="font-size: 15px">Encode ↔ Decode · for every message</text>
</g>
</svg>

<!--
<div dir="rtl">

هر بار که داده بین دو تا جزء رد و بدل می‌شه، یه Encode یا Serialize اتفاق می‌افته، و یه Decode یا Deserialize. تولیدکننده ساختار بومی رو به بایت تبدیل می‌کنه. مصرف‌کننده همون بایت‌ها رو برمی‌گردونه به یه ساختار قابل استفاده. و این کار برای تک‌تک پیام‌ها تکرار می‌شه.

انتخاب فرمت روی سرعت، پهنای باند و ذخیره، همکاری بین زبان‌ها، و تکامل شکل داده اثر می‌ذاره. اگه فقط امروز رو ببینید، شاید ساده‌ترین گزینه کافی به نظر برسه. ولی قرارداد داده معمولاً سال‌ها زنده می‌مونه. پس فرمت یه تصمیم معماریِ کوتاه‌مدت نیست.

</div>
-->

---
layout: default
class: sc
section: Foundations
---

<div class="sc-kicker">Foundations</div>

# Text vs. Binary

<div class="sc-lead">Readable inspection versus compact, typed encoding.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.85rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 1rem 1.1rem; border-color: rgba(94,234,212,0.4)">
<div class="sc-chip teal" style="font-size: 0.72rem; padding: 0.1rem 0.55rem">Text</div>
<div class="sc-card-title mt-3" style="font-size: 1.35rem">JSON · XML</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Readable</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Self-describing</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Larger on the wire</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Text parsing cost</li>
</ul>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 1rem 1.1rem; border-color: rgba(165,180,252,0.4)">
<div class="sc-chip" style="font-size: 0.72rem; padding: 0.1rem 0.55rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">Binary</div>
<div class="sc-card-title mt-3" style="font-size: 1.35rem">Protobuf · Avro · …</div>
<ul class="sc-list pros mt-3" style="gap: 0.45rem">
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Compact</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Typed with schema*</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Tooling to inspect</li>
<li class="item" style="font-size: 1.05rem; padding: 0.45rem 0.8rem 0.45rem 2.2rem !important">Faster decode paths</li>
</ul>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.92rem; color: #fde68a">* Schema required for some binary formats — not MessagePack.</div>
</div>

<!--
<div dir="rtl">

فرمت‌ها رو می‌شه توی دو تا خانواده‌ی کلی دید: متنی و باینری. فرمت‌های متنی مثل JSON و XML برای آدم خونان، و اغلب خودتوصیف‌ان. یعنی اسم فیلدها داخل خودِ پیام می‌اد. همین خوانایی هزینه‌ش حجم بیشتر و parse کردن متنه.

فرمت‌های باینری معمولاً فشرده‌ترن و برای decode کردن کارآمدترن. ولی بایت‌های خام رو نمی‌تونید مثل متن باز کنید و بفهمید. به ابزار نیاز دارید، و گاهی به Schema. یه نکته‌ی مهم: همه‌ی باینری‌ها یکی نیستن. بعضی‌ها مثل Protobuf و Avro به قرارداد صریح وابسته‌ان. MessagePack اما بدون Schema اجباری کار می‌کنه و بیشتر شبیه نسخه‌ی فشرده‌ی JSON هست. پس کلمه‌ی «باینری» به‌تنهایی کافی نیست. باید ببینید قرارداد چطور مدیریت می‌شه.

</div>
-->

---
layout: default
class: sc
section: JSON
---

<div class="sc-kicker">JSON</div>

# JSON: Structure and Parsing

<div class="sc-lead">Six value types — and a character-by-character parse path.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: start">
<div>
<div class="sc-chips" style="gap: 0.4rem">
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">String</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Number</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Boolean</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Null</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Array</span>
<span class="sc-chip teal" style="font-size: 0.78rem; padding: 0.12rem 0.55rem">Object</span>
</div>
<pre class="sc-card sc-mono mt-3" style="font-size: 0.95rem; line-height: 1.45; padding: 0.85rem 1rem; color: #99f6e4; margin: 0">{
  "id": 42,
  "active": true,
  "tags": ["api", "json"]
}</pre>
</div>
<div>
<svg viewBox="0 0 420 250" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="20" width="340" height="42" rx="10" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="210" y="47" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="700">Text characters</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="210" :y1="62" :x2="210" :y2="78" color="#5eead4" :width="2" flow />
<rect x="40" y="78" width="340" height="42" rx="10" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.5" />
<text x="210" y="105" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="700">Tokens</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="210" :y1="120" :x2="210" :y2="136" color="#7dd3fc" :width="2" flow />
<rect x="40" y="136" width="340" height="42" rx="10" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="210" y="163" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="700">Structure</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="210" :y1="178" :x2="210" :y2="194" color="#a5b4fc" :width="2" flow />
<rect x="40" y="194" width="340" height="42" rx="10" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="210" y="221" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="700">Native values</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

JSON فقط شش نوع مقدار داره: String، Number، Boolean، Null، Array و Object. همین سادگی یکی از دلیل‌های محبوبیتشه. تقریباً هر زبانی این مدل رو می‌فهمه.

ولی پشت این سادگی ظاهری، کار parse هست. متن باید کاراکتر به کاراکتر خونده بشه، به Token تبدیل بشه، یه ساختار درخت‌مانند ساخته بشه، و در آخر برسه به مقادیر بومی زبان. رشته‌های Escape‌شده، نویسه‌های Unicode، و عددها باید با دقت تفسیر بشن. برای پیام‌های کوچیک این هزینه معمولاً قابل قبوله. وقتی حجم و نرخ پیام بالا می‌ره، همین parse متنی می‌تونه گلوگاه بشه. بعداً می‌بینیم کجا این سادگی برنده‌ی واقعیه، و کجا هزینه‌ش دیده می‌شه.

</div>
-->

---
layout: default
class: sc
section: JSON
---

<div class="sc-kicker">JSON</div>

# JSON: Where Simplicity Wins

<div class="sc-lead">A strong default — flexibility still needs validation.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.9rem 1rem; border-color: rgba(52,211,153,0.4)">
<div class="sc-chip good" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Where it fits</div>
<div class="mt-3 flex flex-col gap-2">
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">REST APIs</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Human-edited configuration</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Logs &amp; debugging</div>
<div style="font-size: 1.1rem; color: #a7f3d0; font-weight: 700">Public APIs</div>
</div>
</div>
<div class="sc-card sc-in" style="--d:.18s; padding: 0.9rem 1rem; border-color: rgba(251,113,133,0.4)">
<div class="sc-chip bad" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Trade-offs</div>
<div class="mt-3 flex flex-col gap-2">
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Repeated keys</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">No built-in schema checks</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Limited types</div>
<div style="font-size: 1.05rem; color: #fda4af; font-weight: 700">No comments</div>
</div>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.3s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.95rem; color: #fde68a">Validate with JSON Schema or OpenAPI when the contract matters.</div>
</div>

<!--
<div dir="rtl">

JSON اغلب انتخاب پیش‌فرضِ معقولیه. توی REST APIها همه‌جا پشتیبانی می‌شه، برای تنظیمات دستی خوناست، توی لاگ و دیباگ سریع دیده می‌شه، و برای API عمومی اصطکاک کمی داره. وقتی همکاری آدم و ابزار عمومی اولویت داره، همین سادگی برنده‌ست.

ولی انعطاف یعنی اعتبارسنجی خودکار نیست. کلیدها تکرار می‌شن. خودِ فرمت چک Schema داخلی نداره. نوع‌هاش محدوده. و کامنت هم نداره. فصل به JSON Schema و OpenAPI اشاره می‌کنه: قرارداد رو بیرون از پیام تعریف و اعتبارسنجی کنید. «بدون Schema داخلی» یعنی خودتون قرارداد رو مدیریت می‌کنید، نه اینکه اعتبارسنجی غیرممکن باشه. حالا می‌رسیم به XML.

</div>
-->

---
layout: default
class: sc
section: XML
---

<div class="sc-kicker">XML</div>

# XML: More Than Tags

<div class="sc-lead">A document stack — structure, namespaces, and mature tooling.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="60" y="20" width="800" height="55" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.8" />
<text x="460" y="42" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Document</text>
<text x="460" y="62" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Elements + attributes</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="60" y="90" width="250" height="70" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="185" y="120" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="800">Namespaces</text>
<text x="185" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">avoid name clashes</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="335" y="90" width="250" height="70" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="460" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 16px" font-weight="800">XSD</text>
<text x="460" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">schema / validation</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="610" y="90" width="250" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="735" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 16px" font-weight="800">XSLT</text>
<text x="735" y="142" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">transform documents</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="200" y="180" width="520" height="70" rx="14" fill="rgba(216,180,254,0.1)" stroke="#d8b4fe" stroke-width="1.6" />
<text x="460" y="210" text-anchor="middle" fill="#e9d5ff" style="font-size: 16px" font-weight="800">XPath / XQuery</text>
<text x="460" y="232" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">query into the document tree</text>
</g>
</svg>

<!--
<div dir="rtl">

XML فقط تگ باز و بسته نیست. سند از Element و Attribute ساخته می‌شه. Namespace جلوی برخورد اسم‌ها رو می‌گیره. XSD قرارداد و اعتبارسنجی می‌ده. XSLT سند رو به یه شکل دیگه تبدیل می‌کنه. و XPath یا XQuery داخل درخت سند جستجو می‌کنن. این پشته‌ی ابزار برای یکپارچه‌سازی‌های سازمانی بالغ و قویه، ولی پیچیدگی‌ش هم واقعیه.

از نظر حجم، مثال فصل نشون می‌ده همون داده توی JSON حدود 312 B بوده و توی XML حدود 489 B. این یه نمونه‌ی مشخصه، نه یه نسبت جهانی. اندازه‌ی واقعی به ساختار سند و تکرار تگ‌ها بستگی داره. پیام اینه که خوانایی و ابزار غنی، معمولاً با متن طولانی‌تر و شلوغ‌تر می‌ان.

</div>
-->

---
layout: default
class: sc
section: XML
---

<div class="sc-kicker">XML</div>

# When XML Still Fits

<div class="sc-lead">Legacy contracts and document workflows keep XML alive.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="30" width="200" height="100" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="130" y="75" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">SOAP &amp; legacy</text>
<text x="130" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">contracts</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="250" y="30" width="200" height="100" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="350" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Enterprise</text>
<text x="350" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">integrations</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="470" y="30" width="200" height="100" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="570" y="75" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Document-heavy</text>
<text x="570" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">formats</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="690" y="30" width="200" height="100" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="790" y="75" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Validate &amp;</text>
<text x="790" y="100" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">transform</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="160" y="170" width="600" height="70" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Mature tooling remains — verbosity and parse cost remain too</text>
<text x="460" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Keep XML where the contract already is XML</text>
</g>
</svg>

<!--
<div dir="rtl">

XML هنوز سر جای درستش زنده‌ست. خیلی از قراردادهای SOAP و سیستم‌های قدیمی همین الان روی XML کار می‌کنن. یکپارچه‌سازی‌های سازمانی ابزار بالغ XSD و تبدیل سند دارن. فرمت‌های سندمحور به مدل درختیش نزدیکن. و وقتی اعتبارسنجی و تبدیل بخشی از جریان کاریه، اکوسیستم XML قویه.

نکته این نیست که برای سرویس جدید همیشه XML انتخاب کنید. طولانی بودن متن و پیچیدگی parse هزینه‌ی واقعی‌ان. ولی اگه قرارداد موجود XML باشه، یا تیم و ابزار دور همون قرارداد شکل گرفته باشه، عوض کردن فرمت هزینه‌ی مهاجرت می‌اره که ممکنه از صرفه‌ی فنی خام بیشتر باشه. حالا می‌ریم سراغ خانواده‌ی باینری با قرارداد صریح: Protobuf.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# Protobuf: Fields Become Tags

<div class="sc-lead">Field number travels on the wire — not the field name.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.7rem; align-items: start">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.85rem 1rem">
<div class="sc-chip" style="font-size: 0.7rem; padding: 0.08rem 0.5rem; border-color: rgba(165,180,252,0.5); color: #c7d2fe">.proto</div>
<div class="sc-mono mt-3" style="font-size: 0.92rem; color: #c7d2fe; line-height: 1.55">
message User {<br/>
&nbsp;&nbsp;string name = 1;<br/>
&nbsp;&nbsp;int32 id = 2;<br/>
}
</div>
<div class="sc-card-sub mt-2">Type + name + field number</div>
</div>
<div>
<svg viewBox="0 0 440 240" class="sc-svg">
<g class="sc-in" style="--d:.12s">
<rect x="20" y="20" width="120" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="80" y="52" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">.proto</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="150" :y1="47" :x2="190" :y2="47" color="#5eead4" :width="2" flow />
<rect x="210" y="20" width="140" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="280" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="800">Generated code</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="280" :y1="75" :x2="280" :y2="100" color="#34d399" :width="2" flow />
<rect x="180" y="100" width="200" height="55" rx="12" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.5" />
<text x="280" y="132" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Binary message</text>
</g>
<g class="sc-in" style="--d:.38s">
<rect x="40" y="180" width="360" height="48" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="220" y="210" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Wire: field number · varint e.g. 1 → 1 B, 300 → 2 B</text>
</g>
</svg>
</div>
</div>

<!--
<div dir="rtl">

توی Protobuf قرارداد رو توی فایل .proto می‌نویسید. برای هر فیلد، نوع، اسم، و یه Field Number. از روی این تعریف، کد تولید می‌شه و پیام روی سیم به شکل باینری فشرده می‌ره. نکته‌ی کلیدی اینه که روی سیم اسم فیلد سفر نمی‌کنه. شماره‌ی فیلد و wire type هستن که هویت داده رو مشخص می‌کنن.

همین مدل با gRPC خیلی خوب جفت می‌شه. عددهای کوچیک با Varint فشرده کد می‌شن. توی مثال فصل، عدد 1 یه بایت می‌گیره و عدد 300 دو بایت. این یه واقعیت توضیحیه، نه معیار مطلق اندازه‌ی همه‌ی پیام‌ها. نتیجه‌ی عملی: پیام‌ها فشرده‌تر می‌شن، ولی بدون Schema و ابزار مناسب، خوندن خام سخته.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# Protobuf: Evolving a Contract

<div class="sc-lead">Compatibility has rules — not every edit is safe.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="330" y="100" width="260" height="80" rx="16" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.8" />
<text x="460" y="135" text-anchor="middle" fill="#a7f3d0" style="font-size: 16px" font-weight="800">One binary message</text>
<text x="460" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">tagged by field numbers</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="40" y="40" width="220" height="70" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="150" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Old producer / schema</text>
<text x="150" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">writes known fields</text>
<ScArrow :x1="260" :y1="90" :x2="320" :y2="90" color="#7dd3fc" :width="2" />
</g>
<g class="sc-in" style="--d:.2s">
<rect x="660" y="40" width="220" height="70" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="770" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">New consumer</text>
<text x="770" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ignores unknown fields</text>
<ScArrow :x1="600" :y1="130" :x2="650" :y2="130" color="#a5b4fc" :width="2" />
</g>
<g class="sc-in" style="--d:.28s">
<rect x="40" y="190" width="200" height="58" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="140" y="225" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Add → ignored if unknown</text>
</g>
<g class="sc-in" style="--d:.34s">
<rect x="260" y="190" width="200" height="58" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="360" y="225" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">Remove → reserve number</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="480" y="190" width="200" height="58" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="580" y="225" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="700">Rename → wire # stays</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="700" y="190" width="180" height="58" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="225" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">Type change → check</text>
</g>
</svg>

<!--
<div dir="rtl">

تکامل قرارداد توی Protobuf قانون داره. اگه فیلدی اضافه کنید، مصرف‌کننده‌ی قدیمی معمولاً فیلد ناشناخته رو نادیده می‌گیره. اگه فیلدی رو حذف می‌کنید، شماره‌ش رو Reserve کنید تا کسی بعداً همون شماره رو برای یه معنی دیگه دوباره استفاده نکنه. تغییر اسم توی کد ممکنه بی‌خطر باشه، چون روی سیم همون شماره می‌مونه.

ولی تغییر نوع همیشه امن نیست. باید سازگاری رو صریح بررسی کنید. پیام این اسلاید این نیست که «هر تغییری مجازه». اینه که سازگاری به شماره‌ی فیلد و رفتار مصرف‌کننده وابسته‌ست. بدون رعایت این قاعده‌ها، نسخه‌های قدیمی و جدید پیام همدیگه رو اشتباه تفسیر می‌کنن.

</div>
-->

---
layout: default
class: sc
section: Protobuf
---

<div class="sc-kicker">Protobuf</div>

# When Protobuf Fits

<div class="sc-lead">Speed and compactness — with schema coordination.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="90" width="150" height="80" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.7" />
<text x="115" y="125" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Service A</text>
<text x="115" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">producer</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="200" :y1="130" :x2="270" :y2="130" color="#a5b4fc" :width="2.2" flow />
<rect x="290" y="90" width="160" height="80" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="370" y="125" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">gRPC</text>
<text x="370" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">binary RPC</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="460" :y1="130" :x2="530" :y2="130" color="#34d399" :width="2.2" flow />
<rect x="550" y="90" width="150" height="80" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="625" y="125" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Service B</text>
<text x="625" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">consumer</text>
</g>
<g class="sc-in" style="--d:.28s">
<rect x="740" y="40" width="150" height="180" rx="14" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="815" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Tooling</text>
<text x="815" y="115" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">.proto</text>
<text x="815" y="140" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">codegen</text>
<text x="815" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">schema</text>
<text x="815" y="190" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">discipline</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="370" y="230" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Internal services · high-volume · bandwidth-sensitive clients</text>
<text x="370" y="255" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Requires schema &amp; tooling · less direct inspectability</text>
</g>
</svg>

<!--
<div dir="rtl">

Protobuf وقتی می‌درخشه که تماس داخلی سرویس‌ها، حجم پیام بالا، یا محدودیت پهنای باند مهم باشه. مثل کلاینت موبایل یا IoT. جفت شدنش با gRPC یه مسیر RPC باینری کارآمد می‌سازه: قرارداد واضح، پیام فشرده، و کد تولیدشده.

هزینه‌ش هم روشنه. باید Schema رو هماهنگ نگه دارید، ابزار تولید کد داشته باشید، و برای دیباگ به ابزار وابسته باشید، چون پیام خام مثل JSON خونا نیست. اگه تیم آماده‌ی این هماهنگی نباشه، سرعت روی سیم به‌تنهایی کافی نیست. در مقابل، Avro مدل دیگه‌ای برای تکامل قرارداد داره که برای داده‌های ماندگار خیلی مناسبه.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro: Writer Schema Meets Reader Schema

<div class="sc-lead">Fields map by name — both schemas matter at read time.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="40" width="200" height="90" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="140" y="80" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Writer schema</text>
<text x="140" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">how data was written</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="280" y="55" width="180" height="60" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.7" />
<text x="370" y="90" text-anchor="middle" fill="#a7f3d0" style="font-size: 15px" font-weight="800">Binary data</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="500" y="40" width="200" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="600" y="80" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Reader schema</text>
<text x="600" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">what reader expects</text>
</g>
<g class="sc-in" style="--d:.28s">
<ScArrow :x1="240" :y1="85" :x2="270" :y2="85" color="#f4c14a" :width="2" />
<ScArrow :x1="460" :y1="85" :x2="490" :y2="85" color="#a5b4fc" :width="2" />
<rect x="740" y="40" width="150" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="815" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">Resolved</text>
<text x="815" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">by field name</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="80" y="170" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="205" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="700">Defaults for missing fields</text>
<text x="205" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader fills what writer omitted</text>
</g>
<g class="sc-in" style="--d:.46s">
<rect x="360" y="170" width="250" height="70" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="485" y="200" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="700">Skip extra fields</text>
<text x="485" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader ignores unknown extras</text>
</g>
<g class="sc-in" style="--d:.52s">
<rect x="640" y="170" width="250" height="70" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="765" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="700">Contrast: Protobuf</text>
<text x="765" y="222" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">identity by field number</text>
</g>
</svg>

<!--
<div dir="rtl">

مدل Avro با Protobuf فرق داره. موقع خوندن، هم Writer Schema لازمه، یعنی قراردادی که داده باهاش نوشته شده، هم Reader Schema، یعنی قراردادی که مصرف‌کننده انتظار داره. تطبیق فیلدها بر اساس اسم انجام می‌شه. اگه فیلدی توی داده نباشه ولی توی خواننده Default داشته باشه، مقدار پیش‌فرض پر می‌شه. اگه فیلد اضافی باشه، خواننده می‌تونه ردش کنه.

این مدل برای داده‌ی ماندگار خیلی مناسبه، چون سال‌ها بعد هنوز می‌تونید با دونستن Schema نویسنده، داده رو بازخوانی کنید. برخلاف Protobuf که هویت فیلد روی سیم شماره‌ی فیلده، اینجا اسم و دو تا Schema نقش اصلی رو دارن. برای همین مدیریت Schema بخشی از طراحی سیستم می‌شه، نه یه جزئیات فرعی.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro + Schema Registry

<div class="sc-lead">Store the schema once; send a small ID with each message.</div>

<svg viewBox="0 0 920 290" class="sc-svg mt-1">
<g class="sc-in" style="--d:.06s">
<rect x="30" y="110" width="140" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="100" y="150" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="175" :y1="130" :x2="230" :y2="130" color="#f4c14a" :width="2" flow />
<rect x="250" y="40" width="170" height="70" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="335" y="70" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">Schema Registry</text>
<text x="335" y="92" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">register → ID</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="175" :y1="160" :x2="290" :y2="160" color="#34d399" :width="2" flow />
<rect x="310" y="140" width="200" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="410" y="170" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Kafka</text>
<text x="410" y="192" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">ID + binary data</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :x1="520" :y1="175" :x2="600" :y2="175" color="#a5b4fc" :width="2" flow />
<rect x="620" y="110" width="140" height="70" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="690" y="150" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Consumer</text>
</g>
<g v-click class="sc-in" style="--d:.08s">
<ScArrow :points="[[690,110],[690,90],[335,90],[335,110]]" color="#f4c14a" :width="1.8" dashed />
<text x="520" y="78" text-anchor="middle" fill="#fde68a" style="font-size: 12px" font-weight="700">resolve schema by ID</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="200" y="240" width="520" height="40" rx="10" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="460" y="266" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Per-message ID overhead ≈ 4–5 bytes (chapter estimate)</text>
</g>
</svg>

<!--
<div dir="rtl">

توی جریان‌های رویدادی مثل Kafka، معمولاً کل Schema رو داخل هر پیام نمی‌فرستن. تولیدکننده Schema رو توی Schema Registry ثبت می‌کنه، یه شناسه می‌گیره، و همراه داده فقط همون ID رو می‌فرسته. مصرف‌کننده با ID، Writer Schema رو از رجیستری می‌گیره و داده رو می‌خونه.

فصل منبع سربار این شناسه رو تقریباً چهار تا پنج بایت در هر پیام برآورد می‌کنه. باز هم یه تخمین فصله، نه تضمین برای همه‌ی پیاده‌سازی‌ها. فایده‌ی اصلی اینه که قرارداد متمرکز می‌مونه و پیام‌ها فشرده می‌مونن. هزینه‌ش هم وابستگی به رجیستری و انضباط ثبت Schema هست.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# Avro: Compatibility Is a Policy

<div class="sc-lead">Backward and forward are different promises.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.75rem; align-items: start">
<div>
<svg viewBox="0 0 430 230" class="sc-svg">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="160" height="55" rx="12" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="110" y="52" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">New reader</text>
<ScArrow :x1="200" :y1="47" :x2="250" :y2="47" color="#5eead4" :width="2.4" flow />
<rect x="270" y="20" width="140" height="55" rx="12" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="340" y="52" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Old data</text>
<text x="215" y="95" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">Backward</text>
</g>
<g class="sc-in" style="--d:.18s">
<rect x="30" y="125" width="160" height="55" rx="12" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="110" y="157" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Old reader</text>
<ScArrow :x1="200" :y1="152" :x2="250" :y2="152" color="#a5b4fc" :width="2.4" flow />
<rect x="270" y="125" width="140" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.6" />
<text x="340" y="157" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="800">New data</text>
<text x="215" y="210" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Forward</text>
</g>
</svg>
</div>
<div class="sc-card sc-in" style="--d:.22s; padding: 0.9rem 1rem">
<div class="sc-chip gold" style="font-size: 0.72rem; padding: 0.1rem 0.5rem">Safe patterns</div>
<div class="mt-3 flex flex-col gap-3">
<div>
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700">Defaults enable safe additions</div>
<div class="sc-card-sub">Missing field → fill default</div>
</div>
<div>
<div style="font-size: 1.05rem; color: #fde68a; font-weight: 700">Aliases help renames</div>
<div class="sc-card-sub">Map old names to new names</div>
</div>
<div style="font-size: 0.95rem; color: #fda4af; font-weight: 600; margin-top: 0.3rem">Add without default → not backward compatible</div>
</div>
</div>
</div>

<!--
<div dir="rtl">

سازگاری توی Avro یه سیاسته، نه یه خاصیت جادویی. Backward Compatibility یعنی کد جدید بتونه داده‌ی قدیمی رو بخونه. Forward Compatibility یعنی کد قدیمی بتونه داده‌ی جدید رو بخونه. این دو جهت یکی نیستن و هر تغییر باید نسبت به جهت موردنیاز سنجیده بشه.

Defaultها اضافه کردن امن فیلد رو ممکن می‌کنن، چون خواننده‌ای که فیلد رو نداره می‌تونه مقدار پیش‌فرض بذاره. Aliasها برای تغییر اسم کمک می‌کنن. ولی طبق منبع، افزودن فیلد بدون Default با سازگاری پس‌رو سازگار نیست. پس هر ویرایشی امن نیست. سیاست رجیستری و قاعده‌های تغییر رو باید عمداً انتخاب کنید.

</div>
-->

---
layout: default
class: sc
section: Avro
---

<div class="sc-kicker">Avro</div>

# When Avro Fits

<div class="sc-lead">Long-lived events need writer schemas that stay recoverable.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="100" width="160" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.7" />
<text x="120" y="135" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Event history</text>
<text x="120" y="158" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">Kafka / store</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="210" :y1="140" :x2="280" :y2="140" color="#5eead4" :width="2.2" flow />
<rect x="300" y="40" width="180" height="80" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="390" y="75" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">New consumer</text>
<text x="390" y="98" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader schema v2</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="210" :y1="140" :x2="280" :y2="140" color="#a5b4fc" :width="2.2" />
<ScArrow :x1="280" :y1="160" :x2="300" :y2="160" color="#a5b4fc" :width="2.2" flow />
<rect x="300" y="160" width="180" height="80" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="390" y="195" text-anchor="middle" fill="#c7d2fe" style="font-size: 14px" font-weight="800">Old consumer</text>
<text x="390" y="218" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">reader schema v1</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="540" y="50" width="340" height="180" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="710" y="90" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="800">Strong fits</text>
<text x="710" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Kafka + Schema Registry</text>
<text x="710" y="155" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Hadoop / Spark / Hive</text>
<text x="710" y="185" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Long-lived stored data</text>
<text x="710" y="215" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Writer schema required</text>
</g>
</svg>

<!--
<div dir="rtl">

Avro برای جریان رویداد Kafka، کار با Schema Registry، و اکوسیستم داده‌ی بزرگ مثل Hadoop، Spark و Hive انتخاب رایجیِ. وقتی داده ماه‌ها یا سال‌ها نگه داشته می‌شه و مصرف‌کننده‌های قدیمی و جدید هم‌زمان روی همون تاریخچه کار می‌کنن، داشتن Writer Schema قابل بازیابی حیاتیه.

این قدرت رایگان نیست. باید مدیریت Schema، سیاست سازگاری، و رجیستری رو جدی بگیرید. اگه تیم حاضر نیست قرارداد رو مثل یه دارایی سیستم نگه داره، مدل Avro بیشتر از اینکه کمک کنه اصطکاک می‌سازه. حالا می‌رسیم به فرمت باینری بدون Schema اجباری: MessagePack.

</div>
-->

---
layout: default
class: sc
section: MessagePack
---

<div class="sc-kicker">MessagePack</div>

# MessagePack: JSON-Like, Binary

<div class="sc-lead">Same small values — fewer bytes. No required schema.</div>

<svg viewBox="0 0 920 270" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="120" y="40" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Value</text>
<text x="340" y="40" text-anchor="middle" fill="#99f6e4" style="font-size: 13px" font-weight="700">JSON bytes</text>
<text x="560" y="40" text-anchor="middle" fill="#fda4af" style="font-size: 13px" font-weight="700">MessagePack</text>
<text x="760" y="40" text-anchor="middle" fill="#93a6bd" style="font-size: 13px" font-weight="700">Idea</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="40" y="55" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="90" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">true</text>
<text x="340" y="90" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">4 →</text>
<text x="560" y="90" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">1 B</text>
<text x="760" y="90" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">type prefix</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="40" y="125" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="160" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">123</text>
<text x="340" y="160" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">3 →</text>
<text x="560" y="160" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">1 B</text>
<text x="760" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">small int packing</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="40" y="195" width="840" height="55" rx="12" fill="rgba(21,35,56,0.9)" stroke="#2a3f5c" stroke-width="1.3" />
<text x="120" y="230" text-anchor="middle" fill="#eaf0f8" style="font-size: 16px" font-weight="700" class="sc-mono">[1,2,3]</text>
<text x="340" y="230" text-anchor="middle" fill="#99f6e4" style="font-size: 16px" font-weight="700">7 →</text>
<text x="560" y="230" text-anchor="middle" fill="#fda4af" style="font-size: 16px" font-weight="800">4 B</text>
<text x="760" y="230" text-anchor="middle" fill="#93a6bd" style="font-size: 14px">compact array</text>
</g>
</svg>

<!--
<div dir="rtl">

MessagePack ساختار شبیه JSON داره، ولی به شکل باینری نوشته می‌شه و Schema اجباری نداره. مقدارهای کوچیک با پیشوند نوع فشرده می‌شن. توی مثال فصل، true از چهار بایت متنی به یه بایت می‌رسه، عدد 123 از سه به یک، و آرایه‌ی [1,2,3] از هفت به چهار بایت.

این صرفه‌جویی برای Cache یا مسیرهای بلادرنگ جذابه. ولی محدودیت‌های مدیریت تغییر شبیه دنیای بدون قرارداد سخت‌گیرانه‌ی JSON می‌مونه. و اسم فیلدها هنوز توی داده می‌ان. پس MessagePack می‌ان‌برِ «کوچیک‌تر از JSON، بدون ساختن اکوسیستم Schema» هست، نه جایگزین کامل Protobuf یا Avro برای تکامل بلندمدت قرارداد.

</div>
-->

---
layout: default
class: sc
section: Thrift
---

<div class="sc-kicker">Thrift</div>

# Thrift: Serialization + RPC

<div class="sc-lead">One IDL — multiple protocols and generated services.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="95" width="180" height="90" rx="16" fill="rgba(216,180,254,0.14)" stroke="#d8b4fe" stroke-width="1.8" />
<text x="130" y="135" text-anchor="middle" fill="#e9d5ff" style="font-size: 17px" font-weight="800">IDL</text>
<text x="130" y="160" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">one definition</text>
</g>
<g class="sc-in" style="--d:.16s">
<ScArrow :x1="230" :y1="120" :x2="300" :y2="120" color="#5eead4" :width="2" />
<ScArrow :x1="230" :y1="160" :x2="300" :y2="160" color="#a5b4fc" :width="2" />
<rect x="310" y="40" width="220" height="90" rx="14" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.6" />
<text x="420" y="80" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="800">Generated services</text>
<text x="420" y="105" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">RPC stubs / handlers</text>
</g>
<g class="sc-in" style="--d:.22s">
<rect x="310" y="160" width="220" height="90" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="420" y="200" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Encoding options</text>
<text x="420" y="225" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">choose a protocol</text>
</g>
<g class="sc-in" style="--d:.32s">
<rect x="580" y="55" width="300" height="170" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="730" y="95" text-anchor="middle" fill="#e9d5ff" style="font-size: 14px" font-weight="800">Protocols</text>
<text x="730" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">Binary · Compact</text>
<text x="730" y="160" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px">JSON · SimpleJSON</text>
<text x="730" y="195" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">One framework, many wires</text>
</g>
</svg>

<!--
<div dir="rtl">

Thrift هم serialize می‌کنه و هم چارچوب RPC می‌ده. از یه IDL سرویس و ساختار داده تعریف می‌کنید، کد تولید می‌شه، و بعد می‌تونید بین پروتکل‌هایی مثل Binary، Compact، JSON و SimpleJSON انتخاب کنید. یعنی یه چارچوب، چند شکل انتقال.

این انعطاف ارزش داره، ولی هماهنگی هم می‌خواد. تولیدکننده و مصرف‌کننده باید روی همون پروتکل با هم جور بشن. اگه توی سازمانتون نصب و قرارداد Thrift از قبل وجود داره، ادامه‌ی همون مسیر اغلب عاقلانه‌تر از معرفی یه پشته‌ی جدیده. انتخاب فرمت فقط مقایسه‌ی microbenchmark نیست. اکوسیستم موجود بخشی از تصمیمی.

</div>
-->

---
layout: default
class: sc
section: Performance
---

<div class="sc-kicker">Performance</div>

# Performance: Direction, Not a Promise

<div class="sc-lead">Rough chapter ranges — workload-dependent.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<text x="40" y="40" fill="#93a6bd" style="font-size: 13px" font-weight="700">Relative size vs JSON (chapter ranges)</text>
</g>
<!-- JSON baseline -->
<g class="sc-in" style="--d:.12s">
<text x="40" y="85" fill="#99f6e4" style="font-size: 14px" font-weight="700">JSON</text>
<rect x="160" y="68" width="400" height="28" rx="8" fill="rgba(94,234,212,0.25)" stroke="#5eead4" stroke-width="1.4" />
<text x="580" y="88" fill="#93a6bd" style="font-size: 13px">1.0× baseline</text>
</g>
<!-- XML -->
<g class="sc-in" style="--d:.18s">
<text x="40" y="135" fill="#bae6fd" style="font-size: 14px" font-weight="700">XML</text>
<rect x="160" y="118" width="560" height="28" rx="8" fill="rgba(125,211,252,0.22)" stroke="#7dd3fc" stroke-width="1.4" />
<text x="740" y="138" fill="#93a6bd" style="font-size: 13px">~1.3–1.5×</text>
</g>
<!-- MessagePack -->
<g class="sc-in" style="--d:.24s">
<text x="40" y="185" fill="#fda4af" style="font-size: 14px" font-weight="700">MessagePack</text>
<rect x="160" y="168" width="260" height="28" rx="8" fill="rgba(251,113,133,0.22)" stroke="#fb7185" stroke-width="1.4" />
<text x="440" y="188" fill="#93a6bd" style="font-size: 13px">~0.5–0.8×</text>
</g>
<!-- Protobuf/Avro/Thrift -->
<g class="sc-in" style="--d:.3s">
<text x="40" y="235" fill="#c7d2fe" style="font-size: 14px" font-weight="700">PB / Avro / Thrift</text>
<rect x="160" y="218" width="140" height="28" rx="8" fill="rgba(165,180,252,0.25)" stroke="#a5b4fc" stroke-width="1.4" />
<text x="320" y="238" fill="#93a6bd" style="font-size: 13px">binary ~0.2–0.4×</text>
</g>
<g class="sc-in" style="--d:.4s">
<text x="460" y="270" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="600">Rough chapter ranges · not a benchmark of your system</text>
</g>
</svg>

<!--
<div dir="rtl">

عددهای عملکرد رو باید به‌عنوان جهت ببینید، نه وعده. توی برآورد فصل، JSON خط پایه‌ست. XML معمولاً بزرگ‌تره و اغلب کندتر. MessagePack کوچیک‌تره و اغلب سریع‌تر. و باینری‌های Protobuf، Avro و Thrift معمولاً فشرده و سریعن. بازه‌های تقریبی نسبت به JSON توی اسلاید اومده: حدود 1.3 تا 1.5 برابر برای XML، 0.5 تا 0.8 برابر برای MessagePack، و 0.2 تا 0.4 برابر برای باینری‌های قراردادی.

اینا به پیاده‌سازی، شکل Payload، و محیط اجرا وابسته‌ان. بنچمارک فصل شما رو تضمین نمی‌کنه. تصمیم نهایی رو با اندازه‌گیری روی داده‌ی واقعی خودتون بگیرید، نه با حفظ کردن یه جدول عمومی.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Choose by Constraints

<div class="sc-lead">Start from the constraint — then pick the format family.</div>

<svg viewBox="0 0 920 280" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="20" width="420" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.5" />
<text x="240" y="54" text-anchor="middle" fill="#99f6e4" style="font-size: 15px" font-weight="700">Human-readable? → JSON / XML</text>
</g>
<g class="sc-in" style="--d:.14s">
<rect x="470" y="20" width="420" height="55" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="680" y="54" text-anchor="middle" fill="#fde68a" style="font-size: 15px" font-weight="700">Schema evolution critical? → Avro / Protobuf</text>
</g>
<g class="sc-in" style="--d:.2s">
<rect x="30" y="100" width="420" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.5" />
<text x="240" y="134" text-anchor="middle" fill="#fda4af" style="font-size: 15px" font-weight="700">Schemaless but smaller? → MessagePack</text>
</g>
<g class="sc-in" style="--d:.26s">
<rect x="470" y="100" width="420" height="55" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="680" y="134" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="700">RPC framework? → Thrift or Protobuf + gRPC</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="150" y="190" width="620" height="60" rx="14" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.5" />
<text x="460" y="226" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px" font-weight="700">Ecosystem and existing contracts matter as much as speed</text>
</g>
</svg>

<!--
<div dir="rtl">

به‌جای اینکه بپرسید «بهترین فرمت چیه؟»، از قید مسئله شروع کنید. اگه آدم باید پیام رو بخونه یا ویرایش کنه، JSON یا XML. اگه تکامل Schema حیاتیه، Avro یا Protobuf. اگه می‌خواید شبیه JSON بمونید ولی کوچیک‌تر بشید و Schema اجباری نمی‌خواید، MessagePack. اگه به چارچوب RPC نیاز دارید، Thrift، یا Protobuf به‌همراه gRPC.

سرعت فقط یکی از ورودی‌هاست. اکوسیستم تیم، قراردادهای موجود، ابزار دیباگ، و هزینه‌ی مهاجرت معمولاً به اندازه‌ی بایت‌های ذخیره‌شده مهمن. مسیر تصمیم رو کوتاه و صریح نگه دارید. یه فلوچارت غول‌پیکر به انتخاب واقعی کمک نمی‌کنه.

</div>
-->

---
layout: default
class: sc
section: Decision
---

<div class="sc-kicker">Decision</div>

# Common Use Cases

<div class="sc-lead">Chapter recommendations — not exclusive laws.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.55rem">
<div>
<table class="sc-table" style="font-size: 0.95rem">
<tbody>
<tr><td style="width: 58%; color: #d5e0ee; font-weight: 600">Public REST</td><td style="color: #99f6e4">JSON</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Internal RPC</td><td style="color: #c7d2fe">Protobuf + gRPC</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Kafka events</td><td style="color: #fde68a">Avro + Registry</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Cache</td><td style="color: #fda4af">MessagePack</td></tr>
</tbody>
</table>
</div>
<div>
<table class="sc-table" style="font-size: 0.95rem">
<tbody>
<tr><td style="width: 58%; color: #d5e0ee; font-weight: 600">Legacy enterprise</td><td style="color: #bae6fd">XML</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Configuration</td><td style="color: #99f6e4">JSON or YAML</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Big data</td><td style="color: #fde68a">Avro or Parquet</td></tr>
<tr><td style="color: #d5e0ee; font-weight: 600">Mobile / IoT</td><td style="color: #c7d2fe">Protobuf</td></tr>
</tbody>
</table>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.25s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.92rem; color: #fde68a">Treat these as starting maps. Local constraints can override any row.</div>
</div>

<!--
<div dir="rtl">

فصل برای مسیرهای رایج پیشنهادهایی می‌ده. REST عمومی معمولاً JSON. RPC داخلی Protobuf با gRPC. رویدادهای Kafka با Avro و Schema Registry. Cache با MessagePack. یکپارچه‌سازی سازمانی قدیمی با XML. تنظیمات با JSON یا YAML. داده‌ی بزرگ با Avro یا Parquet. یه مثال دیگه برای Protobuf، کلاینت‌های موبایل و IoT هستن که به پهنای باند حساسن.

اینا قانون انحصاری نیستن. اگه قرارداد موجود چیز دیگه‌ایه، یا تیم ابزار متفاوتی داره، همون قید محلی مقدمِ. جدول رو به‌عنوان نقشه‌ی شروع ببینید، نه حکم نهایی. حالا می‌رسیم به قلب مسئله‌ی بلندمدت: وقتی شکل رویداد عوض می‌شه چی می‌شه؟

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# The Schema Evolution Problem

<div class="sc-lead">Add a timestamp — then ask who still has to read the event.</div>

<svg viewBox="0 0 920 285" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="200" height="70" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="140" y="60" text-anchor="middle" fill="#bae6fd" style="font-size: 14px" font-weight="800">Event v1</text>
<text x="140" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">no timestamp</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="250" :y1="65" :x2="320" :y2="65" color="#5eead4" :width="2" />
<rect x="330" y="30" width="220" height="70" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="440" y="60" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Queue / log</text>
<text x="440" y="82" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">stores many versions</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="560" :y1="50" :x2="620" :y2="50" color="#f4c14a" :width="2" />
<ScArrow :x1="560" :y1="80" :x2="620" :y2="80" color="#a5b4fc" :width="2" />
<rect x="630" y="15" width="250" height="50" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.5" />
<text x="755" y="47" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="700">New consumer</text>
<rect x="630" y="80" width="250" height="50" rx="12" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.5" />
<text x="755" y="112" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="700">Old consumer</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="140" width="200" height="55" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="140" y="174" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Add timestamp?</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="270" y="140" width="190" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="365" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Old consumer?</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="490" y="140" width="180" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="580" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Old producer?</text>
</g>
<g class="sc-in" style="--d:.48s">
<rect x="700" y="140" width="180" height="55" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="790" y="174" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Stored old data?</text>
</g>
<g class="sc-in" style="--d:.56s">
<rect x="160" y="220" width="600" height="45" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="248" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Change management is a format decision</text>
</g>
</svg>

<!--
<div dir="rtl">

یه آزمایش فکری ساده‌ی فصل رو در نظر بگیرید: می‌خواید به یه رویداد فیلد timestamp اضافه کنید. بلافاصله چند تا سؤال باز می‌شه. مصرف‌کننده‌ی قدیمی چطور با فیلد جدید کنار می‌اد؟ تولیدکننده‌ی قدیمی که هنوز فیلد رو نمی‌فرسته چی؟ داده‌ی قدیمی ذخیره‌شده توی صف یا لاگ چطور خونده می‌شه؟

اینا جزئیات پیاده‌سازی فرعی نیستن. بخشی از انتخاب فرمتن. بعضی فرمت‌ها برای نادیده گرفتن فیلد ناشناخته، پر کردن Default، یا نگه داشتن Writer Schema ابزار روشن دارن. بعضی این بار رو می‌ندازن روی کد برنامه. پس قبل از اضافه کردن یه فیلد ساده، باید ببینید مسیر ارتقا و خوندن داده‌ی تاریخی چطوره.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# Backward, Forward, Full

<div class="sc-lead">Three compatibility promises — know which one you need.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="40" width="270" height="180" rx="16" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.7" />
<text x="165" y="85" text-anchor="middle" fill="#99f6e4" style="font-size: 18px" font-weight="800">Backward</text>
<text x="165" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">New code</text>
<ScArrow :x1="120" :y1="145" :x2="210" :y2="145" color="#5eead4" :width="2.4" flow />
<text x="165" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Old data</text>
</g>
<g class="sc-in" style="--d:.16s">
<rect x="325" y="40" width="270" height="180" rx="16" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.7" />
<text x="460" y="85" text-anchor="middle" fill="#c7d2fe" style="font-size: 18px" font-weight="800">Forward</text>
<text x="460" y="125" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Old code</text>
<ScArrow :x1="415" :y1="145" :x2="505" :y2="145" color="#a5b4fc" :width="2.4" flow />
<text x="460" y="180" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">New data</text>
</g>
<g class="sc-in" style="--d:.24s">
<rect x="620" y="40" width="270" height="180" rx="16" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.7" />
<text x="755" y="85" text-anchor="middle" fill="#fde68a" style="font-size: 18px" font-weight="800">Full</text>
<text x="755" y="130" text-anchor="middle" fill="#d5e0ee" style="font-size: 15px">Both directions</text>
<text x="755" y="165" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">new↔old data</text>
<text x="755" y="190" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">and code</text>
</g>
</svg>

<!--
<div dir="rtl">

سه تا وعده‌ی سازگاری رو جدا نگه دارید. Backward یعنی کد جدید داده‌ی قدیمی رو می‌خونه. مثلاً با Default برای فیلدی که توی داده نیست. Forward یعنی کد قدیمی داده‌ی جدید رو تحمل می‌کنه. مثلاً با نادیده گرفتن فیلد ناشناخته. Full هر دو جهت رو می‌خواد و سخت‌گیرانه‌تره.

سازگاری فقط روی کاغذ فرمت نیست. به رفتار مصرف‌کننده و قاعده‌های Schema بستگی داره. اگه مصرف‌کننده با فیلد ناشناخته خطا بده، حتی فرمتی که از نظر تئوری Forward-compatible هست توی عمل می‌شکنه. قبل از انتشار تغییر، مشخص کنید کدوم جهت رو واقعاً لازم دارید و همون رو تست کنید.

</div>
-->

---
layout: default
class: sc
section: Evolution
---

<div class="sc-kicker">Evolution</div>

# Changes Are Not Equally Safe

<div class="sc-lead">Same edit, different risk — depending on the format and rules.</div>

<div class="sc-grid-2 mt-1" style="gap: 0.65rem">
<div class="sc-card sc-in" style="--d:.08s; padding: 0.75rem 0.9rem">
<div class="sc-chip good" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Safer patterns</div>
<div class="mt-3" style="font-size: 1.05rem; color: #a7f3d0; font-weight: 700">Add optional / defaulted field</div>
<div class="sc-card-sub mt-1">Protobuf unknown fields · Avro defaults</div>
<div class="mt-3" style="font-size: 1.05rem; color: #a7f3d0; font-weight: 700">Rename with care</div>
<div class="sc-card-sub mt-1">Keep field number · use Avro aliases</div>
</div>
<div class="sc-card sc-in" style="--d:.16s; padding: 0.75rem 0.9rem; border-color: rgba(251,113,133,0.35)">
<div class="sc-chip bad" style="font-size: 0.7rem; padding: 0.08rem 0.45rem">Higher risk</div>
<div class="mt-3" style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Remove field carefully</div>
<div class="sc-card-sub mt-1">Reserve numbers · plan readers first</div>
<div class="mt-3" style="font-size: 1.05rem; color: #fda4af; font-weight: 700">Type change</div>
<div class="sc-card-sub mt-1">Compatibility must be checked explicitly</div>
</div>
</div>
<div class="sc-card sc-in mt-2" style="--d:.28s; padding: 0.55rem 1rem; border-color: rgba(244,193,74,0.35)">
<div style="font-size: 0.95rem; color: #fde68a">JSON compatibility depends on application code — validate with JSON Schema / OpenAPI when needed.</div>
</div>

<!--
<div dir="rtl">

تغییرها به یه اندازه امن نیستن. افزودن فیلد اختیاری یا دارای Default معمولاً کم‌ریسک‌تره. توی Protobuf فیلد ناشناخته اغلب نادیده گرفته می‌شه و توی Avro، Default کمک می‌کنه. تغییر اسم با حفظ شماره‌ی فیلد یا Alias قابل مدیریته. حذف فیلد و تغییر نوع ریسک بالاتری دارن و باید با بررسی سازگاری انجام بشن.

توی JSON سازگاری عمدتاً به کد برنامه وابسته‌ست. با JSON Schema یا OpenAPI می‌تونید قرارداد رو صریح کنید. درباره‌ی Avro فقط مدل تطبیق بر اساس اسم و دو تا Schema رو می‌گیم، و این ادعا رو تکرار نمی‌کنیم که «جابه‌جایی فیلد همیشه می‌شکنه».

</div>
-->

---
layout: default
class: sc
section: Practice
---

<div class="sc-kicker">Practice</div>

# Make the Decision Measurable

<div class="sc-lead">Document, plan upgrades, then measure real payloads.</div>

<svg viewBox="0 0 920 275" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="30" y="90" width="150" height="80" rx="14" fill="rgba(94,234,212,0.12)" stroke="#5eead4" stroke-width="1.6" />
<text x="105" y="125" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="800">1 · Start</text>
<text x="105" y="148" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">simple</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="190" :y1="130" :x2="230" :y2="130" color="#5eead4" :width="2" />
<rect x="240" y="90" width="160" height="80" rx="14" fill="rgba(125,211,252,0.1)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="320" y="120" text-anchor="middle" fill="#bae6fd" style="font-size: 13px" font-weight="800">2 · Document</text>
<text x="320" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">&amp; validate schemas</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="410" :y1="130" :x2="450" :y2="130" color="#a5b4fc" :width="2" />
<rect x="460" y="90" width="150" height="80" rx="14" fill="rgba(165,180,252,0.1)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="535" y="120" text-anchor="middle" fill="#c7d2fe" style="font-size: 13px" font-weight="800">3 · Plan</text>
<text x="535" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">upgrade order</text>
</g>
<g class="sc-in" style="--d:.26s">
<ScArrow :x1="620" :y1="130" :x2="660" :y2="130" color="#f4c14a" :width="2" />
<rect x="670" y="90" width="220" height="80" rx="14" fill="rgba(244,193,74,0.12)" stroke="#f4c14a" stroke-width="1.6" />
<text x="780" y="120" text-anchor="middle" fill="#fde68a" style="font-size: 13px" font-weight="800">4 · Benchmark</text>
<text x="780" y="145" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">real payloads</text>
</g>
<g class="sc-in" style="--d:.4s">
<rect x="120" y="200" width="680" height="50" rx="12" fill="rgba(21,35,56,0.95)" stroke="#2a3f5c" stroke-width="1.4" />
<text x="460" y="231" text-anchor="middle" fill="#d5e0ee" style="font-size: 14px" font-weight="600">Include compression · transport · batching · connection reuse</text>
</g>
</svg>

<!--
<div dir="rtl">

تصمیم رو قابل اندازه‌گیری کنید. ساده شروع کنید. قرارداد رو با JSON Schema، OpenAPI، یا Schema Registry مستند و اعتبارسنجی کنید. ترتیب ارتقای تولیدکننده و مصرف‌کننده رو از قبل برنامه بریزید، به‌خصوص اگه داده‌ی قدیمی باید بمونه. و روی Payload واقعی بنچمارک بگیرید، نه روی نمونه‌ی ساختگی.

اندازه‌گیری رو در سطح سیستم ببینید. فشرده‌سازی، لایه‌ی انتقال، Batching، و استفاده‌ی مجدد از اتصال ممکنه اثر فرمت رو بزرگ یا کوچیک کنن. عدد جدول فصل رو کپی نکنید. همون مسیر رو روی ترافیک خودتون اندازه بگیرید و بعد انتخاب رو قفل کنید.

</div>
-->

---
layout: default
class: sc
section: Synthesis
---

<div class="sc-kicker">Takeaways</div>

# The Format Is a Trade-off

<div class="sc-lead">Readability, contracts, and evolution — choose for the next consumer.</div>

<svg viewBox="0 0 920 250" class="sc-svg mt-1">
<g class="sc-in" style="--d:.08s">
<rect x="40" y="30" width="250" height="90" rx="14" fill="rgba(125,211,252,0.12)" stroke="#7dd3fc" stroke-width="1.6" />
<text x="165" y="70" text-anchor="middle" fill="#bae6fd" style="font-size: 15px" font-weight="800">Producer</text>
<text x="165" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Encode</text>
</g>
<g class="sc-in" style="--d:.14s">
<ScArrow :x1="300" :y1="75" :x2="370" :y2="75" color="#5eead4" :width="2.2" />
<rect x="380" y="30" width="160" height="90" rx="14" fill="rgba(52,211,153,0.12)" stroke="#34d399" stroke-width="1.6" />
<text x="460" y="70" text-anchor="middle" fill="#a7f3d0" style="font-size: 14px" font-weight="800">Message</text>
<text x="460" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 12px">format choice</text>
</g>
<g class="sc-in" style="--d:.2s">
<ScArrow :x1="550" :y1="75" :x2="620" :y2="75" color="#a5b4fc" :width="2.2" />
<rect x="630" y="30" width="250" height="90" rx="14" fill="rgba(165,180,252,0.12)" stroke="#a5b4fc" stroke-width="1.6" />
<text x="755" y="70" text-anchor="middle" fill="#c7d2fe" style="font-size: 15px" font-weight="800">Consumer</text>
<text x="755" y="95" text-anchor="middle" fill="#93a6bd" style="font-size: 13px">Decode</text>
</g>
<g class="sc-in" style="--d:.3s">
<rect x="40" y="150" width="270" height="70" rx="12" fill="rgba(94,234,212,0.1)" stroke="#5eead4" stroke-width="1.4" />
<text x="175" y="192" text-anchor="middle" fill="#99f6e4" style="font-size: 14px" font-weight="700">Readability ↔ efficiency</text>
</g>
<g class="sc-in" style="--d:.36s">
<rect x="325" y="150" width="270" height="70" rx="12" fill="rgba(244,193,74,0.1)" stroke="#f4c14a" stroke-width="1.4" />
<text x="460" y="192" text-anchor="middle" fill="#fde68a" style="font-size: 14px" font-weight="700">Flexibility ↔ explicit contracts</text>
</g>
<g class="sc-in" style="--d:.42s">
<rect x="610" y="150" width="270" height="70" rx="12" fill="rgba(251,113,133,0.1)" stroke="#fb7185" stroke-width="1.4" />
<text x="745" y="192" text-anchor="middle" fill="#fda4af" style="font-size: 14px" font-weight="700">Evolution over time</text>
</g>
</svg>

<div class="sc-card sc-in mt-1" style="--d:.5s; padding: 0.65rem 1rem; border-color: rgba(244,193,74,0.45)">
<div style="text-align: center; font-size: 1.15rem; color: #fde68a; font-weight: 700">What must your next consumer still be able to read?</div>
</div>

<!--
<div dir="rtl">

جمع‌بندی اینه که فرمت یه معامله‌ست، نه برنده‌ی مطلق. بین خوانایی و کارایی، بین انعطاف و قرارداد صریح، و بین راحتی امروز و تکامل فردا تعادل می‌ذارید. JSON و XML برای آدم و قراردادهای متنی. Protobuf و Avro برای فشردگی و تکامل با Schema. MessagePack برای فشرده‌سازی شبیه JSON، بدون Schema اجباری. Thrift وقتی چارچوب RPC و نصب موجودش ارزش حفظ داره.

سؤال پایانی رو با خودتون ببرید: مصرف‌کننده‌ی بعدی، که ممکنه نسخه‌ی قدیمی کد باشه، یه سرویس دیگه، یا داده‌ی ذخیره‌شده‌ی سال بعد، هنوز باید چه چیزی رو بتونه بخونه؟ همون جواب، فرمت درست رو روشن‌تر از هر جدول عمومی مشخص می‌کنه.

</div>
-->

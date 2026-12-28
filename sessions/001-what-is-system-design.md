---
theme: default
title: What Is System Design?
info: |
  A photo-sharing app grows from one server to a system with ten million daily users.
  English narration and slides.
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
  layout: video
seoMeta:
  ogTitle: What Is System Design?
  ogDescription: Turning requirements into systems that work together
layout: video
---

<div class="stage full-height">
  <div class="stack" style="gap: 28px">
    <div class="chapter">A photo-sharing app</div>
    <h1 style="font-size: 72px; line-height: 1.15">What is<br><span class="accent">system design?</span></h1>
    <div style="font-size: 27px">From one server to <b class="highlight">10 million</b><br>daily users</div>
  </div>
  <PhotoPost prints />
</div>

<!--
Hi, I’m Alireza.<br>
Today, I want to talk about system design.<br>
<br>
You’ve built a photo-sharing app.<br>
You upload a photo, open your feed,<br>
and there it is.<br>
<br>
Would you build it the same way<br>
for ten million people a day?<br>
<br>
You’ll hear that question in interviews<br>
and in design discussions with your team.
-->

---
section: The photo app
clicks: 4
---

# How far can one server take us?

<PhotoScale :step="$clicks" />

<!--
With a few thousand users,<br>
one server can run the app and the database.<br>
Even the photo files fit on that machine.<br>
It works just fine.<br>
<br>
[click]<br>
Now imagine ten million people using it every day.<br>
Those photos can fill the disk pretty quickly.<br>
<br>
If that server crashes, who can still use the app?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
**Nobody.**<br>
Everything was on that one machine.<br>
<br>
[click]<br>
Even when it’s running perfectly,<br>
people far away can wait ages for photos to load.<br>
<br>
[click]<br>
And a sudden spike in traffic can overwhelm it.<br>
<br>
Changing a function or speeding up a loop<br>
won’t solve those four problems.
-->

---
section: System design
clicks: 4
---

# How the parts work together

<PhotoArchitecture overview :step="$clicks" />

<!--
We need to look at the whole system.<br>
Which components do we need?<br>
<br>
[click]<br>
What job does each one have?<br>
<br>
[click]<br>
How will they talk to each other?<br>
Here, a load balancer routes requests to an app server.<br>
<br>
[click]<br>
Now follow the data.<br>
Where does the photo go?<br>
Where do we keep the information about it?<br>
<br>
[click]<br>
The point is to make those parts work together<br>
to meet our requirements.<br>
That’s **system design**.<br>
<br>
How will the app handle more traffic and more data?<br>
And if one part slows down or fails,<br>
what happens to the rest of the system?
-->

---
section: Two levels of the same app
clicks: 1
---

# From code to the whole system

<div class="stage compare">
  <div class="stack focusable" :class="{ quiet: $clicks }">
    <strong style="font-size: 32px; color: var(--sc-user)">Writing code</strong>
    <div>Functions, classes and<br>data structures</div>
    <div>Function calls and return values</div>
    <div class="rule"></div>
    <b>Is the algorithm correct<br>and efficient?</b>
  </div>
  <div class="stack">
    <strong class="highlight" style="font-size: 32px">Designing the system</strong>
    <template v-if="$clicks">
      <div class="arrive">Servers, databases, caches,<br>queues and storage</div>
      <div class="arrive">Network requests, messages<br>and replication</div>
      <div class="rule"></div>
      <b class="arrive">Can the system handle<br>load and failures?</b>
    </template>
    <svg v-else viewBox="0 0 370 180" width="370">
      <ScGlyph kind="user" :x="42" :y="90" />
      <ScArrow :points="[[78,90],[148,90]]" color="#7dd3fc" flow />
      <ScGlyph kind="app" :x="184" :y="90" />
      <ScArrow :points="[[220,90],[286,90]]" color="#f4c14a" both />
      <ScGlyph kind="db" :x="322" :y="90" />
    </svg>
  </div>
</div>

<!--
When you’re writing code, you work with functions,<br>
classes and data structures.<br>
One function calls another and gets a value back.<br>
<br>
Does the algorithm give you the right answer?<br>
How much time and memory does it take?<br>
<br>
[click]<br>
Zoom out, and you see servers, databases,<br>
caches, queues and storage.<br>
They exchange messages, make network requests and replicate data.<br>
<br>
Can the system handle the load?<br>
Can it cope with failures?<br>
<br>
You still need good code.<br>
These decisions shape the system it runs in.
-->

---
section: Requirements
clicks: 2
---

# What should people be able to do?

<div class="stage">
  <PhotoPost :liked="$clicks > 0" style="width: 256px; margin-left: 46px" />
  <div class="stack" style="width: 462px">
    <div class="caption">Functional requirements</div>
    <div style="font-size: 34px; font-weight: 600">Upload a photo</div>
    <div class="rule"></div>
    <div :class="{ quiet: !$clicks }" class="focusable">Follow other users and like posts</div>
    <div class="rule"></div>
    <div :class="{ accent: $clicks === 2 }" class="focusable">View a feed</div>
  </div>
</div>

<!--
So what do people need from our app?<br>
Well, you need to be able to upload a photo.<br>
<br>
[click]<br>
You can follow other people and like their posts.<br>
<br>
[click]<br>
And you can open your feed.<br>
These features are our **functional requirements**.<br>
<br>
But saying the feed opens<br>
tells you nothing about how long you’ll wait.
-->

---
section: Requirements
clicks: 2
---

# How well does it have to work?

<div class="stage">
  <div class="stack" style="width: 425px">
    <div class="caption">Example feed target</div>
    <div class="display accent" style="font-size: 84px">&lt; 200 ms</div>
    <div>Time to open the feed</div>
  </div>
  <div class="stack" style="width: 412px">
    <div class="highlight" style="font-size: 27px; font-weight: 600">Non-functional requirements</div>
    <div class="rule"></div>
    <div v-if="$clicks >= 1" class="arrive">Keep the app available if a server fails.</div>
    <div v-if="$clicks >= 2" class="arrive">Never lose an uploaded photo.</div>
  </div>
</div>

<!--
Let’s aim for under two hundred milliseconds<br>
to open the feed.<br>
<br>
[click]<br>
We also want the app to stay available<br>
if a server goes down.<br>
<br>
[click]<br>
And once you’ve uploaded a photo, we can’t lose it.<br>
<br>
These **non-functional requirements** shape the architecture,<br>
from how much capacity we need<br>
to how we handle failures.
-->

---
section: From requirements to architecture
clicks: 3
---

# Which parts does each feature need?

<div class="stage ledger">
  <div v-for="(row,i) in [['Upload a photo','POST /photos','storage','Object storage'],['Follow a user','POST /follows'],['Like a post','POST /likes'],['View the feed','GET /feed','cache','Optional cache']]" :key="row[1]" class="entry focusable" :class="{ quiet: $clicks !== i }" style="grid-template-columns: 196px 202px 1fr; padding: 14px 0">
    <b>{{ row[0] }}</b>
    <span class="sc-mono accent" style="font-size: 22px">{{ row[1] }}</span>
    <div class="flex items-center gap-3" style="font-size: 20px">
      <span style="color: var(--sc-app)">App server</span>
      <span class="highlight">Database</span>
      <span v-if="row[2]" :style="{ color: 'var(--sc-' + row[2] + ')' }">{{ row[3] }}</span>
    </div>
  </div>
</div>

<!--
Let’s look at the A P I for those features.<br>
For uploads, we send a post request to slash photos.<br>
That involves the app server, database and object storage.<br>
<br>
[click]<br>
To follow someone, we post to slash follows.<br>
The app server talks to the database.<br>
<br>
[click]<br>
Same two components for a like.<br>
We post to slash likes.<br>
<br>
[click]<br>
For the feed, we send a get request to slash feed.<br>
A cache could speed that up.<br>
<br>
Before we pick technologies, though,<br>
how many writes do we expect?<br>
Does traffic spike?<br>
Which jobs can run asynchronously?<br>
Let those answers guide the choice of components.
-->

---
section: One possible architecture
clicks: 6
---

# Inside the photo app

<PhotoArchitecture :step="$clicks" />

<!--
Here’s one way to put them together.<br>
The client needs a network address.<br>
D N S translates the domain name into that address.<br>
<br>
[click]<br>
The client sends a request to the load balancer.<br>
It spreads requests across the app servers,<br>
where the main logic runs.<br>
<br>
[click]<br>
The database holds structured data, including photo metadata.<br>
The big files, the photos themselves, go into object storage.<br>
<br>
[click]<br>
A cache speeds up repeated reads.<br>
<br>
[click]<br>
Remember the people far from our server?<br>
A C D N brings photos and other static content<br>
closer to them.<br>
<br>
[click]<br>
Slow jobs can go on a message queue.<br>
Background workers pick them up,<br>
so you don’t have to wait.<br>
<br>
[click]<br>
Other designs could work, too.<br>
Your requirements tell you which parts to use<br>
and how to connect them.
-->

---
section: Write path
clicks: 4
---

# You upload a photo

<PhotoFlow :step="$clicks" />

<!--
Let’s follow your upload.<br>
The request goes through the load balancer<br>
to one of the app servers.<br>
<br>
[click]<br>
The server saves the metadata in the database.<br>
That’s the owner, the caption and the timestamp.<br>
<br>
[click]<br>
Then it creates a pre-signed upload U R L<br>
and sends it back to your device.<br>
<br>
Where do the actual bytes go?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
Straight from your device to object storage.<br>
<br>
Sending that whole file through the app server<br>
would use up bandwidth and other resources.<br>
That could slow down other people’s requests.<br>
<br>
[click]<br>
What about making thumbnails or updating the feed?<br>
The app server puts those jobs on the queue.<br>
A worker handles them in the background,<br>
so you don’t have to wait.
-->

---
section: Read path
clicks: 5
---

# You open the feed

<PhotoFlow feed :step="$clicks" />

<!--
Now you open your feed.<br>
The app server checks the cache for the list of posts.<br>
<br>
[click]<br>
If it’s there, that’s a **cache hit**.<br>
You get the list right away.<br>
We never touched the database.<br>
<br>
[click]<br>
If it’s missing, that’s a **cache miss**.<br>
The app server reads the posts from the database.<br>
<br>
[click]<br>
As it sends you the list,<br>
it also caches a copy to speed up the next read.<br>
<br>
[click]<br>
So far you’ve got the posts and the image addresses.<br>
Getting the photos is a separate step.<br>
Your device uses those U R Ls<br>
to load the photos from the C D N.<br>
<br>
[click]<br>
The C D N fetches files from object storage as needed.<br>
With photos nearby, you don’t have to go<br>
all the way back to storage every time.
-->

---
section: Component choices
clicks: 3
---

# What problem does each part solve?

<div class="stage ledger">
  <div v-for="(row,i) in [['cdn','CDN','Faster photo downloads'],['queue','Message queue','Slow jobs can wait until after the request'],['cache','Cache','Fewer repeated database reads'],['storage','Object storage','Room for a growing collection of large files']]" :key="row[0]" class="entry focusable" :class="{ quiet: $clicks !== i }" style="grid-template-columns: 58px 214px 1fr; padding: 11px 0">
    <svg viewBox="0 0 56 56" width="54">
      <ScGlyph v-if="i" :kind="row[0]" :x="28" :y="28" :scale=".9" />
      <g v-else fill="none" stroke="#5eead4" stroke-width="2">
        <circle cx="28" cy="28" r="23" />
        <ellipse cx="28" cy="28" rx="11" ry="23" />
        <path d="M7 20H49M7 36H49" />
      </g>
    </svg>
    <strong :style="{ color: i ? 'var(--sc-' + row[0] + ')' : 'var(--sc-lb)' }">{{ row[1] }}</strong>
    <div>{{ row[2] }}</div>
  </div>
</div>

<!--
Why did we include a C D N?<br>
So people far away can download photos faster.<br>
<br>
[click]<br>
The queue moves slow work off the request path.<br>
<br>
[click]<br>
The cache saves repeated trips to the database.<br>
<br>
[click]<br>
And object storage gives us room for large files<br>
as the photo collection grows.<br>
<br>
Every part needs a reason to be there.<br>
Change the requirements,<br>
and you might choose a different combination.
-->

---
section: Design qualities
clicks: 2
---

# Can the app grow and keep working?

<div class="stage ledger">
  <div class="entry focusable" :class="{ quiet: $clicks > 0 }">
    <strong>Scalability</strong><span>More users, more traffic and more data</span>
  </div>
  <div class="entry focusable" :class="{ quiet: $clicks !== 1 }">
    <strong style="color: var(--sc-lb)">Availability</strong><span>People can still use the app when a part fails.</span>
  </div>
  <div class="entry focusable" :class="{ quiet: $clicks !== 2 }">
    <strong style="color: var(--sc-worker)">Reliability</strong><span>The app works correctly. It keeps data intact without losing or duplicating it.</span>
  </div>
</div>

<!--
Seven qualities help us judge that design.<br>
Our app grew from a few thousand users to millions.<br>
Can it handle the extra traffic and data?<br>
That’s **scalability**.<br>
<br>
[click]<br>
Can you still use it if a server crashes?<br>
That’s **availability**.<br>
<br>
[click]<br>
And does it work correctly?<br>
You might get into the app just fine,<br>
but did it save your photo properly?<br>
**Reliability** means we don’t lose, duplicate or corrupt data.
-->

---
section: Design qualities
clicks: 3
---

# How well does the system run?

<div class="stage ledger">
  <div class="entry focusable" :class="{ quiet: $clicks !== 0 }">
    <strong style="color: var(--sc-db)">Performance</strong><span>Latency and throughput</span>
  </div>
  <div class="entry focusable" :class="{ quiet: $clicks !== 1 }">
    <strong style="color: var(--sc-app)">Consistency</strong><span>A shared, up-to-date view of the data</span>
  </div>
  <div class="entry focusable" :class="{ quiet: $clicks !== 2 }">
    <strong style="color: var(--sc-queue)">Maintainability</strong><span>How easily the team can run, debug, update and extend the app</span>
  </div>
  <div class="entry focusable" :class="{ quiet: $clicks !== 3 }">
    <strong style="color: var(--sc-storage)">Cost</strong><span>Meeting the requirements without wasting resources</span>
  </div>
</div>

<!--
Our feed target of under two hundred milliseconds<br>
is about latency, how long you wait.<br>
Performance also includes throughput.<br>
How much work can the system do in a given time?<br>
<br>
[click]<br>
Then there’s consistency.<br>
Do people see the same up-to-date information?<br>
<br>
[click]<br>
Think about the team, too.<br>
How easily can they run, debug, update and extend the app?<br>
That’s maintainability.<br>
<br>
[click]<br>
And what does it all cost?<br>
Can we meet our requirements without wasting resources?
-->

---
section: Trade-offs
clicks: 3
---

# What do we gain, and at what cost?

<div class="stage compare">
  <div class="stack">
    <svg width="86" height="66"><ScGlyph kind="cache" :x="33" :y="33" :scale="1.1" /></svg>
    <strong style="font-size: 30px; color: var(--sc-cache)">Cache</strong>
    <div>Faster reads and less work<br>for the database</div>
    <div class="rule"></div>
    <div :style="{ visibility: $clicks >= 1 ? 'visible' : 'hidden' }">Cached data can fall behind<br>the latest change.</div>
  </div>
  <div class="stack">
    <svg width="156" height="66"><ScGlyph v-for="x in [33,111]" :key="x" kind="db" :x="x" :y="33" :scale="1.1" /></svg>
    <strong class="highlight" style="font-size: 30px">Replicas and redundancy</strong>
    <div :style="{ visibility: $clicks >= 2 ? 'visible' : 'hidden' }">Better performance and<br>higher availability</div>
    <div class="rule"></div>
    <div :style="{ visibility: $clicks >= 3 ? 'visible' : 'hidden' }">Extra copies cost more and<br>take more work to manage.</div>
  </div>
</div>

<!--
No design is best at everything.<br>
Take the cache.<br>
Reads get faster, and the database does less work.<br>
<br>
[click]<br>
But if the data just changed,<br>
the cached copy might still show the old value.<br>
That’s **stale data**.<br>
<br>
[click]<br>
Keeping replicas can improve performance.<br>
That redundancy can also keep the app available<br>
if one copy goes down.<br>
<br>
[click]<br>
Those copies cost money and take more work to manage.<br>
<br>
Which trade-off makes sense?<br>
It depends on which requirements matter most.
-->

---
section: Growing the system
clicks: 3
---

# When should we add a component?

<div class="stage stack" style="align-items: stretch">
  <div class="ledger">
    <div v-for="(row,i) in [['Database overloaded by reads','Cache or read replicas'],['Photos load slowly','CDN'],['Background work delays requests','Message queue']]" :key="i" class="entry focusable" style="grid-template-columns: 412px 80px 1fr" :class="{ quiet: $clicks < 3 && $clicks !== i }">
      <span>{{ row[0] }}</span>
      <svg viewBox="0 0 72 26" width="64"><ScArrow :points="[[3,13],[68,13]]" color="#f4c14a" :flow="i === $clicks" /></svg>
      <b class="accent">{{ row[1] }}</b>
    </div>
  </div>
  <div v-if="$clicks === 3" class="arrive highlight" style="font-size: 28px">Meet today’s needs and leave room to grow.</div>
</div>

<!--
Would you add all of that on day one?<br>
Real systems tend to grow as we hit bottlenecks.<br>
<br>
Start simple.<br>
If reads overwhelm the database,<br>
consider a cache or read replicas.<br>
<br>
[click]<br>
If people wait too long for photos,<br>
a C D N could help.<br>
<br>
[click]<br>
If background work holds up the response,<br>
we could add a message queue.<br>
<br>
[click]<br>
Add these too early<br>
and the app gets harder to run and debug.<br>
You’re paying for complexity you don’t need yet.<br>
<br>
Meet today’s needs and leave room to grow.
-->

---
section: Everyday engineering
clicks: 2
---

# One Like button, three decisions

<div class="stage">
  <PhotoPost liked style="width: 258px; margin-left: 35px" />
  <div class="stack" style="width: 506px" :key="$clicks">
    <div class="caption">Decision {{ $clicks + 1 }} of 3</div>
    <b class="arrive" style="font-size: 34px; line-height: 1.15">{{ ['Cache the like count?', 'Update synchronously or use a queue?', 'What if the post goes viral?'][$clicks] }}</b>
    <div class="arrive accent">{{ ['Reads are much more frequent than writes. A cache speeds them up.', 'A queue lets us respond sooner.', 'Extra servers can handle the sudden spike in traffic.'][$clicks] }}</div>
    <div class="rule"></div>
    <div class="arrive">{{ ['The count may be briefly out of date.', 'The team has more components to run and monitor.', 'More servers raise infrastructure costs.'][$clicks] }}</div>
  </div>
</div>

<!--
Even a small backend feature involves system design.<br>
You don’t have to be a senior architect<br>
building a huge system from scratch.<br>
<br>
Take this little heart.<br>
Should we cache the like count?<br>
Here, people read it far more often than they change it.<br>
I’d cache it if a slightly outdated count<br>
is okay for a moment.<br>
<br>
[click]<br>
When you tap the heart, do we update synchronously<br>
or put the update on a queue?<br>
A queue lets us respond sooner,<br>
but we’ve got more to run and monitor.<br>
<br>
[click]<br>
What if the photo goes viral?<br>
We could add servers to handle the spike.<br>
That would raise our infrastructure bill.<br>
<br>
Three trade-offs, just for a Like button.
-->

---
section: System design interviews
clicks: 1
---

# How would you design this app?

<div class="stage">
  <div class="stack" style="width: 380px">
    <div class="caption">Typical interview length</div>
    <div class="display highlight" style="font-size: 84px">45–60</div>
    <div style="font-size: 34px">minutes</div>
  </div>
  <div class="stack" style="width: 432px" :key="$clicks">
    <div class="accent">{{ $clicks ? 'What the interviewer listens for' : 'Open-ended design prompts' }}</div>
    <div class="rule"></div>
    <div v-for="item in ($clicks ? ['How you reason', 'How clearly you explain a decision', 'Which trade-offs you consider'] : ['A URL shortener', 'A chat app', 'A photo-sharing app'])" :key="item" class="arrive">{{ item }}</div>
  </div>
</div>

<!--
That reasoning matters in software engineering interviews, too.<br>
You often get forty-five to sixty minutes<br>
for an open-ended design problem.<br>
<br>
It could be a U R L shortener,<br>
a chat app or our photo-sharing app.<br>
<br>
[click]<br>
In an algorithm interview, you might write code<br>
to pass a set of tests.<br>
Here, you’re talking through a design.<br>
Several designs could work.<br>
<br>
The interviewer wants to follow your thinking.<br>
Can you explain your choices clearly,<br>
including what you give up with each one?
-->

---
section: System design interviews
clicks: 3
---

# How to talk through a design

<div class="stage" style="align-items: stretch">
  <div class="stack" style="gap: 23px">
    <div v-for="(label,i) in ['Clarify requirements','Estimate scale','Sketch the design','Explore key details']" :key="label" class="focusable" :class="{ quiet: $clicks !== i, accent: $clicks === i }">
      <span class="sc-mono" style="margin-right: 20px; font-size: 21px">0{{ i + 1 }}</span><b>{{ label }}</b>
    </div>
  </div>
  <div class="stack" style="width: 474px; padding-left: 46px; border-left: 1px solid #35506b">
    <div :key="$clicks" class="arrive" style="font-size: 32px; line-height: 1.25">{{ ['Which features and targets do we agree on?', 'How many users and requests per second? How much storage?', 'Which components do we need, and how do they connect?', 'Where should we go deeper? Data flow, caching, database design or failures?'][$clicks] }}</div>
    <div class="highlight">Explain each choice and its trade-offs.</div>
  </div>
</div>

<!--
I’d start by agreeing with the interviewer<br>
on the core features and non-functional targets.<br>
<br>
[click]<br>
Then estimate the scale.<br>
How many users?<br>
How many requests per second?<br>
How much storage?<br>
Even rough numbers help you see<br>
where the pressure is likely to be.<br>
<br>
[click]<br>
Sketch a high-level design on the board.<br>
Show the main components and how they connect.<br>
<br>
[click]<br>
Now spend time on the parts that matter most.<br>
Maybe it’s database design, your caching strategy,<br>
how the data moves or what happens during a failure.<br>
<br>
Think out loud through all four steps.<br>
Explain each decision and its trade-offs as you go.
-->

---
section: Building blocks
clicks: 1
---

# How to approach an unfamiliar system

<div class="stage stack" style="gap: 18px">
  <svg width="880" viewBox="0 0 880 148">
    <text x="0" y="82" fill="#7dd3fc" font-weight="600">Requirements</text>
    <ScArrow :points="[[175,74],[236,74]]" color="#7dd3fc" flow />
    <ScGlyph v-for="(kind,i) in ['lb','cache','db','storage','queue']" :key="kind" :kind="kind" :x="280 + i*75" :y="74" />
    <ScArrow :points="[[625,74],[686,74]]" color="#5eead4" flow />
    <text x="789" y="68" text-anchor="middle" fill="#5eead4" font-weight="600">A design you</text>
    <text x="789" y="98" text-anchor="middle" fill="#5eead4" font-weight="600">can explain</text>
  </svg>
  <div class="rule"></div>
  <div v-if="!$clicks" style="font-size: 29px">How does each component work?</div>
  <div v-else class="arrive" style="font-size: 29px">What does it solve, and what does it cost?</div>
</div>

<!--
You don’t need to memorize a famous app’s architecture.<br>
What if the interviewer changes the requirements?<br>
Or your team faces an unfamiliar problem?<br>
<br>
That diagram can only take you so far.<br>
Get to know the building blocks.<br>
How does each one work?<br>
<br>
[click]<br>
What problem does it solve?<br>
What trade-offs come with it?<br>
<br>
Think of them as tools in a toolbox.<br>
Start with the new requirements and pick the tools that fit.<br>
Step by step, you get a design you can defend.
-->

---
section: Your design choice
---

<div class="stage">
  <div class="stack" style="width: 550px">
    <h1 style="font-size: 49px; line-height: 1.2">Which requirement<br>would shape your<br><span class="accent">first design decision?</span></h1>
    <div class="caption" style="font-size: 24px">A feed under 200 ms, access during a server failure, or keeping every photo safe?</div>
  </div>
  <PhotoPost style="width: 240px; margin-right: 28px" />
</div>

<!--
Try that with our photo app.<br>
If you were designing it yourself,<br>
which requirement would shape your very first decision?<br>
[Pause for a moment.]
-->

---
section: Recap
---

# System design starts with requirements

<div class="stage stack" style="gap: 22px">
  <div class="flex items-center justify-between w-full">
    <PhotoPost style="width: 149px" />
    <div style="width: 268px">
      <div class="caption">A few thousand users</div>
      <strong style="font-size: 31px">One server</strong>
      <div style="font-size: 22px; margin-top: 12px">App code, database<br>and photos together</div>
    </div>
    <svg width="72" height="64"><ScArrow :points="[[1,32],[68,32]]" color="#f4c14a" :width="3" /></svg>
    <div style="width: 305px">
      <div class="caption">10 million daily users</div>
      <strong class="accent" style="font-size: 31px">Multiple components</strong>
      <div style="font-size: 22px; margin-top: 12px">App servers, storage and<br>a database work together</div>
    </div>
  </div>
  <div class="rule"></div>
  <div style="font-size: 26px; text-align: center">Choose the components, connect them and trace the data.<br><b class="highlight">Weigh the trade-offs against the app’s needs.</b></div>
</div>

<!--
For a few thousand users,<br>
one server could run our whole photo app.<br>
At ten million daily users,<br>
what mattered was how the parts worked together.<br>
<br>
That’s system design.<br>
Start with what people need.<br>
Choose the components, decide how they’ll communicate<br>
and follow the data between them.<br>
<br>
Together, those parts have to handle real traffic,<br>
growth and failures.<br>
Your requirements guide the trade-offs you make.<br>
<br>
Take care!
-->

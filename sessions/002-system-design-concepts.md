---
theme: default
title: Core Concepts of System Design
info: |
  System design concepts for interviews and real systems.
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
duration: 29min
timer: countdown
defaults:
  layout: video
seoMeta:
  ogTitle: Core Concepts of System Design
  ogDescription: How system design concepts guide decisions in interviews and real systems
layout: video
---

<ConceptMap cover />

<!--
Hi, I’m Alireza.<br>
Today, I want to talk about the core concepts of system design.<br>
<br>
Let’s say you’re in a system design interview.<br>
You’re designing an app where people read data<br>
much more often than they change it.<br>
<br>
Where would you start?<br>
<br>
If you’ve just started learning system design,<br>
you’ve probably heard dozens of names for different tools.<br>
It’s hard to tell which ones matter here.<br>
<br>
You run into the same few problems over and over,<br>
both in interviews and on real projects.<br>
And once you recognize the problem,<br>
it’s much easier to see which tools might help.<br>
<br>
So I’d start with the problem each concept helps us solve.<br>
That way, you can see where each one fits<br>
without having to learn how to implement every tool.
-->

---
section: The big picture
clicks: 7
---

# What problems do we need to solve?

<ConceptMap :step="$clicks" />

<!--
Start with just two machines.<br>
Before one can ask the other for anything,<br>
it has to find it.<br>
That’s the networking part.<br>
<br>
[click]<br>
Once they can talk, they need to agree<br>
on what a request looks like<br>
and what comes back.<br>
That’s where APIs come in.<br>
<br>
[click]<br>
The app needs somewhere to keep the data,<br>
and that choice depends on how we use it.<br>
<br>
[click]<br>
In our app, reads are much more common than writes.<br>
How can we make those reads faster?<br>
<br>
[click]<br>
As traffic picks up and the data grows,<br>
we have to figure out how to scale.<br>
<br>
[click]<br>
And when the work spans several machines,<br>
we’ve got some trade-offs to make,<br>
especially if those machines lose contact.<br>
<br>
[click]<br>
By the time the system gets large,<br>
even keeping all the pieces organized takes some thought.<br>
That’s what the architecture patterns are for.<br>
<br>
[click]<br>
Even in a system that big,<br>
a request still starts with those two machines.
-->

---
section: Networking
clicks: 4
---

# How do machines communicate?

<ConceptFrame group="Connect" :step="$clicks" />

<!--
Every request in a distributed system<br>
depends on the network.<br>
<br>
[click]<br>
Before your browser can send a request,<br>
it needs to find the right server.<br>
<br>
[click]<br>
On the web, there’s also a protocol<br>
for the exchange itself.<br>
<br>
[click]<br>
A request can pass through other machines along the way,<br>
and all of that takes time.<br>
<br>
[click]<br>
Let’s follow one request and see how those pieces fit.
-->

---
section: Networking
clicks: 7
---

# How does a browser find the server?

<ConceptFrame group="Connect">
  <ConceptNetwork topic="dns" :step="$clicks" />
</ConceptFrame>

<!--
In the **client–server model**, your browser is the client.<br>
A mobile app could be the client too.<br>
It sends a request, and the server sends back a response.<br>
<br>
[click]<br>
To reach that server, we need its IP address.<br>
That’s how we identify the machine on this network.<br>
<br>
[click]<br>
It’s a lot easier to remember example dot com<br>
than that whole string of numbers.<br>
DNS translates that name into an IP address.<br>
<br>
[click]<br>
Your browser first checks its own cache.<br>
It might already have the address.<br>
<br>
[click]<br>
If it doesn’t, it asks a DNS resolver.<br>
<br>
[click]<br>
The resolver might have to ask a few more servers.<br>
It starts with a root server.<br>
That points it to the server for the top-level domain,<br>
which points it to the authoritative server for that domain.<br>
<br>
[click]<br>
Once it gets the address,<br>
the resolver can cache it for future requests<br>
and send it back to the browser.<br>
<br>
[click]<br>
With the address in hand,<br>
the browser can connect directly to the server.
-->

---
section: Networking
clicks: 4
---

# What’s in an HTTP exchange?

<ConceptFrame group="Connect">
  <ConceptNetwork topic="http" :step="$clicks" />
</ConceptFrame>

<!--
Those requests and responses on the web<br>
follow a protocol called HTTP.<br>
In HTTP one point one, you can read<br>
the method, the headers and the status line as text.<br>
<br>
[click]<br>
One detail that really helps us scale is that<br>
HTTP is **stateless** by default.<br>
The server doesn’t have to remember your last request<br>
to understand this one.<br>
<br>
[click]<br>
If we do need to remember something about you,<br>
we can use cookies, tokens or sessions.<br>
<br>
[click]<br>
The method tells the server what you want to do.<br>
You’ll see GET, POST, PUT and DELETE all the time.<br>
<br>
[click]<br>
The status code tells you how it went.<br>
Two hundred means okay.<br>
Four oh four means the server couldn’t find it.<br>
Five hundred means something went wrong on the server.
-->

---
section: Networking
clicks: 5
---

# How HTTPS protects the exchange

<ConceptFrame group="Connect">
  <ConceptNetwork topic="tls" :step="$clicks" />
</ConceptFrame>

<!--
When you see HTTPS,<br>
that’s HTTP running over TLS.<br>
It encrypts the data while it’s in transit.<br>
<br>
[click]<br>
Before we send the actual request,<br>
the client starts a TLS handshake.<br>
<br>
[click]<br>
The server replies and provides its certificate.<br>
<br>
[click]<br>
The client checks that certificate.<br>
As part of the handshake,<br>
the two sides agree on keys for this session.<br>
<br>
[click]<br>
That setup takes a little extra time.<br>
Now the client can send the encrypted HTTP request,<br>
<br>
[click]<br>
and the response comes back encrypted too.
-->

---
section: Networking
clicks: 2
---

# Who does the proxy act for?

<ConceptFrame group="Connect">
  <ConceptNetwork topic="proxies" :step="$clicks" />
</ConceptFrame>

<!--
Often there’s another machine in the middle.<br>
Look at the request on the left.<br>
<br>
A **forward proxy** sends it on your behalf.<br>
That can hide your identity from the server.<br>
You might use one for privacy or to filter content.<br>
<br>
[click]<br>
On the right, the client talks to a **reverse proxy**.<br>
The actual servers are hidden behind it.<br>
<br>
We use these a lot in system design.<br>
A reverse proxy can route requests,<br>
handle the secure connection through SSL termination,<br>
cache responses, compress data<br>
and balance the load across servers.<br>
<br>
[click]<br>
Either way, the request takes another hop.<br>
That’s part of the time you spend waiting.
-->

---
section: Networking
clicks: 5
---

# Where does the time go?

<ConceptFrame group="Connect">
  <ConceptNetwork topic="latency" :step="$clicks" />
</ConceptFrame>

<!--
Start the clock when you send the request.<br>
Stop it when you get the response.<br>
That whole round trip is the **latency** you experience.<br>
<br>
[click]<br>
Some of that time goes into covering the distance<br>
between you and the server.<br>
<br>
[click]<br>
There’s also the time it takes to convert the data<br>
into a form we can send.<br>
That’s serialization.<br>
<br>
[click]<br>
The server needs time to process your request.<br>
<br>
[click]<br>
And if it’s busy,<br>
your request may spend time waiting in a queue<br>
before the server even gets to it.<br>
<br>
[click]<br>
All of that adds up.<br>
To bring the wait down,<br>
we might use a content delivery network, or CDN,<br>
cache the data, or run the service<br>
in a region closer to you.
-->

---
section: Communication
clicks: 3
---

# How do applications exchange data?

<ConceptFrame group="Communicate" :step="$clicks" />

<!--
We can get a request to the server now.<br>
But how do we know what to ask for?<br>
<br>
[click]<br>
The two applications need a contract.<br>
With REST and GraphQL, for example,<br>
the client asks for data and gets a response.<br>
<br>
[click]<br>
Sometimes we need updates in real time,<br>
or we want to hear about an event<br>
as soon as it happens.<br>
<br>
[click]<br>
Whichever way we do it,<br>
both sides need to know what to expect.
-->

---
section: Communication
clicks: 5
---

# How much data does the client need?

<ConceptFrame group="Communicate">
  <ConceptComparison topic="api" :step="$clicks" />
</ConceptFrame>

<!--
Think of an **API** as a restaurant menu.<br>
You know what you can order<br>
and what you’ll get back.<br>
You don’t need to know how the kitchen works.<br>
<br>
That’s what an API does for two pieces of software.<br>
<br>
[click]<br>
REST and GraphQL are popular choices here.<br>
<br>
With REST, each resource has its own address.<br>
The standard HTTP methods fit the operations<br>
we call CRUD.<br>
Create, read, update and delete.<br>
<br>
[click]<br>
Say you want a user’s name and the IDs of their orders.<br>
Here we send a GET request for user one twenty-three,<br>
then another one for that user’s orders.<br>
<br>
REST is simple, it’s stateless,<br>
and it works well with caching.<br>
For most designs, I’d start there.<br>
<br>
[click]<br>
Look at how the GraphQL query on the right<br>
asks for just the name and the order IDs.<br>
We can get both in one trip.<br>
<br>
That cuts down on extra requests<br>
and on **overfetching**,<br>
where we get more data than we need.<br>
<br>
[click]<br>
The server has more work to do, though.<br>
The resolvers that fetch those fields get more complicated.<br>
Caching gets harder too,<br>
and deeply nested queries can be slow.<br>
<br>
[click]<br>
So I’d want a good reason to pay that cost.<br>
How much flexibility does the client really need<br>
when it asks for data?
-->

---
section: Communication
clicks: 4
---

# How do updates reach you?

<ConceptFrame group="Communicate">
  <ConceptComparison topic="updates" :step="$clicks" />
</ConceptFrame>

<!--
If you’re in a chat,<br>
you want messages to show up as people send them.<br>
<br>
With a **WebSocket**, we start with an HTTP request<br>
and upgrade to a connection that stays open.<br>
Either side can send data at any time.<br>
<br>
[click]<br>
That works well for live scores too,<br>
or for people editing the same document together.<br>
<br>
Those open connections have state.<br>
That makes them harder to scale<br>
than ordinary HTTP requests.<br>
<br>
[click]<br>
When we connect two systems, though,<br>
we might only care about one particular event.<br>
<br>
We could keep asking, “Has it happened yet?”<br>
That’s polling.<br>
<br>
With a **webhook**, we give the other system<br>
a URL to call.<br>
When the event happens, it sends us an HTTP POST.<br>
<br>
[click]<br>
A message could get lost, or arrive twice.<br>
So we need to log events, plan for retries<br>
and make sure handling the same message twice<br>
doesn’t repeat the effect.<br>
That last part is called idempotency.<br>
<br>
[click]<br>
For chat, we kept a channel open both ways.<br>
For the webhook, the event itself triggered the call.
-->

---
section: Data storage
clicks: 3
---

# How do we store data?

<ConceptFrame group="Store" :step="$clicks" />

<!--
Think back to that app with all those reads.<br>
Choosing where to keep the data<br>
is one of the biggest decisions in the design.<br>
<br>
[click]<br>
There’s no single best database for every job.<br>
It depends on what we store<br>
and how we’re going to use it.<br>
<br>
[click]<br>
And if we’re storing a large file,<br>
we might keep the file itself outside the database.<br>
<br>
[click]<br>
Let’s start with the data we want to keep<br>
in the database.
-->

---
section: Data storage
clicks: 4
---

# Which database fits the data?

<ConceptFrame group="Store">
  <ConceptComparison topic="stores" :step="$clicks" />
</ConceptFrame>

<!--
I’d start with the data model<br>
and the way the app reads and writes that data.<br>
<br>
For structured data with relationships between tables,<br>
a relational database like Postgres or MySQL is a good fit.<br>
<br>
[click]<br>
If the structure varies from one document to another,<br>
a document database like MongoDB gives us more flexibility.<br>
<br>
[click]<br>
When we’ve got a key<br>
and we need the value for that key quickly,<br>
we might use Redis or DynamoDB.<br>
<br>
[click]<br>
And if it’s the relationships themselves that get complicated,<br>
a graph database like Neo four jay can help.<br>
<br>
[click]<br>
So even before we pick a product,<br>
we’ve narrowed the choice down by how we’ll use the data.
-->

---
section: Data storage
clicks: 3
---

# SQL or NoSQL?

<ConceptFrame group="Store">
  <ConceptComparison topic="database" :step="$clicks" />
</ConceptFrame>

<!--
That’s also how I’d approach the choice<br>
between SQL and NoSQL.<br>
<br>
[click]<br>
If the structure is clear up front<br>
and I need strong data integrity with ACID transactions,<br>
I’d lean toward SQL.<br>
Especially if I’m doing complex joins across related tables.<br>
<br>
[click]<br>
But say the structure keeps changing<br>
and scaling across machines is a priority.<br>
If eventual consistency is okay for this app,<br>
I’d also look at NoSQL.<br>
<br>
[click]<br>
In practice, you’ll see plenty of systems that use both.
-->

---
section: Data storage
---

# Where do we keep large files?

<ConceptFrame group="Store">
  <ConceptStorage topic="blob" :step="$clicks" />
</ConceptFrame>

<!--
What about a large file,<br>
like a photo, a video or a document?<br>
We can keep the file itself out of the database.<br>
<br>
We put it in **blob storage**,<br>
also called object storage.<br>
The database just holds the URL that points to it.
-->

---
section: Faster reads
clicks: 4
---

# How do we make reads faster?

<ConceptFrame group="Optimize" :step="$clicks" />

<!--
We’ve looked at where to keep the data.<br>
Now think about how often our app reads it.<br>
<br>
[click]<br>
Even with the same database,<br>
the way we organize the data<br>
can make a big difference to read speed.<br>
<br>
[click]<br>
And for data people ask for all the time,<br>
we can keep a copy in fast memory.<br>
<br>
[click]<br>
There’s also the distance between users and servers.<br>
A CDN can help with that.<br>
<br>
[click]<br>
Where we keep the data and how we arrange it<br>
can both affect how quickly we serve it.<br>
Let’s start with a single row.
-->

---
section: Faster reads
clicks: 5
---

# How do we speed up a database read?

<ConceptFrame group="Optimize">
  <ConceptStorage topic="rows" :step="$clicks" />
</ConceptFrame>

<!--
Suppose we’re looking for row one forty-two.<br>
Without a useful index, the database may have to<br>
go through the table row by row.<br>
That’s a full table scan.<br>
<br>
[click]<br>
With an **index**, often a B-tree,<br>
it can narrow the search down<br>
and go straight to the row we want.<br>
<br>
So why wouldn’t we put an index on every column?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
Think about what happens when you add a row<br>
or change a value we’ve indexed.<br>
The database has to update the index too.<br>
Each index takes up space,<br>
and that extra work can slow down writes.<br>
<br>
[click]<br>
There’s another way to speed up a read.<br>
Look at this wide users table.<br>
We can split the columns into groups<br>
based on which ones we use together.<br>
<br>
Here we’ve separated profile information,<br>
authentication and billing.<br>
That’s **vertical partitioning**.<br>
<br>
[click]<br>
Queries can run faster,<br>
we can isolate sensitive information,<br>
and we can tune each part separately.<br>
<br>
[click]<br>
The index helps us find a row.<br>
The split changes which columns we keep together.
-->

---
section: Faster reads
clicks: 2
---

# What belongs in the database?

<ConceptFrame group="Optimize">
  <ConceptStorage topic="copies" :step="$clicks" />
</ConceptFrame>

<!--
Sometimes the expensive part of a read<br>
is joining the same tables again and again.<br>
<br>
With **denormalization**, we deliberately copy a few fields<br>
so we can skip some of those joins.<br>
That can work well when reads far outnumber writes.<br>
<br>
[click]<br>
But if one of those values changes,<br>
we’ve got more than one copy to update.<br>
Keeping them in sync makes writes more complicated.<br>
<br>
[click]<br>
So we might keep an extra copy of a field<br>
to speed up a read,<br>
and keep just a reference to a large file.
-->

---
section: Faster reads
clicks: 4
---

# What happens on a cache miss?

<ConceptFrame group="Optimize">
  <ConceptStorage topic="cache" :step="$clicks" />
</ConceptFrame>

<!--
For the reads we do over and over,<br>
one of the biggest improvements can come from caching.<br>
<br>
In the **cache-aside** pattern,<br>
the app looks in the cache first.<br>
<br>
[click]<br>
If the data isn’t there, that’s a cache miss.<br>
The app has to ask the database for it.<br>
<br>
[click]<br>
Once the database sends the data back,<br>
<br>
[click]<br>
the app puts a copy in the cache<br>
so it’s there for the next read.<br>
<br>
[click]<br>
The hard part is knowing<br>
when we can’t use that copy anymore.<br>
That’s cache invalidation.<br>
<br>
We can set a time limit on a cached entry,<br>
called its time to live, or T T L.<br>
How we handle writes matters too.<br>
Two policies you’ll hear about are write-through and write-behind.
-->

---
section: Faster reads
clicks: 4
---

# Serving files closer to users

<ConceptFrame group="Optimize">
  <ConceptDistribution topic="cdn" :step="$clicks" />
</ConceptFrame>

<!--
We can cache files too.<br>
Even when the network’s working,<br>
the file you want might be a long way away.<br>
<br>
A **content delivery network** caches static files and media<br>
on servers near users around the world.<br>
Your request goes to one of those edge servers.<br>
<br>
[click]<br>
The first time around, it might be a cache miss.<br>
Then the edge asks the origin for the file.<br>
<br>
[click]<br>
When the file comes back,<br>
the edge keeps a copy<br>
<br>
[click]<br>
and sends the file to you.<br>
<br>
[click]<br>
Now someone else in your region asks for the same file.<br>
This time the edge already has it,<br>
so they can get it much faster.
-->

---
section: Scaling
clicks: 4
---

# How do we handle more traffic and data?

<ConceptFrame group="Scale" :step="$clicks" />

<!--
Let’s say the app takes off.<br>
More people are using it,<br>
traffic is up and we’ve got more data to store.<br>
<br>
[click]<br>
Do we need a more powerful machine,<br>
or do we need more machines?<br>
<br>
[click]<br>
If we run the app on several servers,<br>
we’ll need to share the traffic between them.<br>
<br>
[click]<br>
And the database has to keep up too.<br>
We might need copies of the data,<br>
or we might need to split it up.<br>
<br>
[click]<br>
That’s why we need a plan for both layers<br>
as we go from one machine to several.
-->

---
section: Scaling
clicks: 5
---

# Scale up or scale out?

<ConceptFrame group="Scale">
  <ConceptComparison topic="scale" :step="$clicks" />
</ConceptFrame>

<!--
We can upgrade the machine we have,<br>
or we can add more machines.<br>
<br>
[click]<br>
Early on, it’s tempting to give the machine<br>
more CPU power and more memory.<br>
<br>
That’s **vertical scaling**, or scaling up.<br>
It’s simple, and we don’t have to rewrite our code<br>
or change the architecture.<br>
<br>
[click]<br>
Eventually we’ll hit a hardware limit.<br>
And even with all those upgrades,<br>
that machine is still a single point of failure.<br>
If it goes down, the whole system goes with it.<br>
<br>
[click]<br>
That’s why large systems often **scale out**.<br>
We add more machines.<br>
With horizontal scaling, we’re no longer limited<br>
by what we can fit in one box.<br>
We can tolerate failures better too.<br>
<br>
[click]<br>
There’s more to manage, though.<br>
For these app servers to be interchangeable,<br>
we need them to be stateless.<br>
<br>
If your session only lives in one server’s memory,<br>
the others can’t use it.<br>
So we move it into a shared session store.<br>
<br>
[click]<br>
An upgrade buys us time.<br>
Adding machines gives us more room to grow,<br>
as long as we can share the work.
-->

---
section: Scaling
clicks: 7
---

# Sharing traffic and data

<ConceptFrame group="Scale">
  <ConceptDistribution topic="traffic" :step="$clicks" />
</ConceptFrame>

<!--
For the app servers,<br>
a **load balancer** decides where each request goes.<br>
<br>
It can take turns, which we call round robin,<br>
or pick the server with the fewest open connections.<br>
That’s least connections.<br>
<br>
[click]<br>
It also keeps checking the health of the servers.<br>
If one fails a check,<br>
the load balancer can stop sending requests there.<br>
So we can handle more traffic and improve availability.<br>
<br>
[click]<br>
At the database, we can use **replication**.<br>
In this setup, all writes go to the primary.<br>
The replicas keep copies of the data.<br>
They can serve reads,<br>
and if the primary fails,<br>
a replica can take over.<br>
That’s failover.<br>
<br>
Suppose you’ve just written something to the primary<br>
and you immediately read it from a replica.<br>
Will you always see the change?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
You might still get the old value.<br>
It takes time for a change to reach the replica.<br>
That delay is **replication lag**,<br>
and the old data you read is called stale data.<br>
<br>
[click]<br>
But what if the primary can’t handle all the writes,<br>
or the data itself won’t fit on one machine?<br>
<br>
With **sharding**, we split the data across machines.<br>
Look at the three ranges on the right.<br>
Each shard holds a different part of the data.<br>
<br>
[click]<br>
The shard key determines where the data goes.<br>
Choose it poorly and one machine<br>
can end up doing far more work than the others.<br>
That’s a hot shard.<br>
<br>
[click]<br>
There’s more to manage as well,<br>
and queries that need data from several shards<br>
get more complicated.<br>
<br>
[click]<br>
Notice what we’re spreading out in each case.<br>
On the left, it’s incoming requests.<br>
In the middle, we can share the reads across copies.<br>
On the right, we’re splitting up the data itself.
-->

---
section: Distributed systems
clicks: 3
---

# What happens when things go wrong?

<ConceptFrame group="Distribute" :step="$clicks" />

<!--
Those machines might be on different networks.<br>
Getting them to work together gets a little trickier.<br>
<br>
[click]<br>
Servers fail.<br>
Machines lose contact with each other.<br>
We have to plan for both from the start.<br>
The CAP theorem deals with that loss of contact.<br>
<br>
[click]<br>
And a network problem can make us send a request twice.<br>
That brings us back to idempotency.<br>
<br>
[click]<br>
Let’s go back to those two machines<br>
that can’t reach each other.
-->

---
section: Distributed systems
clicks: 3
---

# The CAP theorem

<ConceptFrame group="Distribute">
  <ConceptDistribution topic="cap" :step="$clicks" />
</ConceptFrame>

<!--
CAP stands for consistency, availability and partition tolerance.<br>
<br>
Sooner or later, two parts of a distributed system<br>
will lose contact with each other.<br>
That’s a **network partition**.<br>
<br>
While they’re cut off,<br>
can we guarantee both consistency and availability?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
We can’t.<br>
If we keep consistency,<br>
we may have to turn down some requests.<br>
That’s the C P option.<br>
<br>
[click]<br>
Or we can keep the system available<br>
and accept that the two sides might give us different answers.<br>
That’s A P.<br>
<br>
[click]<br>
It’s during that partition<br>
that we have to make the trade-off.
-->

---
section: Distributed systems
clicks: 2
---

# Retrying a payment safely

<ConceptFrame group="Distribute">
  <ConceptDistribution topic="payment" :step="$clicks" />
</ConceptFrame>

<!--
What if you’re making a payment<br>
and the request times out?<br>
Did the payment go through?<br>
<br>
If it did, you don’t want a retry<br>
to charge you again.<br>
<br>
[click]<br>
Look at the key on these two requests.<br>
We send the same **idempotency key** with the retry,<br>
even if a network problem caused the timeout.<br>
<br>
[click]<br>
The server can recognize that it’s the same payment<br>
and avoid charging you twice.<br>
<br>
That’s why idempotency matters so much for POST requests<br>
that take a payment or place an order.
-->

---
section: Architecture
clicks: 5
---

# How do we manage a large system?

<ConceptFrame group="Organize" :step="$clicks" />

<!--
As the system gets bigger,<br>
we’ve also got to keep it safe<br>
and make it manageable for the teams running it.<br>
<br>
[click]<br>
Part of that is separating responsibilities.<br>
Each service can look after one part of the business.<br>
<br>
[click]<br>
And if a job takes a while,<br>
we can let it run in the background.<br>
<br>
[click]<br>
We can manage incoming requests in one place.<br>
<br>
[click]<br>
That also gives us a place to limit requests<br>
and protect the system.<br>
<br>
[click]<br>
These patterns use the pieces we’ve already seen.<br>
Look at how they fit together.
-->

---
section: Architecture
clicks: 8
---

# How the services work together

<ConceptFrame group="Organize">
  <ConceptArchitecture :step="$clicks" />
</ConceptFrame>

<!--
See those two services in the middle?<br>
We could have kept everything together in one big monolith.<br>
<br>
With **microservices**, we split the system<br>
by what each part of the business does.<br>
<br>
[click]<br>
Each team can deploy its own service<br>
and scale it independently.<br>
<br>
The cost is that those services<br>
have to talk over the network.<br>
And debugging a problem across several machines is harder.<br>
<br>
[click]<br>
Look at service B.<br>
It has some work that’ll take a while,<br>
and we don’t want it waiting for that work to finish.<br>
<br>
It can put a message in a queue and carry on.<br>
<br>
[click]<br>
A worker can pick up the message asynchronously.<br>
That separates the producer from the consumer.<br>
And if we get a sudden burst of traffic,<br>
the queue can hold the extra work.<br>
<br>
[click]<br>
Back at the entrance to the system,<br>
we can put an **API gateway** in front of the services.<br>
The client has just one place to send requests,<br>
and the gateway routes each one to the right service.<br>
<br>
[click]<br>
That gives us a place to handle authentication,<br>
apply rate limits and transform requests<br>
for the services behind it.<br>
<br>
[click]<br>
We need to keep one user<br>
from taking more than their share.<br>
**Rate limiting** helps us prevent abuse<br>
and keep access fair.<br>
We can apply that limit at the gateway.<br>
<br>
[click]<br>
When the user goes over the limit,<br>
we send back four twenty-nine, too many requests.<br>
<br>
[click]<br>
So the client has a simpler job,<br>
and a service that sends work to the queue<br>
doesn’t have to wait for the worker.
-->

---
section: Putting it together
clicks: 7
---

# A checklist for design decisions

<ConceptMap recap :step="$clicks" />

<!--
If I’m looking at a new design,<br>
I like to follow a request through the system.<br>
<br>
First, the client needs to find the server.<br>
<br>
[click]<br>
To communicate, the two sides agree<br>
on what they’ll send each other.<br>
<br>
[click]<br>
How we store the data depends on<br>
how we’ll read and write it.<br>
<br>
[click]<br>
If we need faster reads, we can look at<br>
how we organize the data and what we cache.<br>
<br>
[click]<br>
As usage grows, we may need to scale<br>
both the app and the database.<br>
<br>
[click]<br>
Once we distribute the work,<br>
we have to think about distance<br>
and what happens when things go wrong.<br>
<br>
[click]<br>
And we need to organize those services<br>
so we can keep running them as the system grows.<br>
<br>
[click]<br>
I’d use this as a checklist,<br>
both in an interview and on a real project.<br>
There’s no need to recite a list of names.<br>
The requirements and constraints tell you<br>
which pieces you actually need.
-->

---
section: Practice
clicks: 5
---

# Which concepts would you start with?

<ConceptExercise :step="$clicks" />

<!--
Try that with the situations on screen.<br>
You’ve got a few possible starting points for each one.<br>
<br>
[click]<br>
First, our app from the interview.<br>
It gets many more reads than writes.<br>
You could look at caching or indexing,<br>
use read replicas, or consider denormalization.<br>
<br>
[click]<br>
For real-time updates, would you want an open WebSocket<br>
or a webhook that calls you when something happens?<br>
If you keep connections open,<br>
you’ll also have to scale those stateful connections.<br>
<br>
[click]<br>
If your users are all over the world,<br>
think about DNS and latency,<br>
and how a CDN could cache content at the edge.<br>
<br>
[click]<br>
And if several independent teams<br>
are working on the same large system,<br>
you’ve got microservices, an API gateway and message queues.<br>
<br>
[click]<br>
For each situation, where would you start?<br>
Why would that be your choice,<br>
and what trade-off would you accept?<br>
<br>
[Pause for a moment.]
-->

---
section: Recap
---

# Match the concepts to the problem

<ConceptMap summary />

<!--
For our read-heavy app,<br>
an index could help us find a row quickly.<br>
A cache could save us a trip to the database<br>
if we keep asking for the same data.<br>
<br>
Which one we’d start with depends on<br>
how people actually read the data.<br>
<br>
Once you recognize a familiar problem inside a big design,<br>
you can focus on the few concepts that fit.<br>
The whole thing gets a lot easier to manage.<br>
<br>
Take care!
-->

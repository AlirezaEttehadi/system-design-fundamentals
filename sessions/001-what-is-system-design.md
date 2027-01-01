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
duration: 23min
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
    <div class="chapter">System Design Fundamentals</div>
    <h1 style="font-size: 72px; line-height: 1.15">What is<br><span class="accent">System Design?</span></h1>
    <div style="font-size: 27px">From requirements to a working system</div>
  </div>
  <PhotoPost prints />
</div>

<!--
Hi, I’m Alireza.<br>
Today, I want to talk about system design.<br>
<br>
Let’s say you’ve built a photo-sharing app.<br>
You upload a photo, open your feed,<br>
and there it is.<br>
<br>
Would you build it the same way<br>
if ten million people used it every day?<br>
<br>
That’s the kind of question you’ll hear in an interview.<br>
You’ll also talk it through with your team<br>
when you’re working on the design.
-->

---
section: The problem
clicks: 6
---

# How far can one server take us?

<PhotoScale :step="$clicks" />

<!--
With a few thousand users, we can keep things pretty simple.<br>
One server runs the app and the database.<br>
There’s even room on that machine for all the photos.<br>
And it works just fine.<br>
<br>
[click]<br>
Now suppose ten million people use the app every day.<br>
We’re still running everything on that one server.<br>
<br>
[click]<br>
Think about all the photos they’re uploading.<br>
We could fill up that disk pretty quickly.<br>
<br>
And if the server crashes,<br>
who can still use the app?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
**Nobody.**<br>
We had everything on that one machine.<br>
<br>
[click]<br>
Even if it’s running perfectly,<br>
you could be waiting a long time for a photo<br>
just because you’re so far from the server.<br>
<br>
[click]<br>
And if a lot of people show up all at once,<br>
that spike in traffic could overwhelm it.<br>
<br>
[click]<br>
We could rewrite a function or speed up a loop.<br>
We’d still have all four problems.
-->

---
section: The definition
clicks: 5
---

# What is System Design?

<PhotoScale v-if="$clicks === 0" :step="6" />
<PhotoDesignDefinition :step="$clicks" v-else />

<!--
After all, we’re asking one machine to run the app,<br>
run the database and store every photo.<br>
To see what we could change,<br>
we need to look at the whole system.<br>
<br>
[click]<br>
If we split up that work, which components would we need?<br>
Here’s one way we could do it.<br>
<br>
[click]<br>
Each part needs a job.<br>
The app servers run our code.<br>
The cache can speed things up<br>
when we read the same data again.<br>
<br>
[click]<br>
Then we’ve got to decide how they talk to each other.<br>
Follow this request from your device.<br>
It goes to the load balancer,<br>
which sends it to one of the app servers.<br>
<br>
[click]<br>
We also need to work out where the data goes.<br>
Your device sends the photo straight to object storage.<br>
The details about that photo go in the database.<br>
<br>
[click]<br>
That’s **system design**.<br>
We figure out how to make these parts work together<br>
to meet our requirements.<br>
<br>
How will the app keep up<br>
as we get more traffic and store more data?<br>
And if one part slows down or fails,<br>
what happens to the rest of the system?
-->

---
section: Levels of abstraction
clicks: 7
---

# Coding vs. System Design

<PhotoDesignLevels :step="$clicks" />

<!--
Let’s take one of those app servers<br>
and look at what’s going on inside it.<br>
<br>
[click]<br>
When you’re writing the code that runs here,<br>
you’re working with functions, classes and data structures.<br>
<br>
[click]<br>
One function calls another,<br>
and the second one returns a value to the first.<br>
<br>
[click]<br>
You’d check whether your algorithm gives you the right answer.<br>
You’d also look at how long it takes<br>
and how much memory it uses.<br>
<br>
[click]<br>
Now zoom out a bit.<br>
There’s that same app server.<br>
This time you can see where it fits<br>
among all the servers, databases, caches, queues and storage.<br>
<br>
[click]<br>
These parts send requests over the network<br>
and exchange messages.<br>
We can even replicate data from one database to another.<br>
<br>
[click]<br>
At this level, I’d check whether the system<br>
can handle the load we expect.<br>
And if something fails, how well does the system cope?<br>
<br>
[click]<br>
You still need good code inside that server.<br>
With system design, you’re also asking<br>
how all these parts work together<br>
to give people what they need.
-->

---
section: Requirements
clicks: 8
---

# Start with Requirements

<PhotoRequirements :step="$clicks" />

<!--
For our photo app, I’d start with two questions.<br>
What do you need to be able to do?<br>
And how well does the app need to work?<br>
<br>
[click]<br>
Well, you want to upload a photo.<br>
<br>
[click]<br>
You also want to follow other people<br>
<br>
[click]<br>
and like their posts.<br>
<br>
[click]<br>
And of course, you want to open your feed.<br>
Those are our **functional requirements**.<br>
<br>
But if I tell you the feed opens,<br>
you still have no idea how long you’ll have to wait.<br>
<br>
[click]<br>
So let’s give ourselves a target.<br>
We want that feed to open in under two hundred milliseconds.<br>
<br>
[click]<br>
If a server goes down,<br>
we want you to be able to keep using the app.<br>
<br>
[click]<br>
And once we’ve saved your photo,<br>
you shouldn’t lose it even if a server fails.<br>
That’s **durability**.<br>
<br>
We call this second group **non-functional requirements**.<br>
<br>
[click]<br>
Both groups shape the architecture.<br>
They help us decide which parts we need,<br>
how much capacity to plan for<br>
and what to do when something fails.
-->

---
section: From requirements to architecture
clicks: 8
---

# How Requirements Shape Architecture

<PhotoFeatureMap :step="$clicks" />

<!--
We can use those four features to work out the A P I.<br>
For each one, let’s follow the request the app sends<br>
and see which parts of the system handle it.<br>
<br>
[click]<br>
Say you upload a photo.<br>
Your device sends a post request to slash photos.<br>
The app server saves the details in the database,<br>
and the file goes into object storage.<br>
<br>
[click]<br>
When you follow someone, we post to slash follows.<br>
That involves the app server and the database.<br>
<br>
[click]<br>
For a like, we post to slash likes.<br>
Different request, same two parts.<br>
<br>
[click]<br>
And when you open your feed,<br>
the app sends a get request to slash feed.<br>
The app server can read the posts from the database.<br>
<br>
[click]<br>
Would that be fast enough?<br>
We want the feed to open in under two hundred milliseconds.<br>
A cache could speed up repeated reads.<br>
We might meet our target without one, though.<br>
<br>
[click]<br>
Look down that last column.<br>
Every feature uses the app server and the database.<br>
For uploads, we also need somewhere to put the file.<br>
<br>
[click]<br>
Before choosing a technology, I’d want to know a bit more.<br>
How many writes do we expect?<br>
I’d also check whether traffic comes in spikes<br>
and which jobs we could run asynchronously.<br>
<br>
[click]<br>
That helps us decide which components we actually need.<br>
Then we can choose the technology for each one.
-->

---
section: High-Level Architecture
clicks: 6
---

# How the Components Fit Together

<PhotoArchitecture :step="$clicks" />

<!--
Let’s start with the two we saw in every row.<br>
The app server runs our code,<br>
and the database holds structured data,<br>
like the details of each photo.<br>
<br>
[click]<br>
Earlier, a spike in traffic could overwhelm our one server.<br>
With two app servers, we can share the work.<br>
The load balancer sends each request to one of them.<br>
<br>
[click]<br>
We were also worried about filling up that disk.<br>
Putting the photos in object storage<br>
gives us room as the collection grows.<br>
<br>
[click]<br>
For the feed, we want to keep the wait short.<br>
If we’re reading the same posts over and over,<br>
a cache can save us a lot of trips to the database.<br>
<br>
[click]<br>
You could still be a long way from our server, though,<br>
waiting for the photos to load.<br>
That’s where a content delivery network, or C D N, helps.<br>
It serves photos and other static content<br>
from somewhere closer to you.<br>
<br>
[click]<br>
And do you really need to wait<br>
for us to finish making every thumbnail?<br>
We can put those jobs on a message queue<br>
and let workers take care of them in the background.<br>
<br>
[click]<br>
[Pause for a moment.]<br>
We can point to a reason for every part here.<br>
If our requirements change,<br>
we might put the same pieces together differently.
-->

---
section: Write and Read Paths
clicks: 7
---

# How Data Flows Through the System

<PhotoArchitecture flow :step="$clicks" />

<!--
Let’s follow your photo through that design.<br>
First you upload it, then you open your feed.<br>
<br>
[click]<br>
When you upload a photo, you’re **writing** data.<br>
Your request goes through the load balancer to one app server.<br>
That server saves the photo’s **metadata** in the database.<br>
That includes the owner, the caption and the timestamp.<br>
<br>
[click]<br>
The file takes a different route.<br>
Your phone sends it straight to object storage.<br>
<br>
[click]<br>
Once it’s there, the app server can queue up a job<br>
to make thumbnails or update the feed.<br>
A worker picks it up, and you can move on.<br>
<br>
[click]<br>
When you open your feed, you’re **reading** data.<br>
The app server checks the cache for the list of posts.<br>
<br>
[click]<br>
Let’s say it finds the list.<br>
Your phone gets the posts and the addresses for the images.<br>
<br>
At this point, does your phone have the photos?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
Not yet.<br>
Your phone uses those addresses<br>
to download the photos from the C D N.<br>
<br>
[click]<br>
So the file and the details about it took separate paths.<br>
We saw that when you uploaded the photo,<br>
and we saw it again when you opened your feed.
-->

---
section: Design qualities
clicks: 8
---

# Seven Qualities of a System Design

<PhotoDesignQualities :step="$clicks" />

<!--
We’ve seen what each part does.<br>
To see how well they work together,<br>
let’s look at seven qualities of this design.<br>
<br>
[click]<br>
Take the photo you just uploaded.<br>
That worked fine with a few thousand users.<br>
Can the app keep up with ten million people a day?<br>
<br>
Handling that extra traffic and data<br>
is what we mean by **scalability**.<br>
<br>
[click]<br>
Suppose one of our servers goes down.<br>
Can you still open your feed?<br>
That’s a question about **availability**.<br>
<br>
[click]<br>
Let’s say the feed opens.<br>
Your photo could still be missing.<br>
Or you might see it twice.<br>
And we need to make sure the file itself is intact.<br>
<br>
We want to be able to count on the app<br>
to keep working correctly over time.<br>
That’s **reliability**.<br>
<br>
[click]<br>
For performance, think about the time you spent<br>
waiting for the feed to open.<br>
That’s the **latency**.<br>
We wanted to keep it under two hundred milliseconds.<br>
<br>
We also care about **throughput**.<br>
That’s how much work the system can do in a second.<br>
<br>
[click]<br>
Now think about everyone looking at your post.<br>
Do they all see the same up-to-date information?<br>
That’s where **consistency** comes in.<br>
<br>
[click]<br>
For the team running the app, **maintainability** matters, too.<br>
That’s how easy it is to track down a bug,<br>
make a change or add a feature.<br>
<br>
[click]<br>
And of course, we’re paying to run this system.<br>
We want to meet our requirements without wasting resources.<br>
<br>
[click]<br>
Look at those seven together.<br>
If we make the feed faster, for example,<br>
what might we give up?<br>
[Pause for a moment.]
-->

---
section: Trade-offs
clicks: 5
---

# What do we gain, and at what cost?

<PhotoTradeoffs :step="$clicks" />

<!--
Take the cache we used for the feed.<br>
Right now, the post in the cache<br>
matches the one in the database.<br>
We get faster reads, and the database does less work.<br>
<br>
[click]<br>
But suppose we update your post in the database.<br>
The cache might still have the old version.<br>
We call that **stale data**.<br>
So the speed we gained could cost us some **consistency**.<br>
<br>
[click]<br>
We could also keep two copies of the database,<br>
like the ones you see here.<br>
We call those copies **replicas**.<br>
Having more than one can speed up reads.<br>
<br>
What happens if one goes offline?<br>
<br>
[click]<br>
We’ve still got the other one.<br>
That’s **redundancy**, and it can help keep the app available.<br>
<br>
[click]<br>
Of course, we pay for those extra copies,<br>
and now the team has more to manage.<br>
<br>
[click]<br>
No single design is best at everything.<br>
To decide which trade-offs make sense for our app,<br>
we have to know which requirements matter most.
-->

---
section: Growing the system
clicks: 4
---

# When should we add a component?

<PhotoGrowth :step="$clicks" />

<!--
Looking at all these parts,<br>
would you build the whole thing on day one?<br>
[Pause for a moment.]<br>
<br>
I’d start simple.<br>
As the app grows, we’ll run into bottlenecks.<br>
I’d let the bottleneck guide what we add next.<br>
<br>
[click]<br>
If the database can’t keep up with all those reads,<br>
we could look at a cache or read replicas.<br>
<br>
[click]<br>
Maybe people are waiting too long for photos to load.<br>
If they’re far from our server, a C D N could help.<br>
<br>
[click]<br>
Or say we’re holding up the response<br>
while we make thumbnails.<br>
We could put that job on a message queue.<br>
<br>
[click]<br>
If we add all these parts too early,<br>
we make the app harder to run and debug.<br>
We’re paying for complexity we don’t need yet.<br>
<br>
I’d build what we need today<br>
and leave room for the app to grow.
-->

---
section: One Like button, three decisions
clicks: 4
---

# System Design in Everyday Engineering

<script setup>
import PhotoLikeDecisions from './components/PhotoLikeDecisions.vue'
</script>

<PhotoLikeDecisions :step="$clicks" />

<!--
You don’t have to be a senior architect<br>
designing a huge system from scratch<br>
to make decisions like these.<br>
<br>
Take the little heart under your photo.<br>
In our app, people read the like count<br>
far more often than they change it.<br>
Would you **cache** that count?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
A cache could make those reads faster.<br>
But watch the count when someone likes your photo.<br>
The database has the new number.<br>
The cache still has the old one.<br>
<br>
I’d cache the count if that short delay is okay.<br>
<br>
[click]<br>
Now it’s your turn to tap the heart.<br>
Should we update the count synchronously<br>
or put the update on a queue?<br>
With a queue, we can respond sooner,<br>
but the team has more to run and monitor.<br>
<br>
[click]<br>
Say the photo goes viral.<br>
Look at all the requests coming in.<br>
If our app servers can’t keep up,<br>
adding more could help us handle that spike.<br>
It would also raise our infrastructure bill.<br>
<br>
[click]<br>
That’s three trade-offs for one Like button.<br>
Even on a small backend feature like this,<br>
you’re doing **system design**.
-->

---
section: System design interviews
clicks: 4
---

# What to Expect in a System Design Interview

<script setup>
import PhotoInterview from './components/PhotoInterview.vue'
</script>

<PhotoInterview :step="$clicks" />

<!--
That same kind of reasoning comes up in software engineering interviews.<br>
An interviewer might ask you to design<br>
the photo-sharing app we’ve been working on.<br>
You’ll often have forty-five to sixty minutes<br>
to work through an open-ended problem like that.<br>
<br>
[click]<br>
You might get a U R L shortener instead,<br>
or a chat app.<br>
<br>
[click]<br>
Think about an algorithm interview.<br>
You might write some code<br>
and run it against a set of test cases.<br>
In a system design interview,<br>
you talk through how the pieces fit together.<br>
Both take reasoning, but the focus is different.<br>
<br>
[click]<br>
The interviewer wants to hear how you got to a decision.<br>
Can you explain it clearly,<br>
including what you give up when you make that choice?<br>
<br>
[click]<br>
Several designs could work for our photo app.<br>
What matters is whether you can explain<br>
why yours fits the requirements.
-->

---
section: System design interviews
clicks: 5
---

# Four Steps to Explain Your Design

<script setup>
import PhotoInterviewSteps from './components/PhotoInterviewSteps.vue'
</script>

<PhotoInterviewSteps :step="$clicks" />

<!--
If an interviewer asked me to design our photo app,<br>
I’d work through it in four steps.<br>
<br>
[click]<br>
I’d start by asking,<br>
“Should people be able to upload photos, follow each other,<br>
like posts and open a feed?”<br>
<br>
Then I’d ask how fast the feed needs to open.<br>
“Can we aim for under two hundred milliseconds?”<br>
That way, we agree on the features and a performance target<br>
before we start designing.<br>
<br>
[click]<br>
Next, I’d try to get a sense of the scale.<br>
How many people use the app each day?<br>
We said ten million.<br>
<br>
Then I’d ask about traffic and storage.<br>
How many requests per second should we expect?<br>
And how much storage will we need for the photos?<br>
<br>
Even rough estimates can help us spot<br>
where we’re likely to run into trouble.<br>
<br>
[click]<br>
With that in mind, I’d sketch the main pieces on the board.<br>
I’d start with one app server.<br>
Your phone sends it a request,<br>
and the server saves the photo details in the database.<br>
Your phone sends the file straight to object storage.<br>
<br>
[click]<br>
From there, we can pick an area to explore in more detail.<br>
We could follow that upload step by step,<br>
work through the database design<br>
or look at what happens if a server fails.<br>
<br>
If the feed’s too slow, I’d ask,<br>
“Could a cache help us meet our target?”<br>
<br>
[click]<br>
I’d think out loud through all four steps.<br>
That way, the interviewer can follow each decision<br>
and hear what I’d give up to make it.
-->

---
section: Building blocks
clicks: 5
---

# How to Choose the Right Components

<script setup>
import PhotoComponentChoice from './components/PhotoComponentChoice.vue'
</script>

<PhotoComponentChoice :step="$clicks" />

<!--
Of course, the interviewer might change the requirements.<br>
Or your team might run into a problem you’ve never seen before.<br>
Knowing the architecture of a famous app by heart<br>
only gets you so far.<br>
<br>
Think of these components as tools in a toolbox.<br>
How do you decide which one to reach for?<br>
<br>
[click]<br>
Take our goal for the feed.<br>
We want it to open in under two hundred milliseconds.<br>
A cache might help us do that.<br>
I’d ask three questions before deciding whether to use one.<br>
<br>
[click]<br>
First, how does it work?<br>
In our case, the cache keeps copies of posts.<br>
<br>
[click]<br>
What problem does that solve for you?<br>
When you open your feed,<br>
we can read the posts faster<br>
if they’re already in the cache.<br>
<br>
[click]<br>
And what could you give up for that speed?<br>
Well, if someone edits a post,<br>
you might still see the old version.<br>
<br>
[click]<br>
You can ask those three questions about any of these tools.<br>
You don’t need to memorize an entire architecture.<br>
Start with your requirements and choose the tools that fit.<br>
Then you can explain why each one belongs in your design.
-->

---
section: Your design choice
clicks: 5
---

<script setup>
import PhotoPriorityChoice from './components/PhotoPriorityChoice.vue'
</script>

<PhotoPriorityChoice :step="$clicks" />

<!--
Now it’s your turn to design the photo app.<br>
What would you focus on first?<br>
<br>
[click]<br>
You could start with how fast the feed opens.<br>
Our target was under two hundred milliseconds.<br>
<br>
[click]<br>
Or you could focus on keeping the app available<br>
so people can still use it if a server goes down.<br>
<br>
[click]<br>
Another option is to start with durability.<br>
You’d work out how to make sure<br>
nobody loses a photo they’ve already uploaded.<br>
<br>
[click]<br>
All three matter.<br>
Which one would guide your first design decision?<br>
<br>
[Pause for a moment.]<br>
<br>
[click]<br>
Why would you start there?<br>
And what trade-off would you be willing to accept?<br>
<br>
[Pause for a moment.]
-->

---
section: Recap
clicks: 3
---

# What Is System Design?

<script setup>
import PhotoRecap from './components/PhotoRecap.vue'
</script>

<PhotoRecap :step="$clicks" />

<!--
For our first few thousand users, one server was enough.<br>
It ran the app and the database,<br>
and it stored all the photos.<br>
<br>
[click]<br>
For ten million people a day, we split up the work.<br>
The app servers save the photo details in the database.<br>
Your phone sends the photo itself straight to object storage.<br>
<br>
[click]<br>
That’s **system design**.<br>
We figure out how the parts need to work together<br>
to meet our requirements.<br>
We choose the components, decide how they’ll communicate<br>
and trace how the data moves between them.<br>
<br>
[click]<br>
Our app has to handle real traffic, growth and failures.<br>
What people need from it guides the decisions we make<br>
and the trade-offs we’re willing to accept.<br>
<br>
Take care!
-->

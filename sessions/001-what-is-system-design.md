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
section: The problem
clicks: 6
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
We’ve still got just one server.<br>
<br>
[click]<br>
All those photos can fill the disk pretty quickly.<br>
<br>
If that server crashes, who can still use the app?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
**Nobody.**<br>
Everything was on that one machine.<br>
<br>
[click]<br>
Even when the server’s running perfectly,<br>
people far away can wait ages for photos to load.<br>
<br>
[click]<br>
And a sudden spike in traffic can overwhelm it.<br>
<br>
[click]<br>
Changing a function or speeding up a loop<br>
won’t solve those four problems.
-->

---
section: The definition
clicks: 5
---

# What is System Design?

<PhotoScale v-if="$clicks === 0" :step="6" />
<PhotoDesignDefinition :step="$clicks" v-else />

<!--
We’ve got the app, the database and all those photos<br>
on one machine.<br>
To tackle these problems, we need to look at the whole system.<br>
<br>
[click]<br>
Which components do we need?<br>
Here’s one way we could split up the work.<br>
<br>
[click]<br>
What job does each one have?<br>
The app servers run our code.<br>
The cache speeds up repeated reads.<br>
<br>
[click]<br>
How will they talk to each other?<br>
Follow this request from your device.<br>
The load balancer sends it to one of the app servers.<br>
<br>
[click]<br>
Now follow the data.<br>
Where does the photo go?<br>
Straight from your device to object storage.<br>
And where do we keep the information about it?<br>
In the database.<br>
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
section: Levels of abstraction
clicks: 7
---

# Coding vs. System Design

<PhotoDesignLevels :step="$clicks" />

<!--
Take this app server here.<br>
What’s going on inside it?<br>
<br>
[click]<br>
When you’re writing code, you work with functions,<br>
classes and data structures.<br>
<br>
[click]<br>
One function calls another and gets a value back.<br>
<br>
[click]<br>
Does the algorithm give you the right answer?<br>
How much time and memory does it take?<br>
<br>
[click]<br>
<br>
Zoom out, and there’s our app server again.<br>
Now you can see the rest of the system, too.<br>
We’ve got servers, databases, caches,<br>
queues and storage.<br>
<br>
[click]<br>
These components make network requests<br>
and exchange messages.<br>
We can also replicate data<br>
from one database to another.<br>
<br>
[click]<br>
Can the system handle the load?<br>
Can it cope with failures?<br>
<br>
[click]<br>
You still need good code.<br>
With system design, you’re looking at the bigger picture.<br>
How do all those parts work together<br>
to give people what they need?
-->

---
section: Requirements
clicks: 8
---

# Start with Requirements

<PhotoRequirements :step="$clicks" />

<!--
For our photo app, that comes down to two questions.<br>
What do people need to be able to do?<br>
And how well does the app need to work?<br>
<br>
[click]<br>
Well, you need to be able to upload a photo.<br>
<br>
[click]<br>
You can follow other people<br>
<br>
[click]<br>
and like their posts.<br>
<br>
[click]<br>
You can also open your feed.<br>
Those features are our **functional requirements**.<br>
<br>
But saying the feed opens<br>
tells you nothing about how long you’ll wait.<br>
<br>
[click]<br>
<br>
Let’s aim for under two hundred milliseconds<br>
to open the feed.<br>
<br>
[click]<br>
We also want the app to stay available<br>
if a server goes down.<br>
<br>
[click]<br>
And once you’ve uploaded a photo, we can’t lose it.<br>
These are our **non-functional requirements**.<br>
<br>
[click]<br>
Both kinds of requirements shape the architecture.<br>
They help us decide which parts to use,<br>
how much capacity we need<br>
and how to handle failures.
-->

---
section: From requirements to architecture
clicks: 8
---

# How Requirements Shape Architecture

<PhotoFeatureMap :step="$clicks" />

<!--
Let’s look at the A P I for those four features.<br>
For each one, what request does the app send?<br>
And which parts of our system get involved?<br>
<br>
[click]<br>
When you upload a photo, your device sends<br>
a post request to slash photos.<br>
The app server saves the details in the database.<br>
The photo itself goes into object storage.<br>
<br>
[click]<br>
What if you follow someone?<br>
We post to slash follows.<br>
The app server talks to the database.<br>
<br>
[click]<br>
For a like, we post to slash likes.<br>
Different request, same two components.<br>
<br>
[click]<br>
Now you open your feed.<br>
That’s a get request to slash feed.<br>
The app server can read the posts from the database.<br>
<br>
[click]<br>
Remember our target of under two hundred milliseconds?<br>
A cache could help us get there<br>
by speeding up repeated reads.<br>
We might meet that target without one, too.<br>
<br>
[click]<br>
See how the app server and the database<br>
show up in all four rows?<br>
For uploads, we also need somewhere to store the photo.<br>
<br>
[click]<br>
Before we pick technologies, though,<br>
how many writes do we expect?<br>
Does traffic spike?<br>
Which jobs can run asynchronously?<br>
<br>
[click]<br>
The answers help us decide which components we need.<br>
Then we can choose the technologies to use.
-->

---
section: High-Level Architecture
clicks: 6
---

# How the Components Fit Together

<PhotoArchitecture :step="$clicks" />

<!--
Remember the two parts we kept coming back to?<br>
The app server runs our code,<br>
and the database stores structured data,<br>
like the details of each photo.<br>
<br>
[click]<br>
Now, what happens when traffic spikes?<br>
With two app servers, we can share the work.<br>
The load balancer sends each request to one of them.<br>
<br>
[click]<br>
And remember how quickly one disk could fill up?<br>
We can put the photos themselves in object storage.<br>
That gives us room as the collection grows.<br>
<br>
[click]<br>
What about that feed we want to load quickly?<br>
If we keep reading the same posts,<br>
a cache can save us trips to the database.<br>
<br>
[click]<br>
But what if you’re far from our server?<br>
You might still be waiting for the photos to load.<br>
A Content Delivery Network, or C D N,<br>
serves photos and other static content closer to you.<br>
<br>
[click]<br>
Do you need to wait for every thumbnail<br>
before you can move on?<br>
We can put those jobs on a message queue<br>
and let workers handle them in the background.<br>
<br>
[click]<br>
[Pause for a moment.]<br>
We’ve got a reason for each part of this design.<br>
If our requirements change,<br>
we might put these pieces together differently.<br>
-->

---
section: Write and Read Paths
clicks: 7
---

# How Data Flows Through the System

<PhotoArchitecture flow :step="$clicks" />

<!--
Let’s follow the same photo through this system.<br>
First you upload it, then you open your feed.<br>
<br>
[click]<br>
When you upload a photo, you’re writing data.<br>
Your request goes through the load balancer<br>
to one app server.<br>
It saves the photo’s **metadata** in the database.<br>
That’s the owner, the caption and the timestamp.<br>
<br>
[click]<br>
The file takes a different route.<br>
Your phone uploads it straight to object storage.<br>
<br>
[click]<br>
Once the photo’s there,<br>
the app server can queue up work<br>
like making thumbnails or updating the feed.<br>
A worker picks up the job while you move on.<br>
<br>
[click]<br>
Now you open your feed.<br>
This time you’re **reading** data.<br>
The app server checks the cache for the list of posts.<br>
<br>
[click]<br>
Say the list’s already there.<br>
Your phone gets the posts and the image addresses.<br>
<br>
Do you have the photos yet?<br>
[Pause for a moment.]<br>
<br>
[click]<br>
Not yet.<br>
Your phone uses those addresses to download the photos<br>
from the C D N.<br>
<br>
[click]<br>
Notice how we handled the photo and its details separately,<br>
both when you uploaded it and when you opened your feed.<br>
-->

---
section: Design qualities
clicks: 8
---

# Seven Qualities of a System Design

<PhotoDesignQualities :step="$clicks" />

<!--
We’ve seen what each part does.<br>
But how well do they work together?<br>
Here are seven ways to look at the same design.<br>
<br>
[click]<br>
Think about the photo you uploaded.<br>
That worked fine with a few thousand users.<br>
What about ten million a day?<br>
Handling all that extra traffic and data<br>
is what we mean by **scalability**.<br>
<br>
[click]<br>
Suppose one of the servers goes down.<br>
Can you still open your feed?<br>
That’s a question about **availability**.<br>
<br>
[click]<br>
Now, the feed might open just fine.<br>
But is your photo there?<br>
Did it show up twice?<br>
Is the file still intact?<br>
<br>
**Reliability** is about whether we can count on the app<br>
to keep working correctly over time.<br>
<br>
[click]<br>
How long did you wait for that feed to open?<br>
That wait is the **latency**.<br>
We wanted to keep it under two hundred milliseconds.<br>
<br>
There’s another side to performance, too.<br>
How much work can the system do in a second?<br>
That’s **throughput**.<br>
<br>
[click]<br>
What about the people looking at your post?<br>
Do they all see the same up-to-date information?<br>
That’s where **consistency** comes in.<br>
<br>
[click]<br>
Then there’s the team running the app.<br>
How easy is it to track down a bug,<br>
make a change or add a feature?<br>
That’s **maintainability**.<br>
<br>
[click]<br>
And we still have to pay for all of this.<br>
Can we meet those requirements without wasting resources?<br>
<br>
[click]<br>
Look at all seven together.<br>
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
Take the cache we used for your feed.<br>
Right now, the post in the cache matches<br>
the one in the database.<br>
We can read the posts faster,<br>
and the database has less work to do.<br>
<br>
[click]<br>
Now suppose your post changes in the database.<br>
The cache might still have the old version.<br>
That’s **stale data**.<br>
So we’ve gained speed,<br>
but we might give up some **consistency**.<br>
<br>
[click]<br>
Now look at the two database copies.<br>
We call these copies **replicas**.<br>
Having more than one can speed up reads.<br>
What if one copy goes offline?<br>
<br>
[click]<br>
We’ve still got the other copy.<br>
That’s **redundancy**, and it can help keep the app available.<br>
<br>
[click]<br>
But we’re paying for those extra copies,<br>
and the team has more to manage.<br>
<br>
[click]<br>
No design is best at everything.<br>
So which trade-offs make sense for our app?<br>
That depends on which requirements matter most.<br>
-->

---
section: Growing the system
clicks: 4
---

# When should we add a component?

<PhotoGrowth :step="$clicks" />

<!--
Look at all the parts we’ve put together.<br>
Would you build all of this on day one?<br>
[Pause for a moment.]<br>
<br>
I’d start simple.<br>
As the app grows, we’ll run into bottlenecks.<br>
What we add depends on where the bottleneck is.<br>
<br>
[click]<br>
Say the database can’t keep up with all those reads.<br>
We could consider a cache or read replicas.<br>
<br>
[click]<br>
What if people wait too long for photos to load?<br>
For users far from our server,<br>
a C D N could help.<br>
<br>
[click]<br>
And if a job like making thumbnails<br>
holds up the response,<br>
we could put it on a message queue.<br>
<br>
[click]<br>
Add all those parts too early,<br>
and the app gets harder to run and debug.<br>
You’re paying for complexity you don’t need yet.<br>
<br>
Meet today’s needs and leave room to grow.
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
A cache can make those reads faster.<br>
But look at what happens when someone likes the photo.<br>
The database has the new count,<br>
and the cache still has the old one.<br>
I’d cache it if that brief delay is okay.<br>
<br>
[click]<br>
Now you tap the heart.<br>
Should we update the count synchronously,<br>
or put the update on a queue?<br>
With a queue, we can respond sooner,<br>
but the team has more to run and monitor.<br>
<br>
[click]<br>
What if the photo goes viral?<br>
Look at all those requests coming in.<br>
If the app servers can’t keep up,<br>
adding more could help us handle the spike.<br>
That would raise our infrastructure bill.<br>
<br>
[click]<br>
Three trade-offs, just for a Like button.<br>
Even a small backend feature like this<br>
involves **system design**.<br>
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
That same reasoning matters in software engineering interviews, too.<br>
An interviewer might ask you to design<br>
the photo-sharing app we’ve been talking about.<br>
You’ll often have forty-five to sixty minutes<br>
to work through an open-ended problem like that.<br>
<br>
[click]<br>
Or they might ask you to design a U R L shortener<br>
or a chat app.<br>
<br>
[click]<br>
In an algorithm interview, you might write code<br>
and run it against a set of test cases.<br>
In a system design interview,<br>
you talk through how the pieces fit together.<br>
Both take reasoning, but the focus is different.<br>
<br>
[click]<br>
The interviewer wants to follow your thinking.<br>
How did you reach that decision?<br>
Can you explain it clearly?<br>
And what do you give up by making that choice?<br>
<br>
[click]<br>
Several designs could work for our photo app.<br>
What matters is how you explain<br>
why yours fits the requirements.<br>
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
So how would you answer that question<br>
about the photo-sharing app?<br>
I’d work through it in four steps.<br>
<br>
[click]<br>
First, I’d check with the interviewer.<br>
“Can people upload photos, follow each other,<br>
like posts and open a feed?”<br>
And how fast should that feed open?<br>
“Can we aim for under two hundred milliseconds?”<br>
That gives us the features and a performance target<br>
we can agree on before we start designing.<br>
<br>
[click]<br>
How many people use the app every day?<br>
We said ten million.<br>
How many requests per second should we expect?<br>
And how much storage will we need for the photos?<br>
Even rough estimates can tell us<br>
where we’re likely to run into trouble.<br>
<br>
[click]<br>
Now I’d sketch the main pieces on the board.<br>
Let’s start with a single app server.<br>
Your phone sends it a request,<br>
and the server saves the photo’s details in the database.<br>
The file itself goes straight from your phone to object storage.<br>
<br>
[click]<br>
Where would we go deeper?<br>
We could trace that upload in more detail,<br>
look at how we’d design the database,<br>
or ask what happens if a server fails.<br>
If we’re worried about feed speed, I’d start with caching.<br>
We can read posts faster that way,<br>
but you might see an older version of a post.<br>
<br>
[click]<br>
Did you notice how I explained<br>
why I’d use a cache and what we might give up?<br>
That’s what I mean by thinking out loud.<br>
Do that as you make each choice, through all four steps.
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
What if the interviewer changes the requirements?<br>
Or your team runs into a problem you’ve never seen before?<br>
Knowing a famous app’s architecture by heart<br>
only gets you so far.<br>
Think of these components as tools in a toolbox.<br>
Which ones would you actually reach for?<br>
<br>
[click]<br>
Remember our goal for the feed?<br>
We want it to open in under two hundred milliseconds.<br>
A cache might help.<br>
I’d ask three questions before choosing it.<br>
<br>
[click]<br>
First, how does it work?<br>
In our app, the cache keeps copies of posts.<br>
<br>
[click]<br>
How does that help you when you open your feed?<br>
If the posts are already in the cache,<br>
we can read them faster.<br>
<br>
[click]<br>
And what might you give up for that speed?<br>
If someone edits a post,<br>
you might still see the old version.<br>
<br>
[click]<br>
You can ask those same questions about any of these tools.<br>
That’s why you don’t need to memorize a whole architecture.<br>
Start with the requirements and pick the tools that fit.<br>
Then you can explain why each one belongs there.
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
Try that with our photo app.<br>
If you were designing it yourself,<br>
what would you prioritize first?<br>
<br>
[click]<br>
Would you start with how fast the feed opens?<br>
We wanted it to take less than two hundred milliseconds.<br>
<br>
[click]<br>
Or would you start by making sure<br>
people can still use the app if a server goes down?<br>
<br>
[click]<br>
What about the photos themselves?<br>
How would you make sure nobody loses a photo<br>
they’ve already uploaded?<br>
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
For a few thousand users, one server was enough.<br>
It ran our app and the database,<br>
and it even stored all the photos.<br>
<br>
[click]<br>
At ten million users a day, we split up the work.<br>
The app servers save the photo details in the database.<br>
Your phone sends the photo itself straight to object storage.<br>
<br>
[click]<br>
Getting those parts to work together<br>
to meet our requirements is what **system design** is all about.<br>
We choose the components, decide how they communicate,<br>
and trace how the data moves between them.<br>
<br>
[click]<br>
Our app has to handle real traffic, growth and failures.<br>
What people need from it guides our decisions<br>
and the trade-offs we’re willing to make.<br>
<br>
Take care!
-->

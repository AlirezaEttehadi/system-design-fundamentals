# System Design Fundamentals — English Release Plan

This course gives programmers their first structured introduction to system design. It assumes familiarity with code, functions, and basic data structures. Across 159 episodes in 19 chapters, learners progress from designing a photo-sharing app to deploying and recovering services in production.

## How to Read This Plan

In the first table of each chapter, **Episode** gives the release number for the English series. **Original session** links to the existing session file, and **English title** is the proposed YouTube title.

In the second table, **all three-digit numbers refer to original sessions**. This keeps dependencies easy to trace even if the release order changes. Each link in the first column points to a relevant slide or passage in the instructor notes. If your viewer does not jump to the right line, use the number after `#L` to find it in the file.

- **Required** lists the concepts learners need to follow the main argument. Learners who already know a concept can skip that session. Only direct prerequisites appear here.
- **Helpful** lists sessions that make an example, comparison, or implementation detail easier to follow.
- **Looking ahead** highlights selected topics that come up in this session and receive fuller treatment later.

A dash means there are no entries in that category.

For example, episode **075** covers LSM trees and corresponds to original session **056**. To compare write paths, learners need to understand B+ trees from session **055**. The [LSM tree slide](sessions/056-lsm-trees.md#L714) briefly introduces Bloom filters as a way to skip unnecessary reads. That is why session **121** comes immediately before **056** and appears in the **Helpful** column.

## How the Release Order Was Chosen

I used an automated scan of the slides and Persian instructor notes in all 159 files to identify topics, examples, and cross-references. To classify each dependency, I reviewed section headings, shared terminology, and excerpts from the instructor notes. A shared term alone does not establish a prerequisite. These classifications reflect teaching judgments and may vary with the audience’s experience.

I first mapped the required prerequisites as a directed graph. Whenever several sessions were ready to come next, I prioritized keeping explicit references to adjacent sessions intact, introducing examples needed in the next lesson, and grouping related topics. Four decisions shaped the sequence.

- **Opening lessons.** Session 077 stays in the third slot because it explains [the roles of DNS, TCP, and TLS](sessions/077-client-server-architecture.md#L300). In the English narration, follow the request through the system and save protocol details for Chapter 2.
- **Caching and load balancing.** Basic caching comes before the hash ring so learners already know what a key represents and where it goes. [Session 017](sessions/017-load-balancers.md#L460) promises to cover algorithms in the next lesson, so 008 comes before the pair of sessions 017 and 018. The course returns to multi-node caching after sharding and replication.
- **Data and failures.** Session 067 precedes the [comparison of sharding and replication](sessions/068-database-sharding.md#L212). Network partitions and consistency models come before the CAP theorem. [Session 097](sessions/097-heartbeats.md#L1014) refers directly to the previous lesson’s example of two leaders, so 096 and 097 stay together.
- **Event-driven architecture.** Learners encounter partial failures before microservices. Local transactions and message queues then provide the foundation for the transactional outbox pattern, which the [checkout example in session 081](sessions/081-event-driven-architecture.md#L761) uses. The data processing chapter covers the details of capturing changes from the database log.

## Suggested YouTube Publishing Schedule

Create one main playlist called **System Design Fundamentals**. Publish each video under its English title without a number. Include the episode number, chapter, and playlist link in the description. In the English recording, use the release number on the slides and in the spoken introduction. Refer to other lessons by topic.

Publishing three episodes in the first week and two per week thereafter completes the series in 79 weeks. Starting in week two, consider releasing episodes on Mondays and Thursdays. After each release, add a link to the new episode in the previous episode’s description.

## Chapters

| Chapter | Episodes |
| --- | ---: |
| [1. System Design Foundations](#1-system-design-foundations) | 001–008 |
| [2. Networking and HTTPS](#2-networking-and-https) | 009–015 |
| [3. Caching Basics and Traffic Distribution](#3-caching-basics-and-traffic-distribution) | 016–023 |
| [4. API Design](#4-api-design) | 024–031 |
| [5. Identity and Access](#5-identity-and-access) | 032–039 |
| [6. Messaging and Real-Time Communication](#6-messaging-and-real-time-communication) | 040–050 |
| [7. Storage and Data Protection](#7-storage-and-data-protection) | 051–057 |
| [8. Relational Databases and Query Performance](#8-relational-databases-and-query-performance) | 058–067 |
| [9. Scaling Databases and Choosing Storage Engines](#9-scaling-databases-and-choosing-storage-engines) | 068–080 |
| [10. Distributed Caching and Content Delivery](#10-distributed-caching-and-content-delivery) | 081–085 |
| [11. Distributed Systems and Failure Handling](#11-distributed-systems-and-failure-handling) | 086–095 |
| [12. Time, Consensus, and Collaboration](#12-time,-consensus,-and-collaboration) | 096–106 |
| [13. Application Architecture and Microservices](#13-application-architecture-and-microservices) | 107–115 |
| [14. Transactions and Event-Driven Systems](#14-transactions-and-event-driven-systems) | 116–124 |
| [15. Probabilistic Data Structures and Hashing](#15-probabilistic-data-structures-and-hashing) | 125–129 |
| [16. Geospatial Indexing](#16-geospatial-indexing) | 130–133 |
| [17. Data Pipelines and Analytics](#17-data-pipelines-and-analytics) | 134–143 |
| [18. Observability and Incident Response](#18-observability-and-incident-response) | 144–150 |
| [19. Deployment and Release Engineering](#19-deployment-and-release-engineering) | 151–159 |

## 1. System Design Foundations

| Episode | Original session | English title |
| ---: | ---: | --- |
| 001 | [001](sessions/001-what-is-system-design.md) | What Is System Design? Let’s Design a Photo-Sharing App |
| 002 | [002](sessions/002-system-design-concepts.md) | New to System Design? Start with These 6 Core Topics |
| 003 | [077](sessions/077-client-server-architecture.md) | Client-Server Architecture — What Happens After a Click? |
| 004 | [007](sessions/007-latency-throughput-bandwidth.md) | Latency vs Throughput — Why More Bandwidth May Not Help |
| 005 | [003](sessions/003-scalability.md) | Your App Outgrew One Server. What Should You Scale First? |
| 006 | [004](sessions/004-availability.md) | How Much Downtime Does 99.99% Availability Allow? |
| 007 | [005](sessions/005-reliability.md) | Availability vs Reliability — Can a Live Service Still Fail? |
| 008 | [006](sessions/006-single-point-of-failure.md) | How to Find a Single Point of Failure Before an Outage |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [001](sessions/001-what-is-system-design.md#L295) | — | — | 075 | The photo-sharing example starts with user needs so learners can see why the design calls for each component. |
| [002](sessions/002-system-design-concepts.md#L107) | — | 001 | 077, 052, 079 | The photo-sharing example introduces the six areas the course covers. For now, learners only need to recognize their names. |
| [077](sessions/077-client-server-architecture.md#L262) | — | 002 | 014, 013, 036 | This lesson explains both sides of the client-server relationship and the request cycle. For now, it is enough to know what each protocol does. |
| [007](sessions/007-latency-throughput-bandwidth.md#L372) | — | 077 | 012 | Learners distinguish how long one request takes from how much work the whole system can handle. |
| [003](sessions/003-scalability.md#L576) | 077 | 007 | 017 | As traffic grows, storing session state on a single server can limit scalability. |
| [004](sessions/004-availability.md#L461) | — | 003 | 067 | Once a service runs on multiple servers, it matters whether those servers fail independently. |
| [005](sessions/005-reliability.md#L218) | 004 | — | 098 | After measuring availability, learners examine whether the service returns correct results and how much time passes between failures. |
| [006](sessions/006-single-point-of-failure.md#L645) | 004 | 005 | 090 | Failure tests reveal which dependencies can still bring down the entire service. |

[Back to chapters](#chapters)

## 2. Networking and HTTPS

| Episode | Original session | English title |
| ---: | ---: | --- |
| 009 | [010](sessions/010-osi-model.md) | The OSI Model Explained Through a Single Request |
| 010 | [011](sessions/011-ip-addresses.md) | How IP Addresses Help Routers Choose the Next Hop |
| 011 | [012](sessions/012-tcp-udp-quic.md) | TCP vs UDP vs QUIC — Which Fits Your App? |
| 012 | [014](sessions/014-dns.md) | How DNS Finds a Website Before You Connect |
| 013 | [013](sessions/013-http-https.md) | HTTP vs HTTPS — What Can an Eavesdropper See? |
| 014 | [154](sessions/154-ssl-tls-explained.md) | Inside the TLS Handshake That Secures HTTPS |
| 015 | [015](sessions/015-proxy-vs-reverse-proxy.md) | Forward Proxy vs Reverse Proxy — Who Does Each One Represent? |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [010](sessions/010-osi-model.md#L990) | — | 077 | 011, 012 | Tracing a request through the network layers shows where IP and the transport protocols fit. |
| [011](sessions/011-ip-addresses.md#L322) | 010 | — | — | Understanding routing starts with identifying the network and host portions of an IP address. |
| [012](sessions/012-tcp-udp-quic.md#L332) | 011 | 007, 010 | 013 | Learners compare how transport protocols handle flow control, message ordering, and connection setup costs. |
| [014](sessions/014-dns.md#L480) | 011 | 012 | 044 | Learners can now trace how a name resolves to an IP address and how TTL affects repeated lookups. |
| [013](sessions/013-http-https.md#L539) | 077, 012 | 014 | 154 | The focus shifts from moving bytes to understanding what requests and responses mean and how to protect them. |
| [154](sessions/154-ssl-tls-explained.md#L626) | 013 | 007 | 093 | The chain of trust shows how a browser verifies the identity of an HTTPS server. |
| [015](sessions/015-proxy-vs-reverse-proxy.md#L980) | 013 | 010, 154 | 017 | Comparing proxies that act for clients with those that act for servers sets up the discussion of routing at layers 4 and 7. |

[Back to chapters](#chapters)

## 3. Caching Basics and Traffic Distribution

| Episode | Original session | English title |
| ---: | ---: | --- |
| 016 | [044](sessions/044-what-is-caching.md) | What Makes a Cache Fast? Hits, Misses, and TTL |
| 017 | [045](sessions/045-caching-strategies.md) | Cache-Aside vs Write-Through — When Does the Cache Update? |
| 018 | [046](sessions/046-cache-eviction-policies.md) | LRU vs LFU — What Should Your Cache Evict First? |
| 019 | [008](sessions/008-consistent-hashing.md) | Consistent Hashing — What Moves When You Add a Server? |
| 020 | [017](sessions/017-load-balancers.md) | How Load Balancers Keep Traffic Off Failed Servers |
| 021 | [018](sessions/018-load-balancing-algorithms.md) | Load Balancing — Round Robin or Least Connections? |
| 022 | [019](sessions/019-dns-load-balancing.md) | Why DNS Load Balancing Can’t Fail Over Instantly |
| 023 | [020](sessions/020-anycast-routing.md) | Anycast Explained — One IP Address, Many Locations |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [044](sessions/044-what-is-caching.md#L603) | 077 | 014, 013 | 045, 048 | Repeated requests for the same response introduce cache keys, expiration times, and hit rates. |
| [045](sessions/045-caching-strategies.md#L230) | 044 | — | 047 | Tracing the read and write paths reveals which component updates the cache. |
| [046](sessions/046-cache-eviction-policies.md#L424) | 044 | 045 | — | Limited memory forces a choice between keeping recently accessed items and frequently accessed ones. |
| [008](sessions/008-consistent-hashing.md#L585) | — | 003, 044 | 068, 049 | Removing a server shows how many cache keys can move and why a hash ring helps. |
| [017](sessions/017-load-balancers.md#L601) | 077 | 003, 006, 015 | 018 | Before choosing a destination, a load balancer must identify which servers are healthy enough to receive requests. |
| [018](sessions/018-load-balancing-algorithms.md#L998) | 017 | 007, 008 | — | Once health checks identify eligible servers, learners can weigh spreading the load evenly against routing each key to a consistent destination. |
| [019](sessions/019-dns-load-balancing.md#L473) | 014, 017 | 018 | — | TTL explains why changing a DNS record does not redirect traffic immediately. |
| [020](sessions/020-anycast-routing.md#L256) | 011 | 019 | 048 | After DNS load balancing, learners explore how routing selects a destination when several locations share one IP address. |

[Back to chapters](#chapters)

## 4. API Design

| Episode | Original session | English title |
| ---: | ---: | --- |
| 024 | [021](sessions/021-whats-an-api.md) | What Is an API? Follow an Order from Request to Response |
| 025 | [022](sessions/022-api-styles.md) | REST vs GraphQL vs gRPC — Which API Should You Build? |
| 026 | [024](sessions/024-data-formats.md) | JSON vs Protobuf vs Avro — What Does Your API Need? |
| 027 | [025](sessions/025-rest-fundamentals.md) | REST API Design — Should This Be a GET, POST, or PUT? |
| 028 | [023](sessions/023-idempotency.md) | Did That Payment Go Through? Safe Retries with Idempotency |
| 029 | [026](sessions/026-graphql-fundamentals.md) | Can GraphQL Fetch Everything You Need in One Request? |
| 030 | [027](sessions/027-grpc-fundamentals.md) | Inside a gRPC Call from Protobuf to HTTP/2 |
| 031 | [028](sessions/028-rate-limiting-fundamentals.md) | Why Counting Requests Can Make API Rate Limits Unfair |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [021](sessions/021-whats-an-api.md#L408) | 013 | — | 022 | An order request shows how each part of a request fits into the contract between two applications. |
| [022](sessions/022-api-styles.md#L560) | 021 | — | 025, 026, 027 | An overview of API styles gives learners a frame of reference before they examine each contract in detail. |
| [024](sessions/024-data-formats.md#L707) | 021 | 022 | 027 | Distinguishing a data format from a schema helps explain the cost of changing an API contract. |
| [025](sessions/025-rest-fundamentals.md#L294) | 021 | 022, 024 | 023 | The behavior of HTTP methods guides resource design and determines what happens when clients repeat requests. |
| [023](sessions/023-idempotency.md#L413) | 021 | 025 | — | Once learners understand the operation, they can see how an idempotency key prevents a retry from repeating its effects. |
| [026](sessions/026-graphql-fundamentals.md#L368) | 021 | 025 | 088 | A comparison with REST resources shows what changes when clients can select individual fields. |
| [027](sessions/027-grpc-fundamentals.md#L714) | 012, 021 | 018, 024 | — | With the service contract and message format in place, learners can compare one-way and bidirectional streaming in gRPC calls. |
| [028](sessions/028-rate-limiting-fundamentals.md#L724) | 021 | 007 | 087 | The cost of individual requests guides the choice of quotas and time windows. |

[Back to chapters](#chapters)

## 5. Identity and Access

| Episode | Original session | English title |
| ---: | ---: | --- |
| 032 | [029](sessions/029-authentication-authorization.md) | Authentication vs Authorization — Why 401 and 403 Differ |
| 033 | [157](sessions/157-password-management.md) | Why Passwords Need More Than a Fast Hash |
| 034 | [030](sessions/030-session-vs-token-auth.md) | Sessions vs Tokens — Where Should Login State Live? |
| 035 | [031](sessions/031-jwt-fundamentals.md) | JWT Explained — Why Decoding a Token Isn’t Enough |
| 036 | [158](sessions/158-role-based-access-control.md) | Who Can Edit This Record? Role-Based Access Control |
| 037 | [032](sessions/032-oauth-delegated-authorization.md) | How OAuth 2.0 Lets Apps Connect Without Your Password |
| 038 | [033](sessions/033-single-sign-on.md) | One Login, Many Apps — How Single Sign-On Works |
| 039 | [159](sessions/159-saml-explained.md) | What Happens When You Sign In with SAML? |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [029](sessions/029-authentication-authorization.md#L369) | 021 | 013 | 158 | At the API boundary, learners distinguish verifying a user’s identity from deciding what the user may do. |
| [157](sessions/157-password-management.md#L312) | 029 | 154 | 156 | Password-based login gives learners a concrete reason to use salts and slow password hashes. |
| [030](sessions/030-session-vs-token-auth.md#L233) | 013, 029 | 077 | 031 | After login, the next question is how to recognize the same user across independent requests. |
| [031](sessions/031-jwt-fundamentals.md#L659) | 030 | 024 | 032 | Once learners understand tokens, they can weigh the benefits of local validation against the difficulty of revocation. |
| [158](sessions/158-role-based-access-control.md#L361) | 029 | 031 | — | The focus moves from identifying a user to assigning roles and defining which actions those roles allow on each resource. |
| [032](sessions/032-oauth-delegated-authorization.md#L227) | 029, 030 | 031 | 088 | The roles in OAuth explain how an application gains access on a user’s behalf. |
| [033](sessions/033-single-sign-on.md#L232) | 030 | 032 | 159 | Single sign-on builds on the distinction between a central login session and each application’s own session. |
| [159](sessions/159-saml-explained.md#L976) | 033 | 024, 032 | — | Learners compare an enterprise login flow that uses XML messages with the sign-in patterns they already know. |

[Back to chapters](#chapters)

## 6. Messaging and Real-Time Communication

| Episode | Original session | English title |
| ---: | ---: | --- |
| 040 | [039](sessions/039-message-queues.md) | How Message Queues Keep Slow Jobs from Blocking Uploads |
| 041 | [040](sessions/040-publish-subscribe.md) | Pub/Sub vs Message Queues — Who Gets the Message? |
| 042 | [041](sessions/041-message-brokers.md) | RabbitMQ vs Kafka — What Happens After You Publish? |
| 043 | [042](sessions/042-delivery-semantics.md) | Can You Really Guarantee Exactly-Once Delivery? |
| 044 | [043](sessions/043-dead-letter-queues.md) | When Retries Keep Failing, Use a Dead-Letter Queue |
| 045 | [037](sessions/037-webhooks.md) | Why Webhooks Arrive Twice and How to Handle Them |
| 046 | [034](sessions/034-long-polling.md) | Short Polling vs Long Polling — Why Keep a Request Open? |
| 047 | [035](sessions/035-server-sent-events.md) | Live Updates over HTTP with Server-Sent Events |
| 048 | [036](sessions/036-websockets.md) | How WebSockets Work Across Multiple Servers |
| 049 | [082](sessions/082-peer-to-peer-architecture.md) | How Peer-to-Peer Networks Find Files Without a Central Index |
| 050 | [038](sessions/038-webrtc.md) | Why WebRTC Calls Sometimes Need a Relay Server |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [039](sessions/039-message-queues.md#L215) | — | 003, 023 | 040 | The message lifecycle and acknowledgments explain how to hand work off to a background worker. |
| [040](sessions/040-publish-subscribe.md#L277) | 039 | — | 116 | Giving each subscriber its own queue illustrates the difference between distributing work and broadcasting events. |
| [041](sessions/041-message-brokers.md#L312) | 039, 040 | — | — | Learners trace both messaging patterns through RabbitMQ’s routing mechanisms and Kafka’s ordered log. |
| [042](sessions/042-delivery-semantics.md#L248) | 023, 039 | 041 | — | The timing of acknowledgments and the possibility of repeated side effects determine what delivery guarantees mean in practice. |
| [043](sessions/043-dead-letter-queues.md#L638) | 042 | 039 | — | Once learners understand redelivery, they can explore how to isolate problematic messages and replay them safely. |
| [037](sessions/037-webhooks.md#L414) | 021, 023 | 039, 042 | 116 | Webhook delivery to an external service combines a quick HTTP response with queued processing. |
| [034](sessions/034-long-polling.md#L211) | 013 | 017, 041 | — | Holding a request open introduces the trade-off between latency and request volume. |
| [035](sessions/035-server-sent-events.md#L407) | 013 | 040, 034 | 036 | After studying repeated requests, learners explore how a server can push updates over a persistent stream. |
| [036](sessions/036-websockets.md#L487) | 012, 013 | 040, 035 | — | Two-way communication raises the question of how to route a message to the server that holds the connection. |
| [082](sessions/082-peer-to-peer-architecture.md#L666) | 077 | 011, 008 | 038 | Before connecting browsers directly, learners examine what peers do and how they find one another. |
| [038](sessions/038-webrtc.md#L502) | 011, 012 | 036, 082 | — | When NAT makes direct connections difficult, the need for a TURN relay becomes clear. |

[Back to chapters](#chapters)

## 7. Storage and Data Protection

| Episode | Original session | English title |
| ---: | ---: | --- |
| 051 | [073](sessions/073-block-storage.md) | What Makes Block Storage Fast? IOPS vs Throughput |
| 052 | [016](sessions/016-checksums.md) | How Checksums Catch Corruption When a Disk Read Succeeds |
| 053 | [074](sessions/074-distributed-file-systems.md) | How HDFS Reads a File Split Across Machines |
| 054 | [075](sessions/075-object-storage.md) | Why Object Storage Works So Well for Large Uploads |
| 055 | [076](sessions/076-erasure-coding.md) | Erasure Coding vs Replication — How Much Space Can You Save? |
| 056 | [155](sessions/155-encryption-at-rest.md) | Encryption at Rest — Where Do You Keep the Key? |
| 057 | [156](sessions/156-secrets-management.md) | How to Rotate Application Secrets Without Downtime |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [073](sessions/073-block-storage.md#L577) | — | 007 | — | Storage blocks and the cost of disk operations give learners a basis for comparing storage methods. |
| [016](sessions/016-checksums.md#L1080) | — | 073 | 074 | After studying disks, learners explore how to detect silent data corruption during storage or transfer. |
| [074](sessions/074-distributed-file-systems.md#L693) | 073 | 006, 016 | — | Distributing blocks across machines makes it essential to check their integrity and recover damaged data from intact copies. |
| [075](sessions/075-object-storage.md#L294) | 013 | 025, 074 | 048 | Comparing files and objects shows how replacing an entire object affects upload design. |
| [076](sessions/076-erasure-coding.md#L742) | — | 016, 074, 075 | — | Learners compare the storage cost of keeping full copies with the space needed for redundancy and the cost of reconstructing data. |
| [155](sessions/155-encryption-at-rest.md#L621) | — | 154, 073, 075 | 156 | After data durability, learners explore why the key that encrypts data is separate from the key that protects it. |
| [156](sessions/156-secrets-management.md#L655) | 029 | 158, 155 | 139 | Learners can now examine how an application proves its identity and retrieves service keys and passwords. |

[Back to chapters](#chapters)

## 8. Relational Databases and Query Performance

| Episode | Original session | English title |
| ---: | ---: | --- |
| 058 | [052](sessions/052-database-types.md) | Which Database Fits Your App? Start with the Queries |
| 059 | [057](sessions/057-relational-databases.md) | How SQL Tables Connect Customers to Their Orders |
| 060 | [054](sessions/054-acid-transactions.md) | What If a Bank Transfer Fails Halfway? ACID Explained |
| 061 | [053](sessions/053-sql-vs-nosql.md) | SQL vs NoSQL — What Should Drive Your Decision? |
| 062 | [065](sessions/065-database-indexing.md) | Why Your Database Might Ignore an Index |
| 063 | [055](sessions/055-b-trees-and-b-plus-trees.md) | B-Tree vs B+ Tree — Why Do Databases Link the Leaves? |
| 064 | [069](sessions/069-query-optimization.md) | Slow SQL Query? Read the EXPLAIN Plan First |
| 065 | [072](sessions/072-connection-pooling.md) | Can a Bigger Database Connection Pool Make Your App Slower? |
| 066 | [070](sessions/070-denormalization.md) | When Is Duplicating Data Worth It? Denormalization Explained |
| 067 | [071](sessions/071-materialized-views.md) | Stop Repeating Expensive Queries with Materialized Views |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [052](sessions/052-database-types.md#L915) | — | 075 | 057, 059, 064 | Starting with access patterns helps explain why different types of databases exist. |
| [057](sessions/057-relational-databases.md#L428) | — | 052 | 065 | Tables, keys, and relationships provide a basis for comparing data models. |
| [054](sessions/054-acid-transactions.md#L330) | 057 | — | 115 | A series of related changes illustrates what it means to commit a transaction and isolate it from other transactions. |
| [053](sessions/053-sql-vs-nosql.md#L601) | 057 | 052, 054 | 058 | Learners can now include transaction guarantees in their comparison of SQL and NoSQL databases. |
| [065](sessions/065-database-indexing.md#L469) | 057 | 073 | 055 | The cost of scanning a table leads into how the order of columns in an index affects a search. |
| [055](sessions/055-b-trees-and-b-plus-trees.md#L647) | 065 | 073 | — | The layout of database pages explains why a point lookup and a range scan follow different paths. |
| [069](sessions/069-query-optimization.md#L627) | 065 | 055 | — | An execution plan shows when an index actually reduces the amount of data a query reads. |
| [072](sessions/072-connection-pooling.md#L900) | 057 | 007, 069 | — | The time each request holds a connection helps explain the upper limit on application throughput. |
| [070](sessions/070-denormalization.md#L935) | 057 | 069 | 071 | After optimizing queries, learners can judge which data is worth duplicating. |
| [071](sessions/071-materialized-views.md#L530) | 057 | 069, 070 | 129 | Storing a computed result makes the timing and cost of refreshing it part of the design decision. |

[Back to chapters](#chapters)

## 9. Scaling Databases and Choosing Storage Engines

| Episode | Original session | English title |
| ---: | ---: | --- |
| 068 | [066](sessions/066-database-partitioning.md) | How Partitioning Lets a Database Skip Millions of Rows |
| 069 | [067](sessions/067-database-replication.md) | Replication Lag — Why Can’t I See My Own Update? |
| 070 | [068](sessions/068-database-sharding.md) | Sharding vs Replication — Which Problem Are You Solving? |
| 071 | [059](sessions/059-key-value-stores.md) | Why One Hot Key Can Overload a Key-Value Store |
| 072 | [058](sessions/058-document-databases.md) | Embed or Reference? Designing a Document Database |
| 073 | [123](sessions/123-skip-lists.md) | How Skip Lists Make Linked Lists Fast to Search |
| 074 | [121](sessions/121-bloom-filters.md) | How a Bloom Filter Knows a Key Is Definitely Missing |
| 075 | [056](sessions/056-lsm-trees.md) | Why LSM Trees Trade Slower Reads for Faster Writes |
| 076 | [061](sessions/061-wide-column-databases.md) | How to Pick a Partition Key in a Wide-Column Database |
| 077 | [062](sessions/062-time-series-databases.md) | Why Too Many Tags Can Overload a Time-Series Database |
| 078 | [063](sessions/063-graph-databases.md) | When Do Graph Databases Beat SQL Joins? |
| 079 | [060](sessions/060-full-text-search-engines.md) | How Full-Text Search Finds Words Without Scanning Every Page |
| 080 | [064](sessions/064-vector-databases.md) | How Vector Databases Find Similar Results Without Keywords |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [066](sessions/066-database-partitioning.md#L354) | 057 | 065 | 068 | Learners first see how to divide a table and skip irrelevant partitions during a query before distributing data across machines. |
| [067](sessions/067-database-replication.md#L645) | 057 | 004, 054 | 096, 099 | Replication lag shows how copying data to another server can affect what readers see. |
| [068](sessions/068-database-sharding.md#L212) | 066 | 008, 067 | 112 | Learners can now distinguish splitting rows across machines from replicating the same data on multiple machines. |
| [059](sessions/059-key-value-stores.md#L815) | — | 044, 052, 068 | — | The key-value model shows how heavy traffic to a single key can overwhelm a node. |
| [058](sessions/058-document-databases.md#L642) | 057 | 053, 068 | — | A blog post illustrates how to decide which data belongs inside a document and which data to reference separately. |
| [123](sessions/123-skip-lists.md#L792) | — | 055, 059 | 056 | A sorted list with multiple levels offers another way to run range queries in memory. |
| [121](sessions/121-bloom-filters.md#L320) | — | 044, 008 | 122 | A definitive negative result shows when a lookup can safely skip a disk read. |
| [056](sessions/056-lsm-trees.md#L714) | 055 | 044, 123, 121 | — | B+ trees provide a baseline for examining the cost of reading multiple files and how Bloom filters eliminate unnecessary reads. |
| [061](sessions/061-wide-column-databases.md#L528) | — | 066, 068, 056 | — | Learners use partition keys and time buckets to design tables around the queries they need to support. |
| [062](sessions/062-time-series-databases.md#L890) | — | 066, 061 | 150 | Timestamped data raises questions about how much history to keep and how many distinct label combinations to support. |
| [063](sessions/063-graph-databases.md#L517) | 057 | 069 | — | Following several links in a friendship graph shows when graph traversal can replace table joins. |
| [060](sessions/060-full-text-search-engines.md#L247) | 065 | 069 | 149 | The course moves from conventional indexes to an inverted index that lists the documents containing each term. |
| [064](sessions/064-vector-databases.md#L497) | — | 065, 060 | — | Learners compare semantic search with keyword search and weigh the cost of approximate results. |

[Back to chapters](#chapters)

## 10. Distributed Caching and Content Delivery

| Episode | Original session | English title |
| ---: | ---: | --- |
| 081 | [047](sessions/047-cache-invalidation.md) | Why Your Cache Still Serves Old Data After an Update |
| 082 | [049](sessions/049-distributed-cache-architecture.md) | Distributed Caching — Which Server Holds Your Key? |
| 083 | [050](sessions/050-cache-stampede.md) | How One Expired Key Can Trigger a Cache Stampede |
| 084 | [051](sessions/051-cache-warming.md) | Cold Cache After a Deploy? When to Warm It Up |
| 085 | [048](sessions/048-content-delivery-network.md) | What Happens When a CDN Doesn’t Have Your File? |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [047](sessions/047-cache-invalidation.md#L444) | 045 | 040, 067 | — | Updates to data stored in several places make the problem of removing stale copies concrete. |
| [049](sessions/049-distributed-cache-architecture.md#L307) | 044, 008 | 067, 068, 047 | — | A multi-node cache brings together key routing, load distribution, and replication. |
| [050](sessions/050-cache-stampede.md#L196) | 044 | 047, 049 | 051 | When a popular key expires, many requests can hit the underlying data source at once. |
| [051](sessions/051-cache-warming.md#L473) | 044 | 050 | — | Once learners understand the risk of a cache stampede, they can weigh the cost of preloading the cache at a controlled rate. |
| [048](sessions/048-content-delivery-network.md#L539) | 013, 044 | 020, 075, 047 | — | The focus moves to caches at the network edge and how content travels there from the origin. |

[Back to chapters](#chapters)

## 11. Distributed Systems and Failure Handling

| Episode | Original session | English title |
| ---: | ---: | --- |
| 086 | [094](sessions/094-challenges-of-distribution.md) | Distributed Systems — Did That Timed-Out Request Succeed? |
| 087 | [098](sessions/098-handling-failures.md) | When Retries Make a Service Outage Worse |
| 088 | [090](sessions/090-circuit-breaker-pattern.md) | How a Circuit Breaker Stops One Failure from Spreading |
| 089 | [091](sessions/091-bulkhead-pattern.md) | How the Bulkhead Pattern Keeps One Slow Service in Check |
| 090 | [095](sessions/095-network-partitions.md) | Network Partitions — Should Both Sides Keep Taking Writes? |
| 091 | [096](sessions/096-split-brain-problem.md) | Split-Brain Explained — What If Two Servers Become Primary? |
| 092 | [097](sessions/097-heartbeats.md) | Missed Heartbeats — Is the Server Dead or Just Slow? |
| 093 | [109](sessions/109-gossip-protocol.md) | How Gossip Protocols Spread News Without a Central Server |
| 094 | [099](sessions/099-consistency-models.md) | Strong vs Eventual Consistency — What Will Your Users See? |
| 095 | [009](sessions/009-cap-theorem.md) | Why “Pick Any Two” Gets the CAP Theorem Wrong |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [094](sessions/094-challenges-of-distribution.md#L466) | 077 | 023, 042, 067 | 100 | Before splitting an application into services, learners examine the effects of latency, uncertain request outcomes, and clock skew. |
| [098](sessions/098-handling-failures.md#L719) | 094 | 023, 043 | 090, 091 | Understanding partial failures helps learners decide when to stop retrying and shed load. |
| [090](sessions/090-circuit-breaker-pattern.md#L319) | 098 | 007 | — | When a dependency keeps failing, callers need to pause requests and then send a few probes to test for recovery. |
| [091](sessions/091-bulkhead-pattern.md#L319) | 098 | 072, 090 | — | Per-dependency resource limits help contain work that continues to consume capacity after a timeout. |
| [095](sessions/095-network-partitions.md#L309) | 067, 094 | 098 | 009 | When live replicas lose contact with one another, the system must decide whether to keep accepting writes. |
| [096](sessions/096-split-brain-problem.md#L587) | 095 | 067 | 107 | Two simultaneous writers illustrate why failover needs clear limits on which server can write. |
| [097](sessions/097-heartbeats.md#L985) | 094 | 096 | 109 | The two-leader example shows why silence alone cannot prove that a node has failed. |
| [109](sessions/109-gossip-protocol.md#L300) | 094 | 097 | 104 | Learners follow how one node’s observation about cluster membership spreads throughout the cluster. |
| [099](sessions/099-consistency-models.md#L359) | 067 | 054, 095 | 103 | Learners examine the order in which replicas expose changes before studying the consistency guarantee in CAP. |
| [009](sessions/009-cap-theorem.md#L258) | 095, 099 | 004 | — | With consistency and network partitions in place, learners can distinguish availability as defined by CAP from service uptime. |

[Back to chapters](#chapters)

## 12. Time, Consensus, and Collaboration

| Episode | Original session | English title |
| ---: | ---: | --- |
| 096 | [100](sessions/100-clock-synchronization.md) | Why Servers Disagree on Time Even with NTP |
| 097 | [101](sessions/101-logical-clocks.md) | Logical Clocks — Which Event Happened First? |
| 098 | [102](sessions/102-lamport-timestamps.md) | What Lamport Timestamps Can and Can’t Tell You |
| 099 | [103](sessions/103-vector-clocks.md) | How Vector Clocks Reveal Which Writes Happened Concurrently |
| 100 | [104](sessions/104-consensus-algorithms-overview.md) | Distributed Consensus — Why Does a Majority Matter? |
| 101 | [107](sessions/107-leader-election.md) | How Leader Election Works When the Leader Goes Silent |
| 102 | [106](sessions/106-raft-algorithm.md) | How Raft Repairs a Follower’s Log After a Failure |
| 103 | [105](sessions/105-paxos-algorithm.md) | Paxos Explained — Why Can’t a Proposer Just Pick a Value? |
| 104 | [108](sessions/108-distributed-locks.md) | What If Your Distributed Lock Expires Mid-Write? |
| 105 | [110](sessions/110-crdts.md) | How CRDTs Merge Offline Changes Without a Central Lock |
| 106 | [111](sessions/111-operational-transformation.md) | Two People Edit the Same Line — Operational Transformation |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [100](sessions/100-clock-synchronization.md#L234) | — | 094, 096 | 101 | The limits of wall clocks explain why measuring elapsed time and recording when an event occurred are different tasks. |
| [101](sessions/101-logical-clocks.md#L230) | 094 | 100 | 102, 103 | When clocks disagree, the messages exchanged between processes help establish causal order. |
| [102](sessions/102-lamport-timestamps.md#L261) | 101 | — | 103 | Each process uses a single counter to assign timestamps that respect causal order. |
| [103](sessions/103-vector-clocks.md#L592) | 101 | 102 | — | Detecting concurrent events requires more information than a single counter can provide. |
| [104](sessions/104-consensus-algorithms-overview.md#L312) | 095 | 096, 099, 101 | 106, 105 | The fact that any two majorities overlap provides the basis for reasoning about group agreement. |
| [107](sessions/107-leader-election.md#L281) | 104 | 097, 100 | 106 | Majority voting helps nodes elect a leader even when they cannot be sure that the previous leader has failed. |
| [106](sessions/106-raft-algorithm.md#L574) | 104 | 067, 107 | 105 | After the election, learners trace how a node that has fallen behind brings its log up to date. |
| [105](sessions/105-paxos-algorithm.md#L565) | 104 | 102, 106 | — | The Raft walkthrough sets up a closer look at why later rounds of Paxos may need to preserve a previously accepted value. |
| [108](sessions/108-distributed-locks.md#L772) | 094 | 054, 100, 107 | — | Lease expiration illustrates how a former lock holder might still issue writes. |
| [110](sessions/110-crdts.md#L344) | 099 | 103 | — | Learners examine when replicas can merge concurrent changes independently without a central authority ordering them. |
| [111](sessions/111-operational-transformation.md#L342) | — | 103, 110 | — | Collaborative text editing shows how transforming concurrent operations can resolve editing conflicts. |

[Back to chapters](#chapters)

## 13. Application Architecture and Microservices

| Episode | Original session | English title |
| ---: | ---: | --- |
| 107 | [078](sessions/078-monolithic-architecture.md) | When Is a Monolith the Right Architecture? |
| 108 | [083](sessions/083-hexagonal-architecture.md) | Hexagonal Architecture — Can You Swap Out the Database? |
| 109 | [079](sessions/079-microservices-architecture.md) | Is Your Monolith Ready for Microservices? |
| 110 | [086](sessions/086-service-discovery.md) | How Service Discovery Works When IP Addresses Keep Changing |
| 111 | [087](sessions/087-api-gateway.md) | Do Your Microservices Need an API Gateway? |
| 112 | [088](sessions/088-backend-for-frontend.md) | Should Web and Mobile Share an API? The BFF Pattern |
| 113 | [089](sessions/089-sidecar-pattern.md) | Why Run a Sidecar Next to Your Service? |
| 114 | [093](sessions/093-service-mesh.md) | What Does a Service Mesh Do That an API Gateway Doesn’t? |
| 115 | [092](sessions/092-strangler-fig-pattern.md) | Replacing a Monolith Gradually with the Strangler Fig Pattern |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [078](sessions/078-monolithic-architecture.md#L510) | 077 | 021, 054 | 079 | A single application provides a starting point for examining module boundaries and the cost of dependencies. |
| [083](sessions/083-hexagonal-architecture.md#L524) | 021 | 078 | — | Tracing a request shows how to separate core business logic from external tools. |
| [079](sessions/079-microservices-architecture.md#L339) | 094, 078 | 098, 083 | 115 | Learners consider the cost of network calls between services when deciding how to divide ownership of data. |
| [086](sessions/086-service-discovery.md#L305) | 079 | 014, 017, 097 | 093 | As instances change locations, service discovery must keep the list of healthy destinations up to date. |
| [087](sessions/087-api-gateway.md#L314) | 021, 079 | 015, 028, 086 | 088 | Learners can now distinguish routing incoming requests from locating internal services. |
| [088](sessions/088-backend-for-frontend.md#L523) | 087 | 026 | — | Different mobile and web requirements help determine which data to aggregate for each client and which tasks belong in a shared gateway. |
| [089](sessions/089-sidecar-pattern.md#L330) | 079 | 015 | 093 | A local proxy for one service introduces the idea of managing communication across the entire system. |
| [093](sessions/093-service-mesh.md#L312) | 015, 079 | 154, 086, 089 | — | The course builds on per-service proxies to show how a service mesh coordinates routing and communication policies. |
| [092](sessions/092-strangler-fig-pattern.md#L607) | 078, 079 | 087 | — | Once learners know both architectures, they can plan a gradual migration and compare the outputs of the two systems. |

[Back to chapters](#chapters)

## 14. Transactions and Event-Driven Systems

| Episode | Original session | English title |
| ---: | ---: | --- |
| 116 | [112](sessions/112-problem-with-distributed-transactions.md) | What Goes Wrong When a Transaction Spans Two Services? |
| 117 | [113](sessions/113-two-phase-commit.md) | What Happens If Two-Phase Commit Loses Its Coordinator? |
| 118 | [114](sessions/114-three-phase-commit.md) | Can Three-Phase Commit Keep a Transaction from Getting Stuck? |
| 119 | [116](sessions/116-transactional-outbox-pattern.md) | Database Saved, Message Lost — The Transactional Outbox |
| 120 | [081](sessions/081-event-driven-architecture.md) | Event-Driven Architecture Behind an Online Checkout |
| 121 | [115](sessions/115-saga-pattern.md) | Payment Failed. Now What? The Saga Pattern Explained |
| 122 | [084](sessions/084-cqrs.md) | When Should Reads and Writes Split? CQRS Explained |
| 123 | [085](sessions/085-event-sourcing.md) | How Event Sourcing Rebuilds the Past from an Event Log |
| 124 | [080](sessions/080-serverless-architecture.md) | Why Serverless Functions Start Cold and How to Speed Them Up |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [112](sessions/112-problem-with-distributed-transactions.md#L337) | 054, 094 | 009, 079 | 113, 115 | A successful commit in one service followed by a failure in another exposes the limits of a local transaction. |
| [113](sessions/113-two-phase-commit.md#L332) | 112 | 104 | — | Learners follow the participants’ votes during preparation and the final decision on whether to commit together. |
| [114](sessions/114-three-phase-commit.md#L306) | 113 | 095 | — | An intermediate phase aims to reduce the time participants spend waiting if the coordinator fails. |
| [116](sessions/116-transactional-outbox-pattern.md#L336) | 039, 054 | 042, 112 | 129 | Recording the data change and the outgoing message in one transaction helps prevent lost events. |
| [081](sessions/081-event-driven-architecture.md#L761) | 040, 042 | 099, 079, 116 | — | An event-driven checkout shows how duplicate delivery, eventual consistency, and reliable message recording interact. |
| [115](sessions/115-saga-pattern.md#L364) | 112 | 023, 116, 081 | — | When payment fails during a multi-step checkout, the system needs compensating actions for steps that have already committed. |
| [084](sessions/084-cqrs.md#L457) | 057 | 071, 116, 081 | 085 | Different requirements for reads and writes can justify maintaining separate models. |
| [085](sessions/085-event-sourcing.md#L500) | 081 | 071, 084 | — | Rebuilding state from the event history explains the role of periodic snapshots. |
| [080](sessions/080-serverless-architecture.md#L313) | 077 | 075, 081 | — | An event that triggers a function connects event-driven processing to the cost of a cold start. |

[Back to chapters](#chapters)

## 15. Probabilistic Data Structures and Hashing

| Episode | Original session | English title |
| ---: | ---: | --- |
| 125 | [122](sessions/122-cuckoo-filters.md) | Cuckoo vs Bloom Filters — What If You Need to Delete a Key? |
| 126 | [124](sessions/124-count-min-sketch.md) | Count-Min Sketch — How Often Did That Event Happen? |
| 127 | [125](sessions/125-hyperloglog.md) | HyperLogLog — How Many Unique Visitors Did You Really Get? |
| 128 | [126](sessions/126-merkle-trees.md) | How Merkle Trees Find Differences Between Huge Datasets |
| 129 | [127](sessions/127-minhash-lsh.md) | Finding Near-Duplicates at Scale with MinHash and LSH |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [122](sessions/122-cuckoo-filters.md#L524) | 121 | — | — | Familiarity with Bloom filter false positives helps learners assess the cost of supporting deletion in a cuckoo filter. |
| [124](sessions/124-count-min-sketch.md#L398) | — | 121 | — | Hash collisions become important as the question shifts from whether a key exists to how often it occurs. |
| [125](sessions/125-hyperloglog.md#L857) | — | 121, 124 | — | Learners distinguish counting distinct items from estimating frequency and testing membership. |
| [126](sessions/126-merkle-trees.md#L696) | — | 016, 067 | — | Building on checksums, learners use a tree of hashes to locate the parts that differ between two copies. |
| [127](sessions/127-minhash-lsh.md#L551) | — | 064, 126 | — | After identifying exact differences, learners tackle the problem of finding near-duplicates. |

[Back to chapters](#chapters)

## 16. Geospatial Indexing

| Episode | Original session | English title |
| ---: | ---: | --- |
| 130 | [117](sessions/117-geohash.md) | How Geohash Finds Restaurants Within 500 Meters |
| 131 | [118](sessions/118-quad-trees.md) | Searching 100 Million Places with a Quadtree |
| 132 | [119](sessions/119-r-trees.md) | Can This Restaurant Deliver to You? R-Trees Explained |
| 133 | [120](sessions/120-s2-and-h3.md) | S2 vs H3 — Two Ways to Map the Entire Planet |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [117](sessions/117-geohash.md#L557) | — | 065 | — | Mapping coordinates to keys shows why a search may need to include neighboring cells. |
| [118](sessions/118-quad-trees.md#L331) | — | 117 | — | An uneven distribution of points explains why it helps to subdivide densely populated regions more finely. |
| [119](sessions/119-r-trees.md#L247) | — | 055, 118 | — | Bounding rectangles become useful when a search needs to cover delivery areas as well as individual points. |
| [120](sessions/120-s2-and-h3.md#L288) | — | 117, 118 | — | Local grids and trees provide a starting point for comparing ways to divide the Earth’s surface at multiple resolutions. |

[Back to chapters](#chapters)

## 17. Data Pipelines and Analytics

| Episode | Original session | English title |
| ---: | ---: | --- |
| 134 | [128](sessions/128-batch-vs-stream-processing.md) | Batch vs Stream Processing — How Fresh Must Your Data Be? |
| 135 | [130](sessions/130-mapreduce.md) | How MapReduce Processes 10 TB of Logs Across Machines |
| 136 | [129](sessions/129-change-data-capture.md) | How Change Data Capture Streams Updates from a Database Log |
| 137 | [131](sessions/131-etl-pipelines.md) | ETL vs ELT — When Should You Transform Your Data? |
| 138 | [133](sessions/133-data-warehousing.md) | Why Run Analytics in a Separate Data Warehouse? |
| 139 | [132](sessions/132-data-lakes.md) | Data Lake vs Data Warehouse — When Do You Need Both? |
| 140 | [134](sessions/134-data-lakehouse.md) | Why Build a Lakehouse If You Already Have a Data Lake? |
| 141 | [137](sessions/137-streaming-engines.md) | What Happens When a Stream Processor Crashes Mid-Job? |
| 142 | [135](sessions/135-lambda-architecture.md) | Why Lambda Architecture Processes the Same Data Twice |
| 143 | [136](sessions/136-kappa-architecture.md) | Can Kappa Architecture Replace Your Batch Pipeline? |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [128](sessions/128-batch-vs-stream-processing.md#L579) | — | 007, 041 | 135, 136 | Comparing a finite input with a continuous stream highlights the distinction between event time and processing time. |
| [130](sessions/130-mapreduce.md#L553) | 128 | 074, 068 | — | A finite dataset shows how to distribute work and combine partial results. |
| [129](sessions/129-change-data-capture.md#L619) | 067 | 041, 116, 085 | — | Comparing a database change log with domain events clarifies the difference between a row update and a business event. |
| [131](sessions/131-etl-pipelines.md#L636) | 057 | 128, 129 | 133 | The choice between full and incremental loads depends on how the pipeline receives changes. |
| [133](sessions/133-data-warehousing.md#L605) | 057 | 069, 131 | — | Before aggregating data for analysis, learners need to define what each row represents. |
| [132](sessions/132-data-lakes.md#L578) | 075 | 131, 133 | — | Learners compare storing raw data and refining it in stages with loading data into a predefined model. |
| [134](sessions/134-data-lakehouse.md#L288) | 133, 132 | 054 | — | Once learners understand both data lakes and warehouses, they can see the value of transactional tables over shared files. |
| [137](sessions/137-streaming-engines.md#L652) | 128 | 041, 042, 130 | — | Restoring state and replaying input show how stream processors uphold their processing guarantees after a failure. |
| [135](sessions/135-lambda-architecture.md#L269) | 128 | 071, 137 | 136 | The delay in producing batch results explains why Lambda architecture adds a faster processing path. |
| [136](sessions/136-kappa-architecture.md#L562) | 128 | 137, 135 | — | Learners compare replaying historical data through a single processing path with maintaining two separate paths. |

[Back to chapters](#chapters)

## 18. Observability and Incident Response

| Episode | Original session | English title |
| ---: | ---: | --- |
| 144 | [147](sessions/147-three-pillars-of-observability.md) | Logs, Metrics, and Traces — Which One Do You Check First? |
| 145 | [148](sessions/148-logging-best-practices.md) | What Should You Log When a Request Fails? |
| 146 | [149](sessions/149-log-aggregation.md) | How to Search Logs Across Services with Log Aggregation |
| 147 | [150](sessions/150-metrics-and-instrumentation.md) | Counters vs Gauges vs Histograms — Which Metric Fits? |
| 148 | [151](sessions/151-distributed-tracing.md) | Why Did Checkout Take 6 Seconds? Distributed Tracing |
| 149 | [152](sessions/152-alerting-and-monitoring.md) | Alert Fatigue — Which Errors Should Wake You Up? |
| 150 | [153](sessions/153-dashboards-and-runbooks.md) | From Alert to Action with Dashboards and Runbooks |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [147](sessions/147-three-pillars-of-observability.md#L351) | — | 007, 079 | 148, 150, 151 | A checkout request shows which questions logs, metrics, and traces can each answer. |
| [148](sessions/148-logging-best-practices.md#L638) | — | 156, 147 | 149 | Before collecting logs centrally, teams need to define their structure and severity levels and identify sensitive fields. |
| [149](sessions/149-log-aggregation.md#L664) | 148 | 041, 060 | — | Searching logs across services requires a shared approach to shipping, indexing, and retaining them. |
| [150](sessions/150-metrics-and-instrumentation.md#L309) | 007 | 062, 147 | 152 | Histograms and labels let teams measure latency distributions across different groups of requests. |
| [151](sessions/151-distributed-tracing.md#L361) | 077 | 079, 147, 148 | — | A shared trace ID and context propagation link events in multiple services to one request. |
| [152](sessions/152-alerting-and-monitoring.md#L1076) | 150 | 004, 151 | 153 | Learners use the metrics they have collected to decide when an alert should fire. |
| [153](sessions/153-dashboards-and-runbooks.md#L1054) | 152 | 149, 151 | — | Each alert points responders to a diagnostic dashboard and the next action to take. |

[Back to chapters](#chapters)

## 19. Deployment and Release Engineering

| Episode | Original session | English title |
| ---: | ---: | --- |
| 151 | [139](sessions/139-ci-cd-pipelines.md) | Inside a CI/CD Pipeline from Git Commit to Production |
| 152 | [138](sessions/138-deployment-strategies-overview.md) | Rolling vs Blue-Green vs Canary — How Should You Deploy? |
| 153 | [140](sessions/140-rolling-deployments.md) | How Rolling Deployments Keep Old and New Versions Running |
| 154 | [141](sessions/141-blue-green-deployments.md) | Blue-Green Deployments — What Happens to Open Connections? |
| 155 | [142](sessions/142-canary-releases.md) | Canary Releases — How to Roll Out from 1% to 100% |
| 156 | [143](sessions/143-feature-flags.md) | How Feature Flags Let You Ship Code Before Launch Day |
| 157 | [144](sessions/144-ab-testing-infrastructure.md) | How A/B Tests Keep Users in the Same Group |
| 158 | [145](sessions/145-zero-downtime-schema-migrations.md) | How to Change a Live Database Schema Without Downtime |
| 159 | [146](sessions/146-rollbacks-and-immutable-infrastructure.md) | Why Rolling Back Code Can Still Leave Your App Broken |

| Original session | Required | Helpful | Looking ahead | Why this session comes here |
| ---: | --- | --- | --- | --- |
| [139](sessions/139-ci-cd-pipelines.md#L310) | — | 156, 153 | 138 | Learners define reproducible builds and testing stages before choosing a deployment strategy. |
| [138](sessions/138-deployment-strategies-overview.md#L980) | 139 | 017, 152 | 140, 141, 142 | Before examining each strategy, learners compare the risks of running versions side by side and the options for shifting traffic. |
| [140](sessions/140-rolling-deployments.md#L334) | 138 | 017, 036 | 145 | Replacing instances in batches makes spare capacity and instance readiness critical. |
| [141](sessions/141-blue-green-deployments.md#L572) | 138 | 017, 140 | — | Open connections illustrate how switching between two environments differs from replacing instances gradually. |
| [142](sessions/142-canary-releases.md#L572) | 150, 138 | 018, 152, 141 | — | Expanding a canary release requires a large enough sample and clear criteria for deciding whether to proceed. |
| [143](sessions/143-feature-flags.md#L269) | — | 138, 142 | 144 | After controlling traffic to different versions, learners explore how to enable a feature for individual users. |
| [144](sessions/144-ab-testing-infrastructure.md#L344) | 143 | 150, 142 | — | Stable group assignments and exposure tracking distinguish measuring a feature’s impact from testing its rollout. |
| [145](sessions/145-zero-downtime-schema-migrations.md#L623) | 057, 138 | 140, 141 | — | Running two versions at once requires compatible schema changes and a gradual data migration. |
| [146](sessions/146-rollbacks-and-immutable-infrastructure.md#L381) | 139, 138 | 152, 145 | — | The course closes with a rollback decision based on which version can be restored and whether it can work with the current data. |

[Back to chapters](#chapters)

## Release Order Validation

Each of the 159 session files appears exactly once in the release schedule. A topological sort confirmed that every episode had all its required prerequisites in place when it was selected. All 149 required dependencies and 260 helpful references point to earlier sessions in the release order. All 108 references in the **Looking ahead** column point to later sessions. This check confirms that the schedule respects the recorded dependencies. Independent topics can also appear in other valid orders.

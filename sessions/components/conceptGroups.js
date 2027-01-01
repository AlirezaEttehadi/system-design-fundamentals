// The last value in each row is its focus click on the section overview.
export const groups = [
  {
    name: 'Networking foundations', verb: 'Connect', color: 'var(--sc-user)',
    task: 'How do machines find each other?', goal: 'Find the server and exchange data.',
    terms: [
      ['Client–server model', 'A client requests data and a server responds.', 1],
      ['IP address', 'Identifies a machine on a network.', 1],
      ['DNS', 'The Domain Name System finds IP addresses.', 1],
      ['HTTP and HTTPS', 'Web requests and responses, with TLS for HTTPS.', 2],
      ['Forward vs. reverse proxy', 'An intermediary acts for a client or a server.', 3],
      ['Latency', 'The time from sending a request to getting a response.', 3],
    ],
  },
  {
    name: 'APIs and communication', verb: 'Communicate', color: 'var(--sc-lb)',
    task: 'What can each side ask for?', goal: 'Agree on how to exchange data.',
    terms: [
      ['API', 'A contract between software components.', 1],
      ['REST', 'Clients use HTTP methods to work with resources.', 1],
      ['GraphQL', 'Clients specify the fields they want in a query.', 1],
      ['WebSockets', 'An open connection carries messages both ways.', 2],
      ['Webhooks', 'An event triggers an HTTP callback.', 2],
    ],
  },
  {
    name: 'Data storage', verb: 'Store', color: 'var(--sc-db)',
    task: 'How will we save and read the data?', goal: 'Match storage to how we read and write.',
    terms: [
      ['Databases', 'Choose a store for the access pattern.', 1],
      ['SQL vs. NoSQL', 'Weigh schema, transactions, joins and scale.', 1],
      ['Blob storage', 'Keep large files in an object store.', 2],
    ],
  },
  {
    name: 'Faster reads', verb: 'Optimize', color: 'var(--sc-worker)',
    task: 'How do we make reads faster?', goal: 'Organize data and cache frequent reads.',
    terms: [
      ['Indexing', 'Find rows quickly with a B-tree.', 1],
      ['Vertical partitioning', 'Group columns by how we use them.', 1],
      ['Denormalization', 'Copy fields to avoid expensive joins.', 1],
      ['Caching', 'Keep popular data in fast memory.', 2],
      ['CDN', 'A content delivery network caches content near users.', 3],
    ],
  },
  {
    name: 'Scaling', verb: 'Scale', color: 'var(--sc-app)',
    task: 'How do we handle more traffic and data?', goal: 'Grow app and database capacity.',
    terms: [
      ['Vertical scaling', 'Give one machine more resources.', 1],
      ['Horizontal scaling', 'Share the work across more machines.', 1],
      ['Load balancing', 'Route each request to a healthy server.', 2],
      ['Replication', 'Keep copies for reads and failover.', 3],
      ['Sharding', 'Split data across database nodes.', 3],
    ],
  },
  {
    name: 'Distributed systems', verb: 'Distribute', color: 'var(--sc-cache)',
    task: 'What if machines lose contact?', goal: 'Plan for distance, failures and retries.',
    terms: [
      ['CAP theorem', 'During a network partition, we face a choice between consistency and availability.', 1],
      ['Idempotency', 'Repeating the same request has no extra effect.', 2],
    ],
  },
  {
    name: 'Architecture patterns', verb: 'Organize', color: 'var(--sc-queue)',
    task: 'How do we manage a large system?', goal: 'Separate services and share policies.',
    terms: [
      ['Microservices', 'Each service handles a business capability.', 1],
      ['Message queues', 'Separate producers from consumers and buffer spikes.', 2],
      ['API gateway', 'One entry point applies policies across services.', 3],
      ['Rate limiting', 'Limit requests to protect APIs and keep usage fair.', 4],
    ],
  },
]

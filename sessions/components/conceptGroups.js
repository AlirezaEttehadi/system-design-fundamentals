// The order here matches the walkthrough, including the three storage tasks.
export const groups = [
  {
    name: 'Networking foundations', verb: 'Connect', color: 'var(--sc-user)',
    task: 'How do machines find each other?', goal: 'Find the server and exchange data.',
    terms: [
      ['01', 'Client–server model', 'A client requests data and a server responds.'],
      ['02', 'IP address', 'Identifies a machine on a network.'],
      ['03', 'DNS', 'The Domain Name System finds IP addresses.'],
      ['04', 'Forward vs. reverse proxy', 'An intermediary acts for a client or a server.'],
      ['05', 'Latency', 'The time from sending a request to getting a response.'],
      ['06', 'HTTP and HTTPS', 'Web requests and responses, with TLS for HTTPS.'],
    ],
  },
  {
    name: 'APIs and communication', verb: 'Communicate', color: 'var(--sc-lb)',
    task: 'What can each side ask for?', goal: 'Agree on how to exchange data.',
    terms: [
      ['07', 'API', 'A contract between software components.'],
      ['08', 'REST', 'Clients use HTTP methods to work with resources.'],
      ['09', 'GraphQL', 'Clients specify the fields they want in a query.'],
      ['10', 'WebSockets', 'An open connection carries messages both ways.'],
      ['11', 'Webhooks', 'An event triggers an HTTP callback.'],
    ],
  },
  {
    name: 'Data storage', verb: 'Store', color: 'var(--sc-db)',
    task: 'How will we save and read the data?', goal: 'Match storage to how we read and write.',
    terms: [
      ['12', 'Databases', 'Choose a store for the access pattern.', 'Store'],
      ['13', 'SQL vs. NoSQL', 'Weigh schema, transactions, joins and scale.'],
      ['18', 'Blob storage', 'Keep large files in an object store.'],
      ['14', 'Indexing', 'Find rows quickly with a B-tree.', 'Optimize'],
      ['15', 'Vertical partitioning', 'Group columns by how we use them.'],
      ['17', 'Denormalization', 'Copy fields to avoid expensive joins.'],
      ['16', 'Caching', 'Keep popular data in fast memory.', 'Serve fast'],
    ],
  },
  {
    name: 'Scaling', verb: 'Scale', color: 'var(--sc-app)',
    task: 'How do we handle more traffic and data?', goal: 'Grow app and database capacity.',
    terms: [
      ['19', 'Vertical scaling', 'Give one machine more resources.'],
      ['20', 'Horizontal scaling', 'Share the work across more machines.'],
      ['21', 'Load balancing', 'Route each request to a healthy server.'],
      ['22', 'Replication', 'Keep copies for reads and failover.'],
      ['23', 'Sharding', 'Split data across database nodes.'],
    ],
  },
  {
    name: 'Distributed systems', verb: 'Distribute', color: 'var(--sc-cache)',
    task: 'What if machines lose contact?', goal: 'Plan for distance, failures and retries.',
    terms: [
      ['24', 'CAP theorem', 'During a network partition, we face a choice between consistency and availability.'],
      ['25', 'CDN', 'A content delivery network caches content near users.'],
      ['26', 'Idempotency', 'Repeating the same request has no extra effect.'],
    ],
  },
  {
    name: 'Architecture patterns', verb: 'Organize', color: 'var(--sc-queue)',
    task: 'How do we manage a large system?', goal: 'Separate services and share policies.',
    terms: [
      ['27', 'Microservices', 'Each service handles a business capability.'],
      ['28', 'Message queues', 'Separate producers from consumers and buffer spikes.'],
      ['29', 'Rate limiting', 'Limit requests to protect APIs and keep usage fair.'],
      ['30', 'API gateway', 'One entry point applies policies across services.'],
    ],
  },
]

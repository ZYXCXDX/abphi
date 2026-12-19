# Server-state and fetching options catalog

Server state is remote, asynchronous, potentially stale, and may be shared across sessions or users. Select tools around cache ownership, invalidation, consistency, and transport.

| Option | Best fit | Trade-offs |
|---|---|---|
| TanStack Query | Server-state caching and mutations across several UI frameworks | Strong lifecycle tools; requires deliberate query-key and invalidation design. |
| SWR | React data fetching with cache revalidation | Small and focused; complex mutation workflows may need additional conventions. |
| Apollo Client | GraphQL applications with normalized client cache | Powerful GraphQL model; cache policies and schema evolution require care. |
| RTK Query | Redux-centered applications needing generated API state | Integrated with Redux Toolkit; avoid parallel server caches without clear ownership. |
| urql | Modular GraphQL client with exchange architecture | Flexible; understand exchange behavior and cache mode. |
| Framework-native loaders/actions | Server-rendered apps with routing-integrated data lifecycle | Often simplest in a chosen framework; platform-specific and version-sensitive. |

## Selection procedure

1. Identify transport and source of truth: REST, GraphQL, RPC, or framework-native actions.
2. Define freshness, stale behavior, pagination, optimistic updates, retries, and offline requirements.
3. Choose one primary cache owner for each resource.
4. Define invalidation after mutations and behavior for partial failures.
5. Verify cancellation, race handling, authentication boundaries, and tests.

Never assume cached data is fresh or authorized. Enforce access control on the server.

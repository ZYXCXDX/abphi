# Client-state options catalog

Client state is data whose authoritative lifecycle is local to the interface or user interaction rather than a remote server record.

| Option | Best fit | Trade-offs |
|---|---|---|
| React Context and reducers | Small shared state scoped to a component subtree | Built-in and dependency-free; broad context updates can become costly. |
| Zustand | Lightweight shared state with selectors | Simple adoption; establish store boundaries and avoid using it as a server cache. |
| Redux Toolkit | Large applications needing explicit actions, middleware, and tooling | Strong conventions and debugging; more structure than small apps require. |
| Jotai | Atom-oriented state with granular composition | Flexible fine-grained state; understand atom lifecycle and derived dependencies. |
| Pinia | Vue applications needing an idiomatic store | First-class Vue integration; avoid adding it when component state is enough. |
| XState | Complex workflows and explicit state transitions | Strong state modeling; extra concepts for simple forms or toggles. |

## Selection procedure

1. Identify whether the value is ephemeral UI state, durable user data, or server-owned data.
2. Prefer component/local state for isolated concerns.
3. Add a shared store when multiple components need coordinated access or transitions.
4. Use state machines for complex lifecycles with explicit states and guarded transitions.
5. Test transition, reset, persistence, and concurrent-update behavior.

Never store secrets in browser state or treat local state as an authorization boundary.

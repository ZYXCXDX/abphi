# Cache and invalidation

Caching avoids repeating valid work; invalidation protects correctness.

## Task fingerprint
Include canonical task definition, relevant instructions and skill versions, normalized input hashes, dependency output hashes, relevant toolchain versions, and any model/provider identity that can materially change the output.

## Safe reuse
A cache hit is eligible only when the fingerprint matches, all referenced artifacts exist and match checksums, required dependencies are still valid, and the output contract and gates remain compatible.

## Avoid caching
Do not blindly cache external side effects, live data, time-sensitive research, nondeterministic actions, or outputs whose validity depends on unrecorded environment state.

## Invalidation
Invalidate when inputs, dependencies, instructions, schemas, toolchain, policy, or contract changes. Prefer incremental recomputation of affected tasks over a full rebuild.

## Cache provenance
Record creation time, producing worker and tool versions, source fingerprint, verification outcome, and retention policy. A cache result is a candidate, not proof of correctness.

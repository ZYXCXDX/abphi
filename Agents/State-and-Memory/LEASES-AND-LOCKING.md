# Leases and locking

Leases coordinate task ownership across workers and sessions.

## Lease fields
Task or resource ID, owner/worker ID, acquired time, expiration, heartbeat time, and monotonically increasing fencing generation.

## Acquisition
Acquire atomically. A second worker must not assume ownership while an unexpired lease exists. Lease duration is configurable by task class and environment; one fixed TTL is not appropriate for every workload.

## Heartbeat and expiry
Workers renew before expiry. A stale lease may be reclaimed only through an atomic compare-and-swap or equivalent transaction that increments the fencing generation.

## Fencing
Every publish or state mutation must carry the current generation. Reject a result from an older generation even if the stale worker has resumed after a pause. TTL alone does not prevent stale writes.

## Lock ordering
Use a documented global ordering when acquiring multiple locks. Avoid holding a lock while waiting for a model response or a long external process. Prefer short critical sections around state transitions and publication.

## Degraded environments
If safe cross-process locking is unavailable, restrict execution to one writer or use a transactional store. Do not silently continue with unsafe concurrent writes.

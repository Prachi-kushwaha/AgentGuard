# Idempotency API Reference

AgentGuard's idempotency subsystem provides in-memory coordination for concurrent function executions using idempotency keys.

It prevents concurrent callers from executing the same logical operation simultaneously when they provide the same idempotency key and matching inputs. Completed executions can return cached results, while reuse of an idempotency key with different inputs is rejected.

The subsystem uses request fingerprints to identify input equivalence and thread synchronization to coordinate concurrent callers. The current implementation is process-local and in-memory, meaning it does not provide persistence across process restarts or coordination across multiple processes.

## Modules

### Idempotency Store

Provides in-memory idempotency coordination for concurrent function calls.

The store associates an idempotency key with a request fingerprint and execution status. It determines whether a caller should execute an operation, wait for an existing execution, or reuse a previously completed result.

A `Condition` is used to synchronize concurrent threads and notify waiting callers when an execution completes or its in-progress entry is removed.

The store supports:

- **Execution admission:** Allows the first caller using a key to become the executor.
- **Concurrent waiting:** Makes matching callers wait while an operation is in progress.
- **Result reuse:** Returns a previously cached result for completed executions.
- **Fingerprint conflict detection:** Rejects reuse of a key with different inputs.
- **Wait deadlines:** Limits how long callers can wait for an existing execution.
- **Failure handling:** Removes in-progress entries after execution failures, allowing subsequent callers to attempt execution again.

::: agentguard.idempotency.IdempotencyStore

### Idempotency Entry

Defines the entry associated with an idempotency key within the store.

`IdempotencyEntry` tracks the request fingerprint, execution status, and cached result. It represents the state maintained by the store for an individual logical operation.

::: agentguard.idempotency.IdempotencyEntry

### Request Fingerprinting

Provides the mechanism for generating a fingerprint from positional and keyword arguments.

The store serializes the input arguments using `pickle` and computes a SHA-256 digest. This fingerprint is used to determine whether a subsequent request using the same idempotency key represents the same input.

The fingerprinting mechanism is serialization-dependent and is not intended to provide a canonical representation across Python versions or programming languages.

::: agentguard.idempotency.IdempotencyStore.fingerprint

### Idempotency Conflict

Defines the exception raised when an idempotency key is reused with a different request fingerprint.

A key is expected to identify the same logical request. Reusing an existing key with different inputs is rejected rather than executing the new request or returning the previous result.

::: agentguard.idempotency.IdempotencyConflict

### Idempotency Wait Timeout

Defines the exception raised when a caller waiting for an existing in-progress execution exceeds the configured waiting deadline.

This timeout applies to the caller waiting for another execution to finish. It does not necessarily indicate that the underlying operation itself has timed out or failed.

::: agentguard.idempotency.IdempotencyWaitTimeout
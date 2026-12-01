# Execution Context API Reference

AgentGuard's execution context subsystem manages the runtime state and metadata associated with an individual execution.

`ExecutionContext` holds the execution identity, lifecycle timestamps, attempt tracking, deadlines, cancellation state, results, and retry history. It is mutable because the execution engine updates it as execution progresses.

The subsystem also provides execution eligibility validation, ensuring that an execution satisfies lifecycle, cancellation, attempt-limit, and deadline constraints before starting or restarting an attempt.

## Runtime Execution States

An execution context represents the runtime lifecycle of an execution.

The context recognizes the following lifecycle states:

| State | Description |
|---|---|
| `CREATED` | The execution context has been created and has not yet entered an execution attempt. |
| `RUNNING` | An execution attempt is currently active. |
| `RETRYING` | The execution is prepared to enter another attempt. |
| `COMPLETED` | The execution has completed successfully. |
| `FAILED` | The execution has failed. |
| `CANCELLED` | The execution has been cancelled. |

These runtime states are distinct from persisted operation lifecycle states. The execution context tracks runtime execution progress rather than persisted operation ownership and recovery lifecycle.

## Modules

### Execution Context

Defines the mutable `ExecutionContext` data structure used by the execution engine to manage an individual execution.

The context contains:

- **Execution identity:** `execution_id`, `parent_execution_id`, and `function_name`.
- **Lifecycle timestamps:** `created_at`, `started_at`, and `start_time_monotonic`.
- **Deadline:** `deadline`, represented using monotonic time.
- **Execution state:** `status`.
- **Attempt tracking:** `attempt_number` and `max_attempts`.
- **Failure information:** `last_error` and `failure_reason`.
- **Execution result:** `results`.
- **Idempotency association:** `idempotency_key`.
- **Cancellation state:** `cancellation_requested`.
- **Retry history:** `retry_history`.
- **Extension metadata:** `metadata`.

The context validates its structural invariants during initialization. Validation ensures that the execution identity, attempt configuration, lifecycle state, and timestamps are internally consistent.

When the context is in `RUNNING`, both `started_at` and `start_time_monotonic` must be present.

::: agentguard.execution_context.ExecutionContext

### Execution Validation

Provides the mechanism for determining whether an execution context is eligible to begin a new execution attempt.

`validate_execution()` checks the context before execution starts or restarts. It rejects execution when cancellation has been requested, when the lifecycle state is not eligible, when the attempt budget has been exhausted, or when the execution deadline has expired.

Only `CREATED` and `RETRYING` contexts are eligible to enter a new attempt through this validation path.

::: agentguard.execution_context.validate_execution

### Execution Rejection

Defines the exception raised when an execution is rejected before an attempt begins.

`ExecutionRejected` represents a lifecycle or policy rejection rather than an exception raised by the user function itself.

Rejections may occur when cancellation has been requested, the context is in an invalid lifecycle state, the maximum number of attempts has been reached, or the execution deadline has expired.

::: agentguard.execution_context.ExecutionRejected
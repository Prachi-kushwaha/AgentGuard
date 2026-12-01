# Execution Policy API Reference

AgentGuard's execution policy subsystem defines the execution limits and retry eligibility rules for managed operations.

`ExecutionPolicy` separates retry configuration from execution logic. It specifies the maximum number of execution attempts permitted and the exception types that qualify for retry. The execution engine consumes this policy to determine whether a failed attempt should be retried or whether the failure should propagate.

## Policy Configuration

An execution policy defines the rules governing execution attempts and retry eligibility.

| Parameter | Description |
|---|---|
| `max_attempts` | Maximum number of execution attempts permitted, including the initial attempt. |
| `retry_on` | Tuple of exception types eligible for retry. |

The policy is immutable, preventing retry configuration from being accidentally modified while an execution is in progress.

## Modules

### Execution Policy

Defines the immutable `ExecutionPolicy` configuration object consumed by the execution engine.

The policy determines the total execution attempt limit and the exception types that qualify for retry.

Configuration validation is performed during initialization:

- `max_attempts` must be an integer and cannot be less than 1.
- Boolean values are rejected as attempt limits.
- `retry_on` must be a tuple.
- Each entry in `retry_on` must be an `Exception` subclass.
- Exception instances and `BaseException` subclasses that are not `Exception` subclasses are rejected.

The engine uses the configured exception types to determine whether a failure qualifies for another execution attempt.

::: agentguard.execution_policy.ExecutionPolicy
# State Transition API Reference

AgentGuard's state transition subsystem is responsible for validating and managing state changes throughout the execution lifecycle.

It provides two transition mechanisms: runtime state transitions for mutable execution contexts and operation state transitions for immutable operation records. State transitions are validated against their respective rules to ensure that execution state changes remain consistent and controlled.

The subsystem also validates state-specific payload invariants to ensure that operation records accurately represent their target lifecycle state.

## Allowed Transitions

The runtime state machine defines the permitted transitions between execution lifecycle states.

```python
ALLOWED_TRANSITIONS = {
    "CREATED": {"RUNNING", "CANCELLED", "FAILED"},
    "RUNNING": {"FAILED", "COMPLETED", "CANCELLED", "RETRYING"},
    "RETRYING": {"RUNNING", "FAILED", "CANCELLED"},
    "CANCELLED": set(),
    "FAILED": set(),
    "COMPLETED": set(),
}
```

The transition map defines which states an execution can move into from its current state.

| Current State | Allowed Next States |
|---|---|
| `CREATED` | `RUNNING`, `CANCELLED`, `FAILED` |
| `RUNNING` | `FAILED`, `COMPLETED`, `CANCELLED`, `RETRYING` |
| `RETRYING` | `RUNNING`, `FAILED`, `CANCELLED` |
| `CANCELLED` | None |
| `FAILED` | None |
| `COMPLETED` | None |

Terminal states (`CANCELLED`, `FAILED`, and `COMPLETED`) do not permit further runtime transitions under this transition map.

## Modules

### Runtime State Transition

Provides the transition mechanism for mutable `ExecutionContext` objects. It validates runtime state transitions against the allowed transition rules and updates the context in place.

When an execution transitions into `RUNNING`, the transition function initializes the execution timestamps. The wall-clock timestamp provides an externally meaningful timestamp, while the monotonic timestamp is used for measuring elapsed time and deadline enforcement.

::: agentguard.transition.transition

### Operation State Transition

Provides the transition mechanism for immutable `OperationRecord` objects. It validates the requested state transition against the operation state machine and the specified transition actor.

Rather than mutating the existing record, it returns a new record with the updated status and timestamp.

::: agentguard.transition.operation_transition

### Transition Payload Validation

Validates the payload of an updated operation record against the invariants associated with its target lifecycle state.

Transition validation determines whether a state change is permitted, while payload validation ensures that the resulting record is consistent with the state it represents.

For example:

- `COMPLETED` operations must not contain an error.
- `FAILED` operations must contain an error.
- `UNKNOWN` operations must contain an explanation of the uncertain outcome.

::: agentguard.transition_validation.validate_transition_payload

### Transition Payload Exceptions

Defines the exception raised when an updated operation record violates a target-state payload invariant.

`InvalidOperationTransitionPayload` distinguishes payload validation failures from state-transition topology or actor-authorization failures.

::: agentguard.transition_validation.InvalidOperationTransitionPayload
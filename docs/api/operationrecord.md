# Operation Record API Reference

The `OperationRecord` represents an immutable snapshot of an operation's persisted execution state.

It stores the identity of a logical operation, its execution outcome, idempotency information, retry and recovery history, timestamps, and associated metadata. Operation records provide a structured representation of an operation that can be used by execution coordination, persistence backends, state transition validation, and recovery workflows.

The record validates its structural invariants upon initialization. However, it does not enforce lifecycle transition rules, as transition enforcement is handled by the state-management and backend layers.

## Operation States

`OperationStates` defines the lifecycle states that an operation record is allowed to represent.

```python
class OperationStates(Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
```

These states define the recognized status values for an `OperationRecord`. State membership validation ensures that the record represents a known operation state, but does not determine whether a transition between states is permitted.

## Modules

### Operation Record

Defines the immutable `OperationRecord` data structure used to represent the persisted state of a logical operation.

The record includes operation identity, idempotency information, function identity, input fingerprints, execution status, results, error information, versioning, timestamps, execution attempt counters, recovery attempt counters, and metadata.

The record is frozen to prevent direct mutation. State updates are expected to produce a new record, typically through `dataclasses.replace()`, allowing updated records to be validated and persisted explicitly.

::: agentguard.operation_record.OperationRecord

### Operation States

Defines the enumeration of recognized operation lifecycle states.

`OperationStates` ensures that operation records use supported state values rather than arbitrary status strings. It validates state membership but does not enforce transition topology.

::: agentguard.operation_record.OperationStates
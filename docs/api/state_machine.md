# Operation State Machine API Reference

AgentGuard's operation state machine defines the permitted lifecycle transitions of persisted operations and the actors authorized to perform those transitions.

It separates transition topology from actor authorization. The state machine determines whether a transition is structurally allowed, while the actor mapping determines which subsystem is permitted to perform that specific transition.

This separation ensures that a transition is not accepted solely because its destination state is valid. The transition must also be performed by the subsystem responsible for that lifecycle action.

## Operation States

`OperationState` defines the lifecycle states an operation can occupy.

```python
class OperationState(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    UNKNOWN = "UNKNOWN"
    RECOVERING = "RECOVERING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
```

These states represent the persisted lifecycle of an operation, including normal execution, uncertain outcomes, recovery, and terminal states.

## Allowed Transitions

`ALLOWED_TRANSITIONS` defines the state-machine topology.

Each state maps to a set of permitted destination states. This determines whether a transition is structurally allowed, independently of which subsystem is authorized to perform it.

```python
ALLOWED_TRANSITIONS = {
    OperationState.PENDING: {
        OperationState.RUNNING,
    },
    OperationState.RUNNING: {
        OperationState.COMPLETED,
        OperationState.FAILED,
        OperationState.UNKNOWN,
    },
    OperationState.UNKNOWN: {
        OperationState.RECOVERING,
    },
    OperationState.RECOVERING: {
        OperationState.COMPLETED,
        OperationState.FAILED,
        OperationState.UNKNOWN,
        OperationState.RUNNING,
    },
    OperationState.COMPLETED: set(),
    OperationState.FAILED: set(),
}
```

| Current State | Allowed Next States |
|---|---|
| `PENDING` | `RUNNING` |
| `RUNNING` | `COMPLETED`, `FAILED`, `UNKNOWN` |
| `UNKNOWN` | `RECOVERING` |
| `RECOVERING` | `COMPLETED`, `FAILED`, `UNKNOWN`, `RUNNING` |
| `COMPLETED` | None |
| `FAILED` | None |

`COMPLETED` and `FAILED` are terminal states within this state machine and have no outgoing transitions.

## Transition Actors

`TransitionActor` identifies the subsystem responsible for performing a lifecycle transition.

```python
class TransitionActor(str, Enum):
    EXECUTION = "EXECUTION"
    RECOVERY = "RECOVERY"
    CLAIM = "CLAIM"
```

The actor is validated independently from the structural transition rules. This prevents a subsystem from performing a transition merely because that transition is structurally permitted.

### Actor Responsibilities

| Actor | Responsibility |
|---|---|
| `CLAIM` | Establishes initial execution ownership by transitioning an operation from `PENDING` to `RUNNING`. |
| `EXECUTION` | Handles normal execution lifecycle outcomes, including completion, failure, and uncertain execution outcomes. |
| `RECOVERY` | Reconciles uncertain operations, resolves outcomes, or hands an operation back to execution. |

## Transition Authorization

`TRANSITION_ACTORS` maps each permitted state transition to the actor authorized to perform it.

```python
TRANSITION_ACTORS = {
    (OperationState.PENDING, OperationState.RUNNING):
        TransitionActor.CLAIM,

    (OperationState.RUNNING, OperationState.COMPLETED):
        TransitionActor.EXECUTION,

    (OperationState.RUNNING, OperationState.FAILED):
        TransitionActor.EXECUTION,

    (OperationState.RUNNING, OperationState.UNKNOWN):
        TransitionActor.EXECUTION,

    (OperationState.UNKNOWN, OperationState.RECOVERING):
        TransitionActor.RECOVERY,

    (OperationState.RECOVERING, OperationState.COMPLETED):
        TransitionActor.RECOVERY,

    (OperationState.RECOVERING, OperationState.FAILED):
        TransitionActor.RECOVERY,

    (OperationState.RECOVERING, OperationState.UNKNOWN):
        TransitionActor.RECOVERY,

    (OperationState.RECOVERING, OperationState.RUNNING):
        TransitionActor.RECOVERY,
}
```

Authorization is transition-specific rather than based solely on the actor's general capabilities.

For example, `RECOVERY` is authorized to transition an operation from `RECOVERING` to `RUNNING` as part of a controlled handoff. This does not make `RECOVERY` the actor responsible for ordinary execution transitions from `RUNNING`.

## Modules

### Transition Validation

Provides the validation mechanism for operation state transitions.

`validate_transition()` validates both the structural transition rules and actor authorization. It accepts string or enum state values, normalizes them into `OperationState` instances, validates the transition topology, and verifies that the supplied actor is authorized for the exact transition.

This function validates transition policy only. It does not persist records, verify ownership tokens, perform atomic version checks, or guarantee that the current state has not changed concurrently. Those guarantees belong to the backend transition operation.

::: agentguard.state_machine.validate_transition

### Invalid Operation Transition

Defines the exception raised when a requested state transition violates the state machine.

This includes invalid state values, structurally forbidden transitions, and transitions attempted by an unauthorized actor.

::: agentguard.state_machine.InvalidOperationTransition
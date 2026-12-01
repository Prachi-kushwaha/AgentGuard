from functools import wraps
from typing import Any, Callable

_UNSET = object()


def guard(
    self,
    *,
    policy=None,
    backoff=None,
    timeout=None,
    attempt_timeout=None,
    idempotency_key=None,
    owner_id=None,
    scope_id="default",
):
    """
    Decorate a function to execute it through AgentGuard.

    Execution controls can be overridden per invocation.

    Reserved invocation-level keyword arguments:
        policy
        backoff
        timeout
        attempt_timeout
        idempotency_key
        owner_id
        scope_id
    """

    def decorator(func):

        # Register the original function exactly once.
        self.registry.register(func)

        @wraps(func)
        def wrapper(*args, **kwargs):

            # Extract invocation-specific controls.
            # These are not forwarded to the underlying function.
            call_policy = kwargs.pop("policy", policy)
            call_backoff = kwargs.pop("backoff", backoff)
            call_timeout = kwargs.pop("timeout", timeout)
            call_attempt_timeout = kwargs.pop(
                "attempt_timeout",
                attempt_timeout,
            )

            call_idempotency_key = kwargs.pop(
                "idempotency_key",
                idempotency_key,
            )

            call_owner_id = kwargs.pop("owner_id", owner_id)
            call_scope_id = kwargs.pop("scope_id", scope_id)

            # Allow idempotency keys to be generated dynamically.
            # Callable receives the actual function arguments.
            if callable(call_idempotency_key):
                call_idempotency_key = call_idempotency_key(
                    *args,
                    **kwargs,
                )

            return self.execute(
                func.__name__,
                *args,
                policy=call_policy,
                backoff=call_backoff,
                timeout=call_timeout,
                attempt_timeout=call_attempt_timeout,
                idempotency_key=call_idempotency_key,
                owner_id=call_owner_id,
                scope_id=call_scope_id,
                **kwargs,
            )

        return wrapper

    return decorator
# Guard API Reference

The guard decorator integrates functions with AgentGuard's managed execution system. It registers the original function with the execution registry and wraps it so that calls are routed through the AgentGuard execution engine.

The decorator supports execution-level configuration and invocation-level overrides, allowing execution policies, retry behavior, timeouts, idempotency, ownership, and scopes to be configured either when decorating a function or when invoking it.

## Guard Configuration

The `guard()` decorator supports the following configuration parameters:

| Parameter | Description |
|---|---|
| `policy` | Execution policy controlling attempt limits and retry eligibility. |
| `backoff` | Backoff configuration controlling retry delay behavior. |
| `timeout` | Overall execution timeout. |
| `attempt_timeout` | Timeout for an individual execution attempt. |
| `idempotency_key` | Idempotency identifier or callable that generates one dynamically. |
| `owner_id` | Owner identifier associated with the execution. |
| `scope_id` | Scope identifier used to organize or isolate operations. Defaults to `"default"`. |

Configuration values can be provided when decorating a function and overridden when the function is invoked.

## Modules

### Function Registration

When a function is decorated, AgentGuard registers the original function with its function registry.

Registration occurs once during decoration, rather than on every invocation. The original function is retained as the registered callable, while the wrapper routes calls through the execution engine.

### Invocation-Level Overrides

The wrapper extracts reserved execution-control keyword arguments from the invocation.

These parameters are consumed by AgentGuard and are not forwarded to the underlying function:

- `policy`
- `backoff`
- `timeout`
- `attempt_timeout`
- `idempotency_key`
- `owner_id`
- `scope_id`

If an invocation provides one of these values, it overrides the configuration supplied when the function was decorated.

Otherwise, the decorator-level value is used.

### Dynamic Idempotency Keys

The `idempotency_key` parameter can also be a callable.

When callable, it receives the actual function arguments and keyword arguments and is evaluated at invocation time to generate the idempotency key.

This allows idempotency keys to be derived dynamically from the function's input.

### Managed Execution

The decorated function is executed through AgentGuard's `execute()` method.

The wrapper passes the registered function name, positional arguments, remaining keyword arguments, and execution controls to the engine. The execution engine is responsible for applying the configured execution behavior.

### Function Metadata Preservation

The decorator uses `functools.wraps` to preserve metadata from the original function on the wrapped callable, including attributes such as the function name, documentation string, and module information.

### API Reference

::: agentguard.decorator

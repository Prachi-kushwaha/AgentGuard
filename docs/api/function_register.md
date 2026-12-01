# Function Registry API Reference

AgentGuard's function registry provides a centralized mapping between function names and callable objects available to the execution engine.

The `FunctionRegister` class enables functions to be registered, retrieved, removed, and enumerated by name. This allows the execution engine and orchestration components to dynamically resolve function references without managing callable objects throughout the execution lifecycle.

## Registry Operations

The registry maintains a mapping between function names and their callable objects.

| Method | Description |
|---|---|
| `register(func)` | Registers a callable using its function name. Duplicate names are rejected. |
| `retrieve(name)` | Retrieves a registered callable by name. |
| `unregister(name)` | Removes a registered callable by name. |
| `enlist()` | Returns a list of currently registered function names. |

Each registry instance maintains its own function mapping. Registered functions are not automatically shared across registry instances.

## Modules

### Function Registry

`FunctionRegister` maintains the mapping between function names and callable objects.

Functions are registered using their `__name__` attribute. Names must be unique within a registry instance. Duplicate registrations raise a `ValueError` rather than silently overwriting an existing function.

The registry supports decorator-based registration because `register()` returns the original function.

```python
registry = FunctionRegister()

@registry.register
def process_data():
    return "processed"
```

### Function Retrieval

`retrieve(name)` returns the callable associated with the specified name.

If the name does not exist in the registry, a `ValueError` is raised.

### Function Unregistration

`unregister(name)` removes the name-to-function mapping from the registry.

Unregistration does not modify the original function object or invalidate references to the function held elsewhere. If the name is not registered, a `ValueError` is raised.

### Function Enumeration

`enlist()` returns a new list containing the names of all registered functions.

The returned list contains the registry keys and does not expose the underlying dictionary directly.

### API Reference

::: agentguard.function_register.FunctionRegister


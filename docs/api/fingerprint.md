# Fingerprinting API Reference

AgentGuard's fingerprinting subsystem provides deterministic input fingerprinting for function executions.

It normalizes function arguments, resolves positional and keyword arguments against the function signature, applies default values, and canonicalizes supported Python data types into a deterministic representation. The canonical representation is serialized and hashed using SHA-256 to produce a fingerprint.

Fingerprints allow AgentGuard to compare logical requests based on their inputs, supporting idempotency and detection of idempotency-key reuse with different arguments.

## Modules

### Fingerprint Generation

Provides the mechanism for generating a deterministic SHA-256 fingerprint for a function call.

`generate_fingerprint()` binds the supplied arguments to the function signature, applies default values, canonicalizes the resulting argument structure, serializes it into deterministic JSON, and produces a SHA-256 digest.

The fingerprint format is versioned to allow canonicalization rules to evolve without silently changing the meaning of fingerprints generated under earlier formats.

::: agentguard.fingerprint.generate_fingerprint

### Argument Binding

Provides the mechanism for normalizing function arguments according to the function's signature.

`bind_arguments()` resolves positional arguments, keyword arguments, and default values into a consistent parameter mapping. This ensures that logically equivalent calls, such as supplying a parameter positionally or by keyword, can produce the same argument representation.

::: agentguard.fingerprint.bind_arguments

### Canonicalization

Provides the mechanism for converting supported Python values into a deterministic, type-tagged representation.

`canonicalize()` recursively transforms supported values into a canonical structure that can be serialized and hashed.

The canonicalization process preserves type distinctions, normalizes timezone-aware datetimes to UTC, sorts dictionary keys, and rejects unsupported values, circular references, and excessive nesting.

Supported types include:

- `None`
- `bool`
- `int`
- `float` — finite values only
- `str`
- `bytes`
- Timezone-aware `datetime`
- `list`
- `tuple`
- `dict` — string keys only

The canonicalizer preserves distinctions between types. For example, `True`, `1`, and `"1"` are represented differently.

::: agentguard.fingerprint.canonicalize

### Fingerprint Errors

Defines the exception raised when an argument cannot be reliably fingerprinted.

`FingerprintError` is raised when the fingerprinting process encounters unsupported types, circular references, excessive nesting, naive datetimes, non-finite floating-point values, or dictionaries containing non-string keys.

Rather than producing an unreliable fingerprint, the subsystem rejects values that cannot be normalized under its canonicalization contract.

::: agentguard.fingerprint.FingerprintError
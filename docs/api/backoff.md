# Backoff Policy API Reference

AgentGuard's backoff subsystem defines the delay strategy used between retry attempts when an execution fails and is eligible for retry.

The `BackoffPolicy` uses exponential backoff with a configurable initial delay, multiplier, maximum delay, and optional full jitter. The policy is immutable after initialization, and its configuration is validated to prevent invalid retry schedules.

## Backoff Strategy

The backoff policy calculates retry delays using exponential growth.

For a retry number \(n\), the delay before jitter is applied is calculated as:

\[
d_n = \min\left(d_0 \times m^{n-1},\ d_{\max}\right)
\]

Where:

- \(d_0\) is the initial delay.
- \(m\) is the multiplier.
- \(n\) is the retry number, starting at 1.
- \(d_{\max}\) is the maximum delay.

When jitter is enabled, full jitter is applied:

\[
d_{\text{actual}} \sim U(0,d_n)
\]

This randomizes the delay between zero and the calculated exponential delay, helping reduce synchronized retry behavior when multiple executions encounter failures simultaneously.

## Modules

### Backoff Policy

Defines the immutable configuration object used to control retry delay calculations.

`BackoffPolicy` configures the initial retry delay, exponential multiplier, maximum delay, and whether full jitter is applied.

The policy validates its configuration during initialization:

- `initial_delay` must be a finite numeric value greater than zero.
- `multiplier` must be finite and greater than or equal to one.
- `max_delay` must be finite and greater than or equal to `initial_delay`.
- `jitter` must be a boolean.

::: agentguard.backoff.BackoffPolicy

### Delay Calculation

Provides the mechanism for calculating the delay before a specific retry attempt.

`calculate_delay()` accepts a retry number starting at 1 and calculates the capped exponential delay. When jitter is enabled, the calculated delay is randomized using full jitter.

Retry numbering follows the exponential schedule:

| Retry Number | Delay Before Jitter |
|---|---|
| `1` | `initial_delay` |
| `2` | `initial_delay × multiplier` |
| `3` | `initial_delay × multiplier²` |
| `4` | `initial_delay × multiplier³` |
| `n` | `initial_delay × multiplier^(n-1)`, capped by `max_delay` |

The retry number must be an integer greater than or equal to 1. Boolean values are explicitly rejected.

::: agentguard.backoff.BackoffPolicy.calculate_delay
---
name: logging
description: Use when adding or reviewing log lines, choosing between a log, a metric and a trace attribute, or deciding what a high-volume path may emit.
---

# Logging

Owns what is logged, at what level, and where routine detail goes instead.

- Default to no log line. Loops, handlers and per-request branches run constantly, so a routine line there becomes thousands of entries a day.
- Leave the normal, expected path unlogged: a guard that skips an item, a branch hit on every request, a routine success. The absence of an error is the signal.
- A high-volume path emits no routine logs; per-item visibility there is a metric counter.
- Log only the abnormal: real errors with their context, and facts that happen once per process, such as startup configuration or a migration running.
- A line kept only for debugging goes at debug level. Per-operation detail goes on the current trace span as an attribute, not in a new record.
- Instrumentation already records an unhandled exception that reaches the global handler; don't log it again.
- When in doubt, don't log; a missing line is cheap to add later.

```text
A queue consumer skips a message it does not handle.   No log line; count it in a metric.
The consumer fails to parse a message.                 Log the error with the message id.
The service starts.                                    Log its configuration once.
```

## Check

For each new log line, name the abnormal event or once-per-process fact it records, and flag any line on a hot path or narrating the normal path.

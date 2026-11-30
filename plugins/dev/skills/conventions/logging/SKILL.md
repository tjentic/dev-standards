---
name: logging
description: Use when adding or reviewing log lines, choosing between a log, a metric and a trace attribute, or deciding what a high-volume path may emit.
---

# Logging

Owns what is logged, at what level, and where routine detail goes instead.

## Agreed

- Default to no log line. Logging is not free: loops, message handlers and per-request branches run constantly, so one routine line on them becomes thousands of entries a day and real ingestion cost. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md).
- Never log the normal, expected path: a guard that skips an item, a branch hit on every request, a line saying a routine thing succeeded. The absence of an error is the signal. Why: narrated success buries the few lines that matter. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md).
- A high-volume path emits no routine logs. Per-item visibility there is a metric counter, not a log line. Why: a line per item is a firehose. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md).
- Log only the abnormal: real errors with their context, and facts that happen once per process, such as startup configuration or a migration running. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md).
- A line kept only for debugging goes at debug level, which is off in production until someone needs it. Per-operation detail goes on the current trace span as an attribute, not in a new record, because the span is exported anyway. Why: the cost arrives only when someone is investigating. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md) (telemetry cost).
- Don't log again what instrumentation already records. An unhandled exception that reaches the global handler is already on the request's span. Why: a second record doubles the cost and the noise. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md) (telemetry cost).
- When in doubt, don't log. A missing line is cheap to add later; a firehose is expensive at once. Source: [TJ Agents `company:logging`](https://github.com/tj-agents/company/blob/db2ceba8edfd88aeb3210fea50bed8a1685caa79/plugins/company/skills/logging/SKILL.md).

```text
A queue consumer skips a message it does not handle.   No log line; count it in a metric.
The consumer fails to parse a message.                 Log the error with the message id.
The service starts.                                    Log its configuration once.
```

## Check

For each new log line, name the abnormal event or once-per-process fact it records, and flag any line on a hot path or narrating the normal path.

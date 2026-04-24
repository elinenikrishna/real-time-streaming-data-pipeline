# Operations Runbook

## Common Issues

### High rejected event count
Check:
- missing required fields
- invalid timestamp format
- unsupported currency
- negative amount
- invalid status

### High duplicate count
Check:
- producer retry behavior
- event_id generation logic
- upstream duplicate delivery

### High risk spike
Check:
- merchant category
- channel
- recent transaction volume
- risk score distribution

## Operational Metrics

- total_events
- processed_events
- rejected_events
- duplicate_events
- high_risk_events
- approved_events
- declined_events
- pending_events

## Recovery Strategy

1. Isolate rejected events.
2. Fix schema or source issue.
3. Replay corrected records.
4. Validate downstream metrics.

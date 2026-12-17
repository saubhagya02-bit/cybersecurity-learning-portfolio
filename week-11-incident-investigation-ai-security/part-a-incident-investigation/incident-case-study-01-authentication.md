# Incident Case Study 01 – Repeated Authentication Failures

## Incident overview

### Incident title
Repeated Authentication Failures – Simulated Investigation

### Initial alert
A monitoring system identifies five failed authentication events associated with the same user account and source IP address within a short time window.

### Investigation objective
Determine whether the repeated authentication failures represent ordinary user activity, a configuration problem or potentially suspicious authentication activity.

The investigation will use a controlled synthetic event dataset. No real user accounts or external systems are involved.

## Scope

### Included in the investigation

- Synthetic authentication event records.
- Event timestamps.
- User account identifiers.
- Source IP addresses.
- Authentication results.
- Relevant event descriptions.
- Chronological event reconstruction.
- Alternative explanations and response recommendations.

### Excluded from the investigation

- Accessing real user accounts.
- Attempting authentication against external systems.
- Collecting real passwords or credentials.
- Making changes to real accounts or systems.
- Claiming that an actual security incident occurred.

## Affected assets

| Asset | Description |
|---|---|
| Authentication service | Hypothetical service recording login attempts. |
| User account | `charlie`, used in the synthetic dataset. |
| Event records | Synthetic authentication logs. |
| Monitoring system | Local Python-based event-analysis script. |

## Initial detection information

| Field | Initial observation |
|---|---|
| Detection ID | UC-01 |
| Event type | Authentication failure |
| User | `charlie` |
| Source IP | `192.0.2.12` |
| Number of failures | 5 |
| Detection window | 5 minutes |
| Dataset type | Synthetic |
| Initial severity | Medium – requires investigation |

The source IP address belongs to the documentation-only IPv4 range `192.0.2.0/24`. It is used here as an example value, not as evidence of a real external source.

## Initial hypothesis

Five failed authentication events for the same user and source IP within five minutes may indicate suspicious authentication activity.

However, repeated failures alone do not establish that an account was compromised.

## Alternative explanations

Possible explanations include:

1. The user repeatedly entered an incorrect password.
2. An application or service attempted authentication with outdated credentials.
3. A legitimate user experienced a temporary authentication problem.
4. The event records were duplicated during collection or processing.
5. The activity represents an unauthorised attempt to access an account.

These explanations must be evaluated against the available evidence.

## Evidence sources

The investigation will examine:

- Synthetic authentication CSV records.
- Timestamp information.
- User and source IP fields.
- Authentication success or failure results.
- Event descriptions.
- Detection script output.

The original synthetic dataset will be preserved as the source evidence for this exercise.

## Planned investigation steps

1. Identify the relevant authentication records.
2. Verify the timestamps and required fields.
3. Group the events by user and source IP.
4. Reconstruct the chronological event sequence.
5. Identify confirmed observations and unverified hypotheses.
6. Consider alternative explanations.
7. Assess potential impact.
8. Recommend proportionate incident-response actions.

## Preliminary conclusion

The initial alert identifies repeated authentication failures that meet the configured detection threshold.

At this stage, the evidence supports further investigation but does not prove unauthorised access or account compromise.

A successful authentication record, account activity history, identity-provider logs and other relevant evidence would be needed to establish whether access was obtained.

## Investigation status

**Status:** Initial incident scope and hypothesis defined.

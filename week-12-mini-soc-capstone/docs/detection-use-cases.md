# Detection Use Cases

## Introduction

This document defines the security detection use cases implemented by the Mini SOC and Threat Detection Laboratory.

The detection rules analyse structured security event records and identify selected patterns that may require further investigation.

Three initial use cases are included:

- UC-01: Repeated authentication failures.
- UC-02: Successful login following repeated failures.
- UC-03: Unexpected privilege change.

The rules will be evaluated using synthetic normal, suspicious and boundary-case datasets.

## Common Detection Requirements

The detection engine requires structured event records containing relevant fields.

Common fields include:

| Field | Description |
|---|---|
| timestamp | Time when the event occurred |
| event_type | Type of recorded event |
| user | User associated with the event |
| source_ip | Source address, when available |
| result | Event outcome |
| details | Additional event information |

The privilege-change use case requires additional fields:

- actor
- target_user
- previous_role
- new_role

All timestamps will use a consistent UTC representation.

## UC-01 – Repeated Authentication Failures

### Objective

Identify repeated failed authentication events associated with the same user within a configured time window.

### Security Relevance

Repeated authentication failures may result from ordinary user mistakes, outdated credentials or potentially suspicious authentication activity.

The pattern should be investigated rather than automatically treated as proof of an attack.

### Required Fields

- timestamp
- event_type
- user
- source_ip
- result

### Detection Logic

The rule will:

1. Select authentication events.
2. Identify failed authentication results.
3. Group relevant events using the configured grouping fields.
4. Examine the configured time window.
5. Generate an alert when the configured threshold is reached.

### Initial Configuration

| Setting | Initial value |
|---|---|
| Failure threshold | 5 events |
| Time window | 5 minutes |
| Grouping | User and source IP |
| Severity | Medium |

These are experimental project settings, not universal security standards.

### Expected Results

- A normal login should not generate an alert.
- Repeated failures below the threshold should not generate an alert.
- Reaching the configured threshold should generate an alert.

## UC-02 – Successful Login Following Repeated Failures

### Objective

Identify a successful authentication event that follows a defined sequence of repeated authentication failures.

### Security Relevance

A successful login following repeated failures may warrant investigation, especially when the events are associated with the same account.

However, this pattern may also result from a legitimate user correcting an incorrectly entered password.

### Required Fields

- timestamp
- event_type
- user
- source_ip
- result

### Detection Logic

The rule will:

1. Identify authentication failures associated with a user.
2. Evaluate whether the configured failure threshold was reached within the selected time window.
3. Examine subsequent authentication events.
4. Identify a successful login that matches the defined correlation conditions.
5. Generate a review alert when the complete sequence matches.

### Initial Configuration

| Setting | Initial value |
|---|---|
| Previous failure threshold | 5 events |
| Failure time window | 5 minutes |
| Correlation | Same user and source IP |
| Severity | Medium |

The implementation will document how it handles time ordering and events outside the correlation window.

### Expected Results

- A normal successful login should not generate an alert.
- Repeated failures without a subsequent successful login should not trigger this use case.
- A qualifying failure sequence followed by a successful login should generate an alert.

### Investigation Considerations

The alert should be reviewed alongside available device, session, MFA and account-owner evidence.

A matching sequence alone does not confirm unauthorised access.

## UC-03 – Unexpected Privilege Change

### Objective

Identify a successful privilege change that promotes a standard user account to an administrative role.

### Security Relevance

Unexpected privilege changes may increase the access available to an account.

However, legitimate administrative changes may be authorised and approved.

### Required Fields

- timestamp
- event_type
- actor
- target_user
- previous_role
- new_role
- result

### Detection Logic

The rule will:

1. Select role-change events.
2. Examine the previous and new roles.
3. Identify successful changes from a standard user role to an administrative role.
4. Generate an alert containing the actor, target user and role transition.

### Initial Configuration

| Setting | Initial value |
|---|---|
| Previous role | standard_user |
| New role | administrator |
| Event result | success |
| Severity | High |

### Expected Results

- An ordinary login should not generate an alert.
- A change between non-administrative roles should not match this specific rule.
- A successful standard-user-to-administrator change should generate an alert.
- A failed role-change event should not be reported as a successful privilege change.

### Investigation Considerations

The investigator should review:

- Whether the actor was authorised.
- Whether an approval record exists.
- Whether the change was expected.
- Whether subsequent administrative activity occurred.

The alert does not independently establish malicious intent.

## Normal and Boundary Test Coverage

Each detection use case will include normal and suspicious test cases.

Additional boundary tests will examine:

- Events immediately below the configured threshold.
- Events exactly at the threshold.
- Events outside the configured time window.
- Missing required fields.
- Invalid timestamps.
- Failed versus successful event results.

## Alert Information

Each generated alert should contain:

- Alert identifier.
- Detection use-case identifier.
- Detection description.
- Relevant user or target account.
- Event timestamp or time range.
- Supporting event references.
- Severity.
- Reason for detection.

Alerts will be stored as local evidence and reviewed during evaluation.

## Evaluation Criteria

The detection rules will be evaluated according to:

1. Whether the expected suspicious patterns are identified.
2. Whether normal behaviour is handled appropriately.
3. Whether boundary conditions are processed consistently.
4. Whether invalid event records are handled safely.
5. Whether each alert contains enough information for investigation.
6. Whether results can be reproduced using the documented datasets.

## Limitations

The detection rules are based on a limited set of event fields and predefined conditions.

They cannot establish user intent, prove account compromise or identify every possible form of suspicious activity.

Additional context and human investigation are required before making security conclusions.

## Conclusion

These three detection use cases provide the initial detection scope for the Mini SOC prototype.

Their explicit conditions, assumptions and expected results will guide the Python implementation and systematic evaluation.
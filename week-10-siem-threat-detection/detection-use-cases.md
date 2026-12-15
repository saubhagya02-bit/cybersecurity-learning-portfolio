# Detection Use Cases

## Objective

Define and document three security detection use cases using the synthetic event dataset created for Week 10.

The purpose is to develop testable detection hypotheses before implementing detection logic. Each use case identifies the expected normal behaviour, the pattern that requires investigation, the relevant event fields and possible alternative explanations.

All events used in this investigation are synthetic. The source IP addresses and account names are documentation examples, not real user activity.

## Dataset Overview

**Dataset:** `sample-events.csv`  
**Environment:** Local Ubuntu virtual machine  
**Analysis method:** CSV filtering and Python-based event analysis  
**Event sources:** Authentication, web and system

The dataset contains 15 synthetic event records:

| Event source | Number of events |
|---|---:|
| Authentication (`auth`) | 8 |
| Web (`web`) | 5 |
| System (`system`) | 2 |
| **Total** | **15** |

The dataset contains successful and unsuccessful login events, HTTP requests and privilege-change events.

## Detection Use Case 01 — Repeated Authentication Failures

### Detection hypothesis

If the same user account generates five or more failed login events from the same source IP address within five minutes, the activity should be flagged for investigation.

### Normal behaviour

- Users normally authenticate successfully.
- An occasional failed login can happen because of an incorrect password.
- A single failure should not automatically be considered malicious.

### Suspicious pattern

- Five or more failed login events.
- The same username is involved.
- The same source IP address is involved.
- Events occur within a five-minute time window.

### Required event fields

| Field | Purpose |
|---|---|
| `timestamp` | Determine the event time and time window |
| `source` | Identify authentication events |
| `event_type` | Identify login activity |
| `user` | Identify the account |
| `source_ip` | Identify the source address |
| `result` | Identify successful or failed attempts |

### Initial detection logic

```text
IF source = "auth"
AND event_type = "login"
AND result = "failure"
GROUP BY user and source_ip
WITHIN 5 minutes
IF count >= 5
THEN generate an alert for investigation
```

### Evidence in the synthetic dataset

The dataset contains five failed login events for:

- **User:** `charlie`
- **Source IP:** `192.0.2.12`
- **Time range:** 09:10:00–09:12:00

This matches the initial detection hypothesis.

### Alternative explanations

Repeated failures do not prove an account attack. Possible explanations include:

- A user repeatedly entering an incorrect password.
- An outdated application using an old password.
- An automated service attempting authentication with incorrect credentials.

Further investigation would be needed before determining the cause.

## Detection Use Case 02 — Repeated Unsuccessful HTTP Requests

### Detection hypothesis

If the same source IP address generates three or more unsuccessful requests to the same resource within two minutes, the activity should be flagged for investigation.

### Normal behaviour

- Users access valid application pages.
- A request may occasionally return HTTP 404 because a page does not exist.
- A single unsuccessful request does not necessarily indicate suspicious behaviour.

### Suspicious pattern

- Three or more unsuccessful HTTP requests.
- Requests originate from the same source IP address.
- Requests target the same resource.
- Events occur within a two-minute time window.

### Required event fields

| Field | Purpose |
|---|---|
| `timestamp` | Determine the event time |
| `source` | Identify web events |
| `event_type` | Identify HTTP requests |
| `source_ip` | Group requests by source |
| `resource` | Identify the requested resource |
| `result` | Identify unsuccessful requests |
| `details` | Provide additional event information |

### Initial detection logic

```text
IF source = "web"
AND event_type = "http_request"
AND result = "failure"
GROUP BY source_ip and resource
WITHIN 2 minutes
IF count >= 3
THEN generate an alert for investigation
```

### Evidence in the synthetic dataset

The dataset contains three unsuccessful requests with:

- **Source IP:** `192.0.2.11`
- **Resource:** `/missing-page`
- **Time range:** 09:17:00–09:17:20
- **Result:** HTTP 404

This matches the initial detection hypothesis.

### Alternative explanations

Repeated unsuccessful requests may result from:

- A broken link.
- An outdated bookmark.
- An application incorrectly requesting a resource.
- A user refreshing a page repeatedly.

The request pattern alone does not establish malicious intent.

## Detection Use Case 03 — Unrecognised Privilege Change

### Detection hypothesis

If a privilege-change event involves an account that is not included in the approved account list, the event should be flagged for investigation.

### Normal behaviour

- Approved administrators may perform authorised maintenance.
- Privilege changes should have an identifiable reason and appropriate authorisation.
- Expected administrative activity should be documented.

### Suspicious pattern

- An event has `privilege_change` as its event type.
- The account is not included in the approved account list.
- The event requires verification against administrative records.

### Required event fields

| Field | Purpose |
|---|---|
| `timestamp` | Identify when the change occurred |
| `source` | Identify system events |
| `event_type` | Identify privilege changes |
| `user` | Identify the account involved |
| `source_ip` | Provide source information |
| `result` | Identify the event result |
| `details` | Provide additional context |

### Initial detection logic

```text
IF source = "system"
AND event_type = "privilege_change"
AND user NOT IN approved_accounts
THEN generate an alert for investigation
```

For this synthetic dataset, the initial approved account list contains:

```text
admin
```

### Evidence in the synthetic dataset

Two privilege-change events are present:

| User | Source IP | Details | Initial interpretation |
|---|---|---|---|
| `admin` | `192.0.2.20` | Approved maintenance | Matches the approved account list |
| `unknown_user` | `192.0.2.21` | Unrecognised change record | Requires investigation |

The `unknown_user` event matches the initial detection hypothesis.

### Alternative explanations

An unfamiliar account does not automatically indicate unauthorised activity. Possible explanations include:

- The approved account list is incomplete.
- A legitimate account was recently created.
- Administrative records have not been updated.
- The event contains inaccurate or incomplete information.

The event should be checked against authorised account and change records.

## Detection Summary

| ID | Detection use case | Initial condition | Expected result |
|---|---|---|---|
| UC-01 | Repeated authentication failures | Five or more failures for the same user and IP within five minutes | Alert |
| UC-02 | Repeated unsuccessful HTTP requests | Three or more failures for the same IP and resource within two minutes | Alert |
| UC-03 | Unrecognised privilege change | Privilege-change event involving an account outside the approved list | Alert |

## Detection Limitations

The proposed detection logic has several limitations:

- The dataset is small and synthetic.
- Detection thresholds are selected for this learning exercise and are not universal security standards.
- Repeated events may have legitimate explanations.
- Missing or inconsistent timestamps can affect time-window calculations.
- Duplicate events may increase event counts and cause false alerts.
- An account may be legitimate even if it is absent from the approved account list.
- The dataset does not provide enough ground truth to measure real-world detection accuracy.

These limitations must be considered when evaluating the detection results.

## Next Investigation Steps

The next stage is to implement the three detection hypotheses using Python.

The implementation will:

1. Read events from `sample-events.csv`.
2. Validate and parse timestamps.
3. Group relevant events using the required fields.
4. Apply the defined thresholds and time windows.
5. Display detection results.
6. Test normal, suspicious and boundary cases.
7. Document limitations and refine at least one detection rule.

## Conclusion

Three initial detection use cases have been defined using authentication, web and system events.

The hypotheses establish measurable conditions for identifying repeated authentication failures, repeated unsuccessful HTTP requests and unrecognised privilege changes.

These rules are intended to identify events that deserve further investigation, not to prove that an incident has occurred. Their effectiveness will be evaluated using the synthetic dataset and additional controlled test cases.
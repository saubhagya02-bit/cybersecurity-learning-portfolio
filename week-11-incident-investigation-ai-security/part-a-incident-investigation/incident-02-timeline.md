# Incident 02 – Privilege-Change Timeline and Analysis

## Investigation Summary

This investigation examines a synthetic audit dataset containing six events related to an account privilege change.

The account `david` changed from `standard_user` to `administrator`. Subsequent records show administrative dashboard access and application settings access.

The investigation aims to establish the sequence of recorded events and identify what remains unknown.

## Chronological Timeline

All timestamps are in UTC.

| Time | Event | Account / Actor | Result | Interpretation |
|---|---|---|---|---|
| 10:00 | Administrator login | admin01 | Success | Administrator authentication was recorded. |
| 10:02 | Role change | admin01 → david | Success | David's role changed to administrator. |
| 10:03 | Administrative dashboard access | david | Success | Administrative dashboard access was recorded. |
| 10:05 | Application settings viewed | david | Success | Settings access was recorded. |
| 10:08 | Approval check | admin01 | Not found | No matching approval record appeared in the supplied dataset. |
| 10:10 | Login | david | Success | A new login session was recorded. |

## Confirmed Facts

Based on the supplied synthetic records:

1. An administrator login was recorded for `admin01`.
2. A successful role-change event was recorded for `david`.
3. The previous role was `standard_user`.
4. The new role was `administrator`.
5. Administrative dashboard access and settings access were recorded.
6. The supplied dataset contains an approval-check event with the result `not_found`.
7. A subsequent successful login was recorded for `david`.

These statements describe the supplied records, not independently verified real-world activity.

## Hypotheses

### Hypothesis A – Authorised Administrative Change

An administrator may have performed a legitimate role change as part of an approved account-management process.

Additional approval and change-management records would help assess this explanation.

### Hypothesis B – Unauthorised Privilege Change

The role change may have occurred without appropriate authorisation.

If confirmed, this could represent a broken access-control or account-management weakness.

### Hypothesis C – Application or Automation Error

An application process, migration or automated account-management task may have changed the role unexpectedly.

Application logs and deployment records would help investigate this possibility.

## Alternative Explanations

The absence of a matching approval record in this dataset does not prove that approval was never granted.

Other possibilities include:

- Approval records are stored in another system.
- The audit dataset is incomplete.
- A legitimate administrator performed the change without the relevant approval record being included.
- An automated process generated the role-change event.
- The application recorded an incorrect or duplicated event.

## Potential MITRE ATT&CK Relevance

MITRE ATT&CK provides a framework for describing observed adversary behaviour.

The event may justify reviewing account-manipulation techniques if further evidence supports unauthorised activity.

However, the current records do not establish an adversary, malicious intent or a specific ATT&CK technique.

No technique is confirmed by this dataset alone.

Reference: https://attack.mitre.org/

## Missing Evidence

| Missing evidence | Investigation value |
|---|---|
| Administrator identity verification | Helps establish who initiated the change |
| Approval records | Helps determine whether the change was authorised |
| Authentication and session logs | Provides context about the initiating account |
| Application audit history | Helps verify the sequence and context of events |
| Change-management records | Helps identify planned administrative work |
| Historical role-change records | Helps establish normal account-management behaviour |
| Deployment and automation logs | Helps identify automated changes or application errors |

## Preliminary Conclusion

The synthetic evidence establishes that a successful privilege change was recorded and that administrative activity followed.

The event deserves further investigation because administrator privileges can provide access to sensitive application functions.

However, the available records do not prove that the privilege change was unauthorised.

A reliable conclusion requires identity verification, approval records and additional audit evidence.

## Investigation Limitations

This investigation uses a small, synthetic dataset. It does not represent a confirmed security incident.

The dataset does not contain enough information to establish the initiating person's identity, authorisation status or the complete impact of the role change.

The findings should therefore be treated as preliminary.
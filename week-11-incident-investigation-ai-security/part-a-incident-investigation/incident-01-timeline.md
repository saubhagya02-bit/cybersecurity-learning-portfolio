# Incident 01 – Chronological Timeline and Analysis

## Investigation objective

Reconstruct the sequence of authentication and application events using the synthetic evidence dataset.

**Evidence source:** `incident-01-evidence.csv`

**Timestamp standard:** UTC.

## Chronological timeline

| Time (UTC) | Event | User | Source IP | Result |
|---|---|---|---|---|
| 09:10:00 | Authentication | charlie | 192.0.2.12 | Failure |
| 09:10:30 | Authentication | charlie | 192.0.2.12 | Failure |
| 09:11:00 | Authentication | charlie | 192.0.2.12 | Failure |
| 09:11:30 | Authentication | charlie | 192.0.2.12 | Failure |
| 09:12:00 | Authentication | charlie | 192.0.2.12 | Failure |
| 09:14:00 | Authentication | charlie | 192.0.2.12 | Success |
| 09:15:00 | Profile access | charlie | 192.0.2.12 | Success |

## Timeline interpretation

The dataset shows five failed authentication events within a two-minute period.

A successful authentication event was recorded two minutes after the final failed attempt. A successful profile-access event followed one minute later.

The sequence establishes that authentication and subsequent profile access were recorded in the synthetic dataset.

However, it does not establish who performed the actions or whether the successful authentication was authorised.

## Confirmed facts

The following statements are directly supported by the dataset:

1. Five failed authentication events were recorded.
2. All five failures identify the same user, `charlie`.
3. All five failures identify the same source IP, `192.0.2.12`.
4. A successful authentication event was recorded at 09:14 UTC.
5. A successful profile-access event was recorded at 09:15 UTC.
6. All timestamps are represented in UTC.

## Hypotheses

### Hypothesis 1 – Legitimate user activity

The account owner may have entered an incorrect password several times before successfully authenticating.

**Evidence needed:** Account-owner confirmation and historical login patterns.

### Hypothesis 2 – Unauthorised authentication activity

The repeated failures followed by a successful login may represent an unauthorised authentication attempt.

**Evidence needed:** Multi-factor authentication results, device information, identity-provider records and session details.

### Hypothesis 3 – Application or configuration problem

An application or service may have attempted authentication using outdated credentials.

**Evidence needed:** Application logs, service-account configuration and authentication error details.

## Alternative explanations

A security analyst should not assume that repeated failures automatically indicate malicious activity.

Other possibilities include:

- Incorrect passwords entered by a legitimate user.
- An application using outdated credentials.
- A temporary authentication-service problem.
- Duplicate event collection.
- An authorised login following earlier unsuccessful attempts.

## MITRE ATT&CK mapping

The repeated failures may be consistent with the general behaviour described by MITRE ATT&CK technique **T1110 – Brute Force**.

However, the synthetic records do not establish that a brute-force attack occurred.

The successful authentication event also does not prove that an attacker gained access.

**Assessment:** T1110 is a possible investigation reference, not a confirmed technique attribution.

Reference: https://attack.mitre.org/techniques/T1110/

## Missing evidence

The investigation does not contain:

- Multi-factor authentication records.
- Device or browser identifiers.
- Session creation and termination records.
- Account-owner confirmation.
- Historical authentication baselines.
- Identity-provider audit records.
- Detailed application activity records.

These missing records could significantly change the investigation conclusion.

## Preliminary conclusion

The available evidence demonstrates a sequence of repeated failed authentication attempts followed by successful authentication and profile access.

This sequence deserves investigation because it may represent either legitimate activity or suspicious account access.

The evidence is insufficient to conclude that an account compromise occurred.

Additional identity, session and application records would be required before making a definitive assessment.
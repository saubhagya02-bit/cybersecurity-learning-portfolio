# Incident 01 – Evidence Notes

## Evidence source

The evidence was created as a synthetic CSV dataset for the Week 11 incident investigation exercise.

**Filename:** `incident-01-evidence.csv`

**Evidence type:** Simulated authentication and application event records.

**Timestamp standard:** UTC (Coordinated Universal Time).

**Record count:** 7 event records, excluding the CSV header.

## Observed evidence

| Observation                      | Evidence                                           |
| -------------------------------- | -------------------------------------------------- |
| Repeated authentication failures | Five failed login records.                         |
| Common user                      | `charlie`                                          |
| Common source IP                 | `192.0.2.12`                                       |
| Successful authentication        | One successful login record at 09:14 UTC.          |
| Application activity             | One successful profile-access record at 09:15 UTC. |

## Evidence provenance and integrity

The records were manually created for educational testing. They are not collected from a production authentication service or a real user account.

The original CSV file should be preserved unchanged during the investigation. Any later analysis or timeline should be created separately.

## Confirmed facts

- The synthetic dataset contains five failed authentication events.
- All five failures identify the same user and source IP.
- A successful authentication record follows the failures.
- A successful profile-access record follows the authentication event.
- The timestamps are represented in UTC.

## Hypotheses requiring further investigation

- The successful login may have been performed by the legitimate account owner.
- The successful login may have followed an unauthorised authentication attempt.
- The repeated failures may have resulted from incorrect credentials or an application configuration problem.
- The profile access may have been legitimate or unauthorised.

The dataset alone cannot establish the identity or intention of the person responsible.

## Missing evidence

Further evidence that would help distinguish these explanations includes:

- Identity-provider authentication details.
- Multi-factor authentication results.
- Session creation and termination records.
- Device or browser information.
- Account-owner confirmation.
- Historical login patterns.
- Application audit records showing which actions were performed.

## Preliminary assessment

The event sequence deserves investigation because repeated failures are followed by a successful authentication and profile access.

However, the available synthetic records do not prove account compromise. Additional independent evidence is required.

# Detection Evaluation

## Objective

Evaluate the three Python-based detection rules implemented during Week 10.

The evaluation uses two synthetic datasets:

- `sample-events.csv` — contains events designed to trigger the detection rules.
- `boundary-events.csv` — contains normal events and events below the configured detection thresholds.

The objective is to determine whether the detection logic identifies the defined patterns while avoiding alerts for the tested boundary cases.

## Testing Environment

| Item | Description |
|---|---|
| Operating system | Ubuntu Linux |
| Programming language | Python 3 |
| Analysis method | Local CSV event analysis |
| Detection script | `detect.py` |
| Boundary-test script | `detect-boundary.py` |
| Primary dataset | `sample-events.csv` |
| Boundary dataset | `boundary-events.csv` |

## Test 01 — Detection of Suspicious Patterns

The original synthetic dataset contained 15 events.

The detection script was executed using:

```bash
python3 detect.py
```

### Observed results

| Detection ID | Test scenario | Expected result | Observed result |
|---|---|---|---|
| UC-01 | Five failed logins for the same user and IP within five minutes | Alert | Alert generated |
| UC-02 | Three unsuccessful HTTP requests for the same IP and resource within two minutes | Alert | Alert generated |
| UC-03 | Privilege change involving an account outside the approved list | Alert | Alert generated |

### Evidence

The script identified:

**UC-01 — Repeated authentication failures**

- User: `charlie`
- Source IP: `192.0.2.12`
- Failed attempts: 5
- Time range: 09:10:00–09:12:00

**UC-02 — Repeated unsuccessful HTTP requests**

- Source IP: `192.0.2.11`
- Resource: `/missing-page`
- Failed requests: 3
- Time range: 09:17:00–09:17:20

**UC-03 — Unrecognised privilege change**

- User: `unknown_user`
- Source IP: `192.0.2.21`
- Event: Privilege change
- Details: Unrecognised change record

All three detection rules generated the expected alerts.

## Test 02 — Boundary Testing

The second dataset contained nine events.

The boundary-test script was executed using:

```bash
python3 detect-boundary.py
```

### Observed results

| Detection ID | Test scenario | Expected result | Observed result |
|---|---|---|---|
| UC-01 | Four failed login attempts | No alert | No alert |
| UC-02 | Two unsuccessful HTTP requests | No alert | No alert |
| UC-03 | Approved administrator privilege change | No alert | No alert |

### Evidence

The script reported:

- Valid events loaded: 9
- Rows skipped: 0
- UC-01: No matching activity detected.
- UC-02: No matching activity detected.
- UC-03: No matching activity detected.

All three boundary tests produced the expected results.

## Evaluation Summary

| Evaluation area | Result |
|---|---|
| Primary dataset loaded | 15 events |
| Primary dataset skipped rows | 0 |
| Detection rules tested | 3 |
| Expected alerts generated | 3 |
| Boundary dataset loaded | 9 events |
| Boundary dataset skipped rows | 0 |
| Boundary tests completed | 3 |
| Unexpected alerts in boundary tests | 0 |

The tests demonstrate that the implemented rules identified the three intended synthetic patterns and did not alert on the three tested boundary cases.

These results demonstrate behaviour on the supplied test data. They do not establish real-world detection accuracy.

## False Positives and False Negatives

### False positives

A false positive occurs when legitimate activity triggers an alert.

Possible examples include:

- A user repeatedly entering an incorrect password.
- A broken application link generating repeated HTTP 404 responses.
- A legitimate administrator being absent from the approved-account list.

The current synthetic tests do not establish how frequently these situations would occur in a real environment.

### False negatives

A false negative occurs when suspicious activity is not detected.

Possible limitations include:

- Activity spread across multiple source IP addresses.
- Missing or incomplete event records.
- Events occurring outside the configured time window.
- Duplicate or inconsistent records affecting event counts.

Additional datasets and controlled tests would be required to investigate these limitations.

## Evaluation Limitations

This investigation has several limitations:

1. The datasets are small and synthetic.
2. The thresholds were selected for this learning exercise.
3. The approved-account list contains only one account.
4. The script does not deduplicate events.
5. The script skips invalid or incomplete rows rather than recovering missing information.
6. The test cases do not represent every possible normal or suspicious situation.
7. No real-world detection accuracy or production effectiveness can be claimed.

Because the datasets are designed test cases rather than independently labelled real-world security records, accuracy metrics such as precision, recall and F1-score are not claimed.

## Conclusion

The evaluation demonstrated that all three implemented detection rules generated alerts for their intended synthetic patterns.

The boundary tests also confirmed that the rules did not generate alerts for the tested events below the configured thresholds or for the approved administrator account.

However, the results are limited to the supplied synthetic datasets. Further refinement and testing are necessary to improve data handling, reduce potential false positives and understand detection limitations.

This exercise demonstrates how event searching, filtering, threshold-based detection and evaluation can support a basic security-monitoring workflow.
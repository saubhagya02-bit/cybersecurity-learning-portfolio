# Detection Refinement Report

## Objective

The objective of this investigation was to examine how duplicate security events can affect detection results and introduce a basic refinement to reduce alerts caused by exact duplicate CSV records.

The investigation compared the original Python detection script with a refined version that identifies and ignores exact duplicate records.

All events used in this investigation are synthetic and were created specifically for the Week 10 learning exercise.

## Investigation Environment

| Item | Description |
|---|---|
| Operating system | Ubuntu Linux |
| Programming language | Python 3 |
| Original detection script | `detect-duplicate-test.py` |
| Refined detection script | `detect-refined.py` |
| Test dataset | `duplicate-events.csv` |
| Analysis method | Local CSV event analysis |

## Identified Problem — Duplicate Events

The duplicate-event dataset contains six CSV records.

Five records describe failed authentication events involving:

- **User:** `charlie`
- **Source IP:** `192.0.2.12`

However, two of the records are identical. Therefore, the dataset contains only four distinct authentication records.

The original detection rule uses a threshold of five failed authentication events for the same user and source IP within five minutes.

An exact duplicate record can increase the event count and cause an alert even though the number of distinct records is below the configured threshold.

## Test 01 — Original Detection Script

The original script was executed using:

```bash
python3 detect-duplicate-test.py
```

### Observed results

| Measurement | Result |
|---|---:|
| Valid events loaded | 6 |
| Rows skipped | 0 |
| Failed login records counted | 5 |
| UC-01 alert | Generated |

The original script generated a repeated authentication failure alert.

This demonstrated that duplicate records could influence the detection result.

## Refinement Implemented

The refined script was updated to identify exact duplicate CSV records.

The implementation uses a Python set to store previously encountered record signatures.

Each signature is created using the values of the CSV fields. If an identical record is encountered again, it is ignored.

The refined implementation also reports the number of duplicate records ignored.

### Refinement logic

```python
signature = tuple(
    (row.get(field) or "").strip()
    for field in reader.fieldnames
)

if signature in seen_rows:
    duplicates += 1
    continue

seen_rows.add(signature)
```

This change is intended to prevent exact duplicate records from increasing detection counts.

## Test 02 — Refined Detection Script

The refined script was configured to analyse:

```python
CSV_FILE = "duplicate-events.csv"
```

It was executed using:

```bash
python3 detect-refined.py
```

### Expected results after refinement

| Measurement | Expected result |
|---|---:|
| Valid events loaded | 5 |
| Rows skipped | 0 |
| Duplicate rows ignored | 1 |
| Distinct failed login records | 4 |
| UC-01 alert | Not generated |

The refined script should not generate an authentication failure alert because only four distinct failed login records remain after duplicate removal.

The final recorded results must match the actual terminal output.

## Comparison

| Evaluation area | Original script | Refined script |
|---|---|---|
| Duplicate handling | Counts duplicate records | Ignores exact duplicates |
| Valid records | 6 | 5 |
| Duplicate records ignored | Not reported | 1 |
| UC-01 result | Alert generated | No alert expected |

The comparison demonstrates how exact duplicate handling can improve the reliability of simple threshold-based event detection.

## Limitations

The refinement has several limitations:

1. It identifies exact duplicate records only.
2. Events with different timestamps are treated as different records, even if they describe the same underlying activity.
3. Two legitimate events may contain identical field values.
4. The script does not use unique event identifiers supplied by a real logging system.
5. Missing timestamps are skipped rather than recovered.
6. The small synthetic dataset cannot represent all duplicate-event situations found in production monitoring systems.

A production SIEM should use appropriate event identifiers, source-specific deduplication rules and reliable event-processing methods.

## Conclusion

This investigation demonstrated how duplicate records can influence threshold-based security detection.

The original script generated an authentication failure alert after counting five records, including an exact duplicate.

The refined implementation introduces basic exact-record deduplication so repeated identical CSV rows do not increase the event count.

This exercise highlights the importance of event quality and duplicate handling in security monitoring.

The refinement improves the behaviour of the learning script, but it is not a complete production SIEM deduplication solution.
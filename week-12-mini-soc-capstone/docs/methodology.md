# Project Methodology

## Introduction

This document describes the methodology used to design, implement and evaluate the Mini SOC and Threat Detection Laboratory.

The project follows a structured development process consisting of requirements analysis, architecture design, dataset preparation, implementation, testing, evaluation and documentation.

The methodology uses synthetic security event datasets in a controlled local environment.

## Development Approach

The project follows an incremental development approach.

Each component will be developed and tested separately before being integrated into the complete application.

The main development stages are:

1. Define project requirements.
2. Design the monitoring architecture.
3. Prepare synthetic event datasets.
4. Implement event loading and validation.
5. Develop detection rules.
6. Implement alert generation.
7. Develop incident timeline generation.
8. Test the complete application.
9. Evaluate results and document limitations.

## Environment Preparation

The practical implementation will use an Ubuntu Linux virtual machine.

The planned environment includes:

- Python 3.
- CSV datasets.
- Standard Python libraries where possible.
- Optional SQLite for local event storage.
- Git for version control.

The environment will be checked before implementation begins.

## Dataset Preparation

Synthetic security event records will be prepared to represent normal, suspicious and boundary-case activity.

### 1. Normal Events

These records represent ordinary activity, such as:

- Successful user authentication.
- Normal application access.
- Expected user activity.

### 2. Suspicious Test Events

These records represent patterns that the detection rules are designed to identify.

Examples:

- Repeated authentication failures.
- A successful login following repeated failures.
- Unexpected privilege changes.

### 3. Boundary Cases

Boundary datasets will help evaluate how the application handles:

- Events at the configured detection threshold.
- Incomplete event records.
- Missing or invalid timestamps.
- Events outside the configured time window.
- Duplicate event records where applicable.

All test records will be synthetic or otherwise appropriately permitted.

## Event Processing Method

The application will process event records in the following order:

1. Read the input CSV file.
2. Check the required columns.
3. Validate event timestamps and required values.
4. Separate valid and invalid records.
5. Pass valid records to the detection engine.
6. Apply the configured detection rules.
7. Generate alerts for matching patterns.
8. Produce an incident timeline when required.
9. Save test and investigation evidence.

Invalid records will be reported rather than silently treated as valid events.

## Detection Engineering Method

Three initial detection use cases will be developed.

### UC-01 – Repeated Authentication Failures

**Objective:** Identify repeated failed authentication events associated with the same synthetic account within a configured time window.

**Detection inputs:**

- Event timestamp.
- User identifier.
- Source IP.
- Authentication result.

**Expected result:** An alert is generated when the configured failure threshold is reached within the selected time window.

### UC-02 – Successful Login Following Repeated Failures

**Objective:** Identify a successful authentication event that follows a sequence of repeated failures.

**Detection inputs:**

- Event timestamp.
- User identifier.
- Source IP.
- Authentication result.

**Expected result:** A review alert is generated when the defined failure sequence is followed by a successful login.

This pattern does not independently prove account compromise.

### UC-03 – Unexpected Privilege Change

**Objective:** Identify a change from a standard user role to an administrative role.

**Detection inputs:**

- Event timestamp.
- Actor identifier.
- Target user.
- Previous role.
- New role.
- Change result.

**Expected result:** An alert is generated when a successful privilege change matches the configured detection condition.

The alert requires review of authorisation and approval evidence.

## Testing Methodology

Each detection rule will be evaluated using at least three categories of test data:

| Test category | Purpose |
|---|---|
| Normal behaviour | Check that ordinary events are handled appropriately. |
| Suspicious behaviour | Check whether the intended detection condition is identified. |
| Boundary behaviour | Check threshold, time-window and data-quality conditions. |

For each test, the following will be documented:

- Test scenario.
- Input dataset.
- Expected result.
- Actual result.
- Pass or fail status.
- Explanation of unexpected results.

## Evaluation Method

The evaluation will examine:

### Functional correctness

Whether the application loads and validates event records correctly.

### Detection behaviour

Whether the implemented rules identify the patterns they were designed to detect.

### False alerts

Whether normal or authorised activity produces an unnecessary alert.

### Missed detections

Whether a test pattern that should match a rule is not detected.

### Data quality

Whether incomplete, duplicated or incorrectly timestamped records affect processing.

### Reproducibility

Whether the documented test steps produce consistent results when repeated using the same datasets and configuration.

No performance or detection accuracy claims will be made without appropriate measurements and labelled test data.

## Evidence Collection

The following evidence will be retained:

- Dataset validation output.
- Detection execution output.
- Generated alerts.
- Incident timelines.
- Test scenario results.
- Relevant terminal screenshots.

Evidence will be reviewed before being published to GitHub. Sensitive information and unrelated system details will be excluded.

## Limitations

The methodology uses prepared event datasets rather than continuous production monitoring.

The results depend on the quality of the input records, configured thresholds and implemented detection logic.

The prototype will not identify every possible security threat, and generated alerts require human interpretation.

## Conclusion

This methodology provides a reproducible approach for developing and evaluating the Mini SOC prototype.

By separating implementation, testing and evaluation, the project can demonstrate practical detection engineering decisions and evidence-based security analysis.
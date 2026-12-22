# Mini SOC Architecture

## Architecture Overview

The Mini SOC and Threat Detection Laboratory uses a lightweight, local architecture to analyse structured security event datasets.

The system is designed to process synthetic CSV event records, validate their structure, apply predefined detection rules, generate alerts and support basic incident investigation.

The architecture focuses on reproducibility, simplicity and evidence-based analysis rather than enterprise-scale monitoring.

## High-Level Architecture

The system contains the following main components:

1. Security event datasets.
2. Event loader.
3. Event validator.
4. Detection engine.
5. Alert generator.
6. Incident timeline generator.
7. Evidence and evaluation outputs.

## Component Descriptions

### 1. Security Event Datasets

CSV files provide the input data for the application.

The datasets will contain synthetic authentication and application events representing normal, suspicious and boundary-case behaviour.

### 2. Event Loader

The event loader reads the CSV files and makes the records available to the application.

Responsibilities:

- Read the selected CSV dataset.
- Identify the expected columns.
- Handle missing or unreadable files.
- Pass loaded records to the validation component.

### 3. Event Validator

The validator checks whether event records contain the required fields and valid values.

Responsibilities:

- Check required columns.
- Validate timestamps.
- Identify incomplete records.
- Record invalid or skipped rows.
- Prevent malformed records from being analysed as valid events.

### 4. Detection Engine

The detection engine applies predefined rules to validated events.

Planned detection use cases:

- UC-01: Repeated authentication failures.
- UC-02: Successful login following repeated failures.
- UC-03: Unexpected privilege change.

Detection thresholds and assumptions will be documented and configurable where appropriate.

### 5. Alert Generator

The alert generator produces readable results when a detection rule identifies a matching pattern.

An alert should include:

- Detection use-case ID.
- Event or account reference from the synthetic dataset.
- Relevant event time.
- Detection reason.
- Severity or investigation priority.
- Supporting event references.

An alert indicates that activity deserves review. It does not independently prove malicious behaviour.

### 6. Incident Timeline Generator

This component organises relevant events chronologically.

It will help an investigator understand the sequence of events associated with a selected detection.

### 7. Evidence and Evaluation Outputs

The application will produce or retain:

- Alert results.
- Event validation summaries.
- Incident timelines.
- Test execution results.
- Evaluation evidence.

These outputs will support the final project report.

## Data Flow

The expected processing sequence is:

1. A user selects a permitted CSV event dataset.
2. The event loader reads the records.
3. The validator checks the event structure and data quality.
4. Valid events are passed to the detection engine.
5. Detection rules evaluate the events.
6. Matching conditions produce alerts.
7. Relevant events can be organised into an incident timeline.
8. Results are stored as local evidence for evaluation.

## Security and Design Considerations

- The prototype operates locally.
- Synthetic or permitted datasets are used.
- Input records are validated before analysis.
- Missing or invalid timestamps are documented.
- Detection rules use explicit assumptions and thresholds.
- Alerts are treated as indicators for investigation.
- No automated account changes or containment actions are performed.
- Sensitive information is excluded from published evidence.

## Technology Choices

| Component | Technology |
|---|---|
| Operating environment | Ubuntu Linux |
| Programming language | Python 3 |
| Input format | CSV |
| Detection logic | Python |
| Optional local storage | SQLite |
| Version control | Git |
| Documentation | Markdown |
| Architecture diagram | draw.io |

## Architecture Limitations

The prototype does not provide continuous enterprise log collection, distributed event correlation, real-time monitoring or automated incident response.

Its effectiveness depends on the quality of the supplied event data and the coverage of the implemented detection rules.

## Conclusion

The proposed architecture separates event loading, validation, detection, alert generation and investigation support into distinct components.

This modular design makes the Mini SOC easier to test, maintain and extend during the capstone project.
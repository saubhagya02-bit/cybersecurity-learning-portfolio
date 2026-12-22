# Mini SOC and Threat Detection Laboratory
## Final Project Report

## Abstract

The Mini SOC and Threat Detection Laboratory is an educational cybersecurity project developed to demonstrate fundamental security monitoring, event processing, detection engineering and incident investigation concepts.

The project implements a lightweight Python application that processes synthetic security event datasets, validates records, applies detection rules, generates security alerts and creates chronological incident timelines.

Three detection use cases are implemented: repeated authentication failures, successful login following repeated failures and unexpected privilege changes.

The implementation was evaluated using automated unit tests, integration tests and boundary-condition tests. All 25 automated tests passed during the final test-suite execution.

The project demonstrates how a simplified security monitoring workflow can be implemented using Python and CSV datasets without requiring a full commercial SIEM platform.

## Introduction

Organisations generate security events through authentication systems, applications and infrastructure.

Monitoring these events helps identify unusual activity and supports security investigations.

However, understanding how security monitoring systems process events and generate alerts can be challenging for beginners.

This project addresses that learning objective by developing a small Security Operations Centre (SOC) prototype using Python.

The laboratory follows an evidence-based approach:

**Learn → Practise → Investigate → Explain → Document**

## Problem Statement

Small environments may have limited access to commercial security monitoring platforms and dedicated security operations resources.

A lightweight educational prototype can demonstrate the fundamental workflow of processing security events, identifying predefined suspicious patterns and supporting investigations.

The project therefore investigates how Python can be used to implement a basic security event detection workflow using synthetic datasets.

## Project Objectives

The main objectives are:

1. Develop a Python-based security event processing application.
2. Load and validate structured CSV security events.
3. Implement three predefined security detection rules.
4. Generate alerts from matching event patterns.
5. Produce chronological incident timelines.
6. Evaluate detection behaviour using synthetic test scenarios.
7. Document implementation, testing, limitations and future improvements.

## Scope

The project focuses on:

- Synthetic authentication events.
- Authentication failure analysis.
- Successful login following repeated failures.
- Privilege-change monitoring.
- Event validation and processing.
- Alert generation.
- Incident timeline generation.
- Automated testing and evaluation.

The project does not implement production monitoring, live network surveillance, automated containment or enterprise SIEM integration.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10 | Application development |
| CSV | Synthetic event storage |
| Python csv module | Dataset loading |
| Python datetime | Timestamp processing |
| Python ipaddress | IP address validation |
| Python unittest | Automated testing |
| Ubuntu Linux | Development environment |
| Oracle VirtualBox | Virtual laboratory environment |
| Git and GitHub | Version control and documentation |

The initial implementation uses Python standard-library modules and does not require third-party Python packages.

## System Architecture

The application follows a modular architecture.

The main processing workflow is:

1. Load CSV datasets.
2. Validate event records.
3. Separate valid and invalid records.
4. Apply detection rules.
5. Generate security alerts.
6. Create incident timelines.
7. Evaluate detection outcomes.

### Main Components

| Component | Responsibility |
|---|---|
| Event Loader | Reads CSV event records |
| Event Validator | Checks event structure and values |
| Event Processor | Coordinates loading and validation |
| Detection Rules | Identifies predefined suspicious patterns |
| Alert Generator | Collects alerts from detection rules |
| Incident Timeline | Produces chronological event records |
| Main Application | Coordinates the complete workflow |
| Evaluation Module | Calculates evaluation metrics |

## Detection Use Cases

### UC-01 – Repeated Authentication Failures

Detects five or more failed login events from the same username and source IP within five minutes.

### UC-02 – Successful Login After Repeated Failures

Identifies a successful login following repeated authentication failures from the same username and source IP, according to the configured temporal conditions.

### UC-03 – Unexpected Privilege Changes

Detects successful privilege transitions from `standard_user` to `administrator`.

These rules generate investigation indicators. They do not independently establish malicious intent.

## Dataset Design

The project uses five manually created synthetic CSV datasets:

- `normal-events.csv`
- `authentication-failures.csv`
- `login-after-failures.csv`
- `privilege-changes.csv`
- `boundary-test-events.csv`

The datasets use a consistent event structure containing event identifiers, timestamps, usernames, source IP addresses, event types, statuses and role information.

All records are fictional and were created for this educational laboratory.

## Implementation

The application was developed as separate Python modules.

### Event Processing

The event processor loads datasets and validates individual records.

It separates valid and invalid events and provides processing summaries.

### Detection Engine

Three detection functions analyse the validated event records.

Each function applies its corresponding detection conditions and returns matching alerts.

### Alert Generation

The alert generator combines the outputs of all three detection functions.

### Incident Timeline

The timeline generator filters relevant events and sorts them chronologically.

### Main Application

The main application integrates event processing, detection, alert generation and timeline creation.

## Testing and Results

The implementation was tested using Python's unittest framework.

The final automated test suite contained 25 tests.

| Test Category | Tests |
|---|---:|
| Event Loader | 3 |
| Event Validator | 6 |
| Event Processor | 3 |
| Detection Rules | 3 |
| Main Application Integration | 5 |
| Boundary Conditions | 5 |
| **Total** | **25** |

All 25 tests passed during the final test-suite execution.

### Boundary Testing

Three authentication scenarios were evaluated:

| Scenario | Expected Result | Actual Result |
|---|---|---|
| Four failures within three minutes | No alert | No alert |
| Five failures within four minutes | Alert | Alert |
| Five failures spanning five minutes and one second | No alert | No alert |

The observed results matched the expected outcomes.

## Detection Performance Evaluation

The detection rules were evaluated using predefined synthetic scenarios.

| Detection Rule | TP | FP | TN | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| UC-01 | 1 | 0 | 2 | 0 | 100% | 100% |
| UC-02 | 1 | 0 | 1 | 0 | 100% | 100% |
| UC-03 | 1 | 0 | 2 | 0 | 100% | 100% |

These results indicate that the implemented rules correctly handled the evaluated scenarios.

However, the evaluation dataset is small and deliberately constructed. The results should not be interpreted as evidence of equivalent detection performance in real-world environments.

## Limitations

The project has several limitations:

- It processes synthetic CSV datasets rather than live security logs.
- It implements only three detection rules.
- Detection thresholds are predefined.
- It does not provide real-time monitoring.
- It does not include a graphical dashboard.
- It does not integrate with an external SIEM platform.
- It does not implement automated incident response.
- Its evaluation is limited to a small number of predefined scenarios.

## Future Improvements

Potential future improvements include:

1. Adding more detection use cases.
2. Moving detection thresholds into configuration files.
3. Introducing SQLite for structured event and alert storage.
4. Developing a graphical monitoring dashboard.
5. Improving application logging and error reporting.
6. Expanding the synthetic evaluation datasets.
7. Introducing additional test scenarios and performance measurements.
8. Integrating authorised log sources in a controlled environment.

## Ethical and Security Considerations

The project uses fictional synthetic event data.

It does not require access to real user accounts, production systems or private organisational logs.

Any future use with real systems must have appropriate authorisation.

Security alerts should be reviewed and investigated rather than automatically treated as proof of malicious activity.

Sensitive event information should be protected through appropriate access controls, data minimisation and secure retention practices.

## Conclusion

The Mini SOC and Threat Detection Laboratory successfully demonstrates a simplified security monitoring workflow using Python.

The application processes synthetic event datasets, validates records, detects predefined security patterns, generates alerts and produces incident timelines.

The implementation passed all 25 automated tests, and the evaluated detection rules produced the expected results across the predefined scenarios.

The project strengthened practical understanding of security event processing, detection engineering, automated testing and evidence-based incident investigation.

Although the prototype is not intended for production deployment, it provides a foundation for further learning and development in cybersecurity monitoring and defensive security operations.

## References and Learning Resources

- Python Official Documentation – https://docs.python.org/3/
- Python `unittest` Documentation – https://docs.python.org/3/library/unittest.html
- OWASP Foundation – https://owasp.org/
- MITRE ATT&CK – https://attack.mitre.org/

These resources provide supporting technical and cybersecurity knowledge relevant to the project.

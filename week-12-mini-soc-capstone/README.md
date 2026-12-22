# Mini SOC and Threat Detection Laboratory

A lightweight Python-based Security Operations Center (SOC) prototype for security event processing, suspicious activity detection, alert generation and incident investigation.

## Project Overview

The **Mini SOC and Threat Detection Laboratory** is an independent cybersecurity capstone project developed as part of the Cybersecurity Foundations learning programme.

The project demonstrates how a small organisation can identify potentially suspicious authentication and privilege-related activities by analysing structured security event records.

The application processes synthetic security event datasets, validates event records, applies predefined detection rules, generates security alerts and creates chronological incident timelines to support investigation.

This project focuses on fundamental Security Operations Center (SOC) concepts, defensive security monitoring, event analysis, threat detection and incident investigation.

## Problem Statement

Organisations generate security events through activities such as user authentication, account access and privilege management.

Manually examining these events can make it difficult to identify suspicious patterns efficiently.

This project explores how a lightweight automated monitoring solution can analyse security event records and identify activities that may require further investigation.

## Project Objectives

- Understand fundamental SOC monitoring and threat detection concepts.
- Develop a Python-based security event processing application.
- Load and validate structured security event records.
- Implement authentication and privilege-related detection rules.
- Generate alerts for potentially suspicious activities.
- Create chronological incident timelines.
- Test normal, suspicious and boundary-case scenarios.
- Evaluate detection behaviour and document limitations.

## System Architecture

The application follows a modular event-processing architecture.

```text
             Synthetic CSV Datasets
                      |
                      v
                Event Loader
                      |
                      v
              Event Validator
                      |
                      v
              Event Processor
                      |
                      v
               Detection Rules
                      |
                      v
               Alert Generator
                      |
                      v
           Incident Timeline Generator
                      |
                      v
             Evaluation and Reports
```

### Main Processing Components

| Component | Responsibility |
|---|---|
| Event Loader | Reads security event records from CSV files. |
| Event Validator | Checks required fields, timestamps, IP addresses and event values. |
| Event Processor | Separates valid and invalid events. |
| Detection Rules | Identifies predefined suspicious activity patterns. |
| Alert Generator | Combines alerts produced by detection rules. |
| Incident Timeline | Organises related events chronologically. |
| Evaluation | Evaluates detection results against predefined scenarios. |
| Main Application | Integrates the components and executes the analysis workflow. |

## Detection Use Cases

The project implements three detection use cases.

### UC-01: Repeated Authentication Failures

Identifies repeated failed login attempts associated with the same username and source IP address.

Experimental detection settings:

- Failed login threshold: 5 attempts.
- Time window: 5 minutes.
- Events are grouped by username and source IP address.

This behaviour may indicate a password-guessing or brute-force attempt and should be investigated.

### UC-02: Successful Login After Repeated Failures

Identifies a successful login following repeated authentication failures.

Detection conditions:

- At least five failed login attempts.
- Same username and source IP address.
- Failed attempts occur within five minutes.
- Successful login occurs within five minutes after the fifth failed attempt.

This pattern may indicate that an account was accessed after repeated unsuccessful authentication attempts.

### UC-03: Unexpected Privilege Change

Identifies a successful privilege change from:

`standard_user` → `administrator`

Such activity may indicate an unexpected privilege escalation and should be reviewed.

**Note:** These are experimental detection rules for this educational prototype. An alert indicates potentially suspicious activity, not confirmed malicious behaviour.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| CSV | Security event dataset storage |
| Python `csv` module | CSV event loading |
| Python `datetime` module | Timestamp processing |
| Python `ipaddress` module | IP address validation |
| Python `unittest` | Automated testing |
| Ubuntu Linux | Development and practical testing |
| Git and GitHub | Version control and project documentation |

The initial implementation uses Python standard-library modules and does not require third-party Python packages.

## Project Structure

```text
week-12-mini-soc-capstone/
│
├── README.md
├── .gitignore
├── requirements.txt
│
├── docs/
│   ├── project-scope.md
│   ├── architecture.md
│   ├── methodology.md
│   └── detection-use-cases.md
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── event_loader.py
│   ├── event_validator.py
│   ├── event_processor.py
│   ├── detection_rules.py
│   ├── incident_timeline.py
│   ├── alert_generator.py
│   └── evaluation.py
│
├── datasets/
│   ├── README.md
│   ├── normal-events.csv
│   ├── authentication-failures.csv
│   ├── login-after-failures.csv
│   ├── privilege-changes.csv
│   └── boundary-test-events.csv
│
├── tests/
│   ├── __init__.py
│   ├── test_event_loader.py
│   ├── test_event_validator.py
│   ├── test_event_processor.py
│   ├── test_detection_rules.py
│   ├── test_main.py
│   ├── test_boundary_conditions.py
│   └── test_scenarios.md
│
├── evidence/
│   ├── alerts/
│   ├── incident-timelines/
│   └── test-results/
│
├── reports/
│   ├── evaluation-report.md
│   ├── final-project-report.md
│   └── limitations-and-recommendations.md
│
└── screenshots/
```

## Synthetic Datasets

The project uses five manually created synthetic CSV datasets.

| Dataset | Description |
|---|---|
| `normal-events.csv` | Represents ordinary user activities. |
| `authentication-failures.csv` | Contains repeated and isolated failed login attempts. |
| `login-after-failures.csv` | Contains failed login sequences followed by successful authentication. |
| `privilege-changes.csv` | Contains successful and unsuccessful privilege-change events. |
| `boundary-test-events.csv` | Tests detection thresholds and time-window boundaries. |

### Data Provenance and Safety

- All datasets contain fictional, manually created security events.
- No real organisational authentication logs are used.
- No personal or production user information is included.
- Example IP addresses use the documentation-only range `192.0.2.0/24`.
- Dataset timestamps are synthetic.
- The datasets are designed for reproducible educational testing.

See `datasets/README.md` for additional dataset information.

## Evaluation Results

The application was tested using the predefined synthetic datasets.

### Final Application Results

| Measurement | Result |
|---|---:|
| Total valid events processed | 18 |
| Invalid events | 0 |
| UC-01 alerts | 2 |
| UC-02 alerts | 1 |
| UC-03 alerts | 1 |
| Total generated alerts | 4 |
| Automated tests passed | 25 |

### Detection Results

| Detection Rule | Expected Alerts | Actual Alerts |
|---|---:|---:|
| UC-01 | 1 | 1 |
| UC-02 | 1 | 1 |
| UC-03 | 1 | 1 |

The boundary evaluation also produced the expected UC-01 result.

The evaluation module reported 100% precision and recall for the predefined scenario-level evaluation inputs.

These results demonstrate that the application behaved as expected for the tested synthetic scenarios. They do not establish general detection accuracy in real-world environments.

For further details, see `reports/evaluation-report.md`.

## Limitations

The current prototype has several limitations:

- Uses synthetic CSV datasets rather than live organisational logs.
- Does not continuously monitor network or system activity.
- Implements only three predefined detection rules.
- Does not automatically block accounts or perform incident containment.
- Does not include a graphical monitoring dashboard.
- Does not use machine learning or advanced behavioural analytics.
- Evaluation is based on predefined scenarios and alert counts rather than comprehensive event-level ground-truth analysis.
- Does not replace a production SIEM or enterprise SOC.

## Future Improvements

Potential future enhancements include:

- Real-time security event collection from authorised systems.
- Database integration using SQLite.
- A web-based SOC monitoring dashboard.
- Additional authentication and privilege-related detection rules.
- Improved event correlation.
- Event-level precision, recall and false-positive evaluation.
- Alert severity classification.
- Incident investigation and reporting enhancements.

## Ethical and Legal Considerations

This project is developed for educational and defensive cybersecurity purposes.

The implementation uses synthetic datasets and does not access or monitor unauthorised systems.

All practical testing is restricted to controlled environments and approved data.

The project does not attempt to compromise accounts, bypass authentication controls or perform unauthorised system access.

Generated alerts are intended to support investigation and must not be treated as definitive proof of malicious activity.

## 16. Project Learning Outcomes

Through this project, the following cybersecurity and software engineering concepts were explored:

- Security Operations Center fundamentals.
- Security event collection and processing.
- Authentication monitoring.
- Suspicious activity detection.
- Privilege-change monitoring.
- Incident timelines and investigation.
- Automated software testing.
- Boundary-condition analysis.
- Detection evaluation.
- Defensive security engineering.
- Modular Python application development.

## References and Learning Resources

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [NIST Computer Security Incident Handling Guide – SP 800-61 Rev. 2](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Python Official Documentation](https://docs.python.org/3/)
- [Python unittest Documentation](https://docs.python.org/3/library/unittest.html)

## Acknowledgements

This capstone project was developed as part of the Cybersecurity Foundations learning programme.

The project builds upon concepts explored throughout the previous learning weeks, including networking, Linux foundations, web security, vulnerability analysis, defensive monitoring and incident investigation.

---

**Project:** Mini SOC and Threat Detection Laboratory  
**Project Type:** Independent Cybersecurity Capstone  
**Implementation:** Python  
**Testing Environment:** Ubuntu Linux  
**Data:** Synthetic Security Event Datasets  
**Status:** Functional Educational Prototype
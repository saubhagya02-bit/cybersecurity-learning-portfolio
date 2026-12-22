# Project Scope and Problem Definition

## Project Title

**Mini SOC and Threat Detection Laboratory**

## Project Background

Organisations generate security events through authentication systems, applications and computer networks. These events can provide useful information about normal system activity and potentially suspicious behaviour.

However, small organisations may have limited resources for deploying and maintaining enterprise Security Information and Event Management (SIEM) platforms.

A lightweight security monitoring solution can provide an accessible way to analyse security events, identify selected suspicious patterns and support initial incident investigations.

This project builds on the Python-based security event analysis completed during Week 10 and the incident investigation activities completed during Week 11.

## Problem Statement

Small organisations need a practical way to examine security events and identify activity that may require further investigation.

Without suitable event analysis and detection logic, repeated authentication failures, unusual login sequences and unexpected privilege changes may not receive timely attention.

This project addresses the problem by designing and implementing a lightweight Python-based security monitoring laboratory that analyses structured security event datasets and generates alerts for predefined detection scenarios.

## Project Aim

To design, implement and evaluate a lightweight Mini SOC prototype that analyses security event data, identifies selected suspicious activity patterns and supports evidence-based incident investigation.

## Project Objectives

The project has the following objectives:

1. Design a simple security monitoring architecture for a small organisation.
2. Develop a Python application that loads and validates structured security event records.
3. Implement at least three security detection use cases.
4. Establish normal event behaviour using synthetic datasets.
5. Generate understandable alerts when defined detection conditions are met.
6. Reconstruct selected events into a chronological incident timeline.
7. Evaluate the detection logic using normal, suspicious and boundary test scenarios.
8. Document results, limitations and recommendations in a professional GitHub portfolio.

## Project Scope

### Included

- Local security event analysis using Python.
- Structured CSV event datasets.
- Event loading and validation.
- Authentication event monitoring.
- Detection of repeated authentication failures.
- Identification of successful logins following repeated failures.
- Detection of unexpected privilege changes.
- Basic alert generation.
- Incident timeline reconstruction.
- Test scenario execution and result documentation.
- Evaluation of detection limitations and false alerts.

### Excluded

- Production enterprise SIEM deployment.
- Monitoring third-party networks or systems.
- Collection of private user information.
- Real-world account compromise investigations.
- Automated blocking or modification of user accounts.
- Paid cloud services or commercial subscriptions.
- Claims of production-level threat detection capability.

## Proposed Detection Use Cases

| ID | Detection use case | Purpose |
|---|---|---|
| UC-01 | Repeated authentication failures | Identify repeated failed authentication events within a defined time window. |
| UC-02 | Successful login following repeated failures | Identify a login sequence that requires additional investigation. |
| UC-03 | Unexpected privilege change | Identify a change from a standard user role to an administrative role. |

Each detection use case will be evaluated against normal and suspicious synthetic events, with boundary cases included where appropriate.

## Proposed Technologies

| Technology | Purpose |
|---|---|
| Python 3 | Event analysis and detection implementation |
| CSV | Structured security event storage |
| Ubuntu Linux | Practical development and testing environment |
| SQLite | Optional local event storage  |
| Git | Version control |
| GitHub | Project documentation and portfolio hosting |
| draw.io | Architecture diagram creation |

## Expected Deliverables

The project is expected to produce:

- A documented security monitoring architecture.
- A reproducible Python-based monitoring prototype.
- Synthetic security event datasets.
- At least three implemented detection use cases.
- Detection configuration and test files.
- Generated alert and incident timeline evidence.
- Test results and evaluation report.
- Final project documentation.
- A GitHub repository containing the project materials.

## Evaluation Criteria

The project will be evaluated using the following criteria:

1. **Functional correctness:** Does the application load and validate the expected event records?
2. **Detection behaviour:** Do the implemented rules identify their defined test patterns?
3. **Normal behaviour:** Are ordinary events handled without inappropriate alerts?
4. **Boundary behaviour:** Are threshold and incomplete-data cases handled consistently?
5. **Evidence quality:** Are the detection results reproducible and supported by recorded evidence?
6. **Documentation:** Are the architecture, methodology, results and limitations clearly explained?

Actual results will be recorded after testing. No detection accuracy or performance claims will be made without supporting measurements.

## Ethical and Safety Considerations

- All practical datasets will be synthetic or appropriately permitted for educational use.
- Testing will take place in the local laboratory environment.
- No unauthorised access to external systems will be performed.
- Personal information, passwords, access tokens and private logs will not be included in the repository.
- Generated alerts will be treated as investigation indicators, not proof of malicious activity.

## Project Limitations

The prototype will use structured event data rather than continuous enterprise log collection. Its detection capability will be limited to the implemented rules and available dataset fields.

The project will not provide complete enterprise SIEM functionality, automated incident response or guaranteed detection of unknown threats.

## Conclusion

The Mini SOC and Threat Detection Laboratory aims to demonstrate how structured security event analysis, basic detection engineering and incident investigation can be combined into a reproducible cybersecurity project.

The project will demonstrate independent design decisions, practical Python implementation, systematic testing and evidence-based evaluation.
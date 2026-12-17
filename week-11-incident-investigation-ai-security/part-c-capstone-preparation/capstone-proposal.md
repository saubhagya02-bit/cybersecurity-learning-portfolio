# Week 12 Cybersecurity Capstone Proposal

## Project Title

Mini SOC and Threat Detection Laboratory

## Problem Statement

Organisations generate security events from authentication systems, applications and network services.

Without appropriate monitoring and analysis, unusual activity may be overlooked or difficult to investigate.

This project proposes a lightweight security monitoring and threat detection laboratory that analyses structured security events, identifies predefined suspicious patterns and supports evidence-based incident investigation.

The project will use Python, CSV datasets and a controlled experimental environment.

## Project Background

During Weeks 1–11, I studied cybersecurity foundations, network traffic analysis, Linux security, web application security, security monitoring, SIEM concepts and incident investigation.

In Week 10, I developed a lightweight Python-based event analysis approach using synthetic CSV datasets.

In Week 11, I investigated two synthetic incidents involving authentication failures and unexpected privilege changes.

The proposed capstone combines these learning outcomes into a small, reproducible security monitoring and investigation project.

## Project Aim

To design and implement a lightweight security monitoring and threat detection laboratory that can analyse structured security events, identify predefined suspicious patterns and support a documented incident investigation process.

## Project Objectives

1. Design a structured security event dataset.
2. Develop a Python-based event collection and analysis workflow.
3. Implement at least three documented detection scenarios.
4. Distinguish normal events from potentially suspicious activity.
5. Evaluate detection behaviour using labelled synthetic datasets.
6. Produce investigation timelines and evidence summaries.
7. Document limitations and recommend improvements.

## Proposed Tools and Technologies

| Tool | Purpose |
|---|---|
| Python 3 | Event processing and detection logic |
| CSV | Structured event datasets |
| Ubuntu Linux VM | Controlled development environment |
| Visual Studio Code or Nano | Code and documentation editing |
| Git and GitHub | Version control and project documentation |
| Wireshark | Optional supporting network analysis |
| PlantUML | Architecture and workflow diagrams |

The implementation will prioritise freely available tools and the existing Ubuntu virtual machine.

A full enterprise SIEM deployment is outside the initial project scope.

## Proposed Architecture

The proposed system will follow this workflow:

1. Load structured security event datasets.
2. Validate required fields and timestamps.
3. Normalise event information.
4. Apply predefined detection rules.
5. Generate detection results.
6. Review relevant events and alternative explanations.
7. Create investigation timelines and reports.
8. Evaluate the detection results against labelled test data.

## Proposed Detection Scenarios

At least three scenarios will be implemented.

### Scenario 1 – Repeated Authentication Failures

Identify repeated failed authentication events within a defined time window.

### Scenario 2 – Successful Login Following Repeated Failures

Identify a successful login occurring after repeated failures for the same account.

### Scenario 3 – Unexpected Privilege Changes

Identify a role change that requires review, particularly when approval evidence is missing from the supplied dataset.

### Normal Behaviour Testing

The project will also include normal events, such as:

- A successful login without preceding repeated failures.
- An authorised role change with an approval record.
- Ordinary application access.

These normal cases will help evaluate whether the detection logic produces unnecessary alerts.

## Dataset and Data Sources

The project will use:

- Synthetic authentication events.
- Synthetic application audit events.
- Synthetic privilege-change records.
- Approved public security datasets, if suitable.

No real student accounts, private organisational logs or unauthorised systems will be used.

## Methodology

The project will follow these stages:

1. Research security monitoring and detection engineering concepts.
2. Define the system scope and requirements.
3. Design the event schema and test datasets.
4. Implement event validation and detection rules.
5. Test normal, suspicious and boundary cases.
6. Investigate selected detection results.
7. Refine detection logic based on observed limitations.
8. Document results and recommendations.

## Evaluation Plan

The implementation will be evaluated using labelled test cases.

Evaluation will consider:

- Whether expected suspicious patterns are detected.
- Whether normal activity avoids unnecessary alerts.
- Whether incomplete records are handled correctly.
- Whether timestamps and event sequences are interpreted correctly.
- Whether results can be reproduced using the documented datasets.
- Whether the investigation reports distinguish facts from hypotheses.

False-positive and false-negative rates will only be calculated when reliable ground-truth labels are available.

## Expected Deliverables

The final project is expected to include:

- A documented system architecture.
- Python source code.
- Structured synthetic event datasets.
- At least three detection scenarios.
- Test results and evaluation documentation.
- Incident investigation examples.
- Screenshots demonstrating the implementation.
- A final project README.
- Limitations and future improvement recommendations.

## Project Timeline

| Stage | Planned activity |
|---|---|
| Day 1 | Finalise requirements and architecture |
| Day 2 | Prepare datasets and event validation |
| Day 3 | Implement detection scenarios |
| Day 4 | Test normal and suspicious events |
| Day 5 | Investigate results and refine detections |
| Day 6 | Evaluate results and prepare documentation |
| Day 7 | Final review and GitHub submission |

## Scope Limitations

- The project will operate in a controlled local environment.
- Synthetic datasets will be the primary source of test evidence.
- It will not provide enterprise-scale monitoring.
- It will not deploy a full commercial SIEM platform.
- Detection results will depend on the quality and completeness of available event data.
- The project will not claim to detect every type of cyberattack.

## Expected Learning Outcomes

By completing this project, I expect to improve my understanding of:

- Security event processing.
- Detection engineering.
- Log analysis.
- Incident investigation.
- Evidence preservation.
- Security testing and evaluation.
- Technical documentation.

## Conclusion

The Mini SOC and Threat Detection Laboratory is a realistic continuation of the cybersecurity practical work completed during Weeks 1–11.

It combines Python-based event analysis, security detection scenarios and evidence-led incident investigation into one reproducible project.

The proposed scope is designed to be achievable within one week using free tools and synthetic datasets.
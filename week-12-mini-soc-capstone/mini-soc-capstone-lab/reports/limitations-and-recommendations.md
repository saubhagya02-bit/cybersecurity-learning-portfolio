# Mini SOC Limitations and Recommendations

## Introduction

The Mini SOC and Threat Detection Laboratory demonstrates a lightweight approach to security event monitoring, detection and investigation.

Although the prototype successfully processes synthetic event datasets and identifies predefined security scenarios, it has limitations that affect its suitability for operational environments.

This document identifies the current limitations and recommends possible improvements.

## Current Limitations

### 1. Synthetic Datasets

The application currently uses manually created CSV datasets rather than live organisational security logs.

Consequently, the event patterns may not represent the complexity and variability of real-world environments.

### 2. Limited Detection Rules

The prototype implements three detection use cases:

- Repeated authentication failures.
- Successful login following repeated failures.
- Unexpected privilege changes.

Other suspicious activities are outside the current detection scope.

### 3. Static Detection Thresholds

The detection thresholds are predefined in the Python implementation.

The system does not dynamically adjust thresholds based on user behaviour, organisational policies or historical activity.

### 4. No Real-Time Monitoring

The application processes CSV files when executed.

It does not continuously monitor operating systems, network devices or application logs.

### 5. Limited Incident Management

The prototype generates alerts and chronological incident timelines.

However, it does not provide automated incident assignment, investigation workflows, notifications or response actions.

### 6. No Graphical Dashboard

The current interface is terminal-based.

It does not provide a graphical dashboard for viewing alerts, monitoring activity or exploring incident timelines.

### 7. Limited Evaluation Dataset

The evaluation uses a small collection of predefined synthetic scenarios.

The results therefore cannot establish detection performance across diverse or previously unseen security events.

## Recommendations for Future Improvements

### 1. Expand Detection Coverage

Additional detection rules could be introduced to identify:

- Unusual login activity.
- Repeated access-denied events.
- Unexpected account activity.
- Suspicious application configuration changes.

### 2. Introduce Configurable Detection Rules

Move detection thresholds into a configuration file.

This would allow authorised administrators to modify detection settings without changing the Python source code.

### 3. Introduce Structured Storage

SQLite could be introduced to store events, alerts and investigation records.

This would support querying and historical analysis.

### 4. Develop a Monitoring Dashboard

A lightweight dashboard could display:

- Total processed events.
- Alert counts by detection rule.
- Recent security events.
- Incident timelines.
- Test and evaluation summaries.

### 5. Improve Evaluation

Future evaluations should include larger and more varied synthetic datasets, additional boundary conditions and carefully documented expected outcomes.

### 6. Improve Application Logging

Structured application logs could make it easier to troubleshoot processing errors and understand how detection decisions were produced.

## Ethical and Operational Considerations

Any future integration with real systems should require appropriate authorisation.

Security event records may contain sensitive information. Access controls, data minimisation, secure storage and retention policies should be considered before processing real organisational logs.

Detection alerts should be treated as indicators requiring investigation rather than automatic proof of malicious activity.

Automated response actions should not be introduced without appropriate safeguards and human oversight.

## Conclusion

The Mini SOC prototype provides a practical foundation for understanding security monitoring and detection engineering.

Its current limitations are appropriate for an educational laboratory project, but further development would be necessary before considering operational deployment.

The recommended improvements provide a roadmap for extending the prototype while maintaining a responsible and evidence-based approach to cybersecurity.

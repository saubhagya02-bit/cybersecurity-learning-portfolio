# Mini SOC Detection Performance Evaluation Report

## Introduction

This report evaluates the performance of the Mini SOC and Threat Detection Laboratory. The evaluation examines three Python-based detection rules using manually created synthetic security event datasets.

The purpose is to determine whether the implemented detection rules identify predefined suspicious activity while avoiding alerts for selected normal or non-matching scenarios.

## Evaluation Environment

| Component | Description |
|---|---|
| Operating System | Ubuntu Linux |
| Programming Language | Python 3.10 |
| Development Environment | Python virtual environment |
| Data Format | CSV |
| Testing Framework | Python unittest |
| Dataset Type | Synthetic security events |

No real organisational authentication logs or personal information were used.

## Detection Rules Evaluated

### UC-01 – Repeated Authentication Failures

Detects five or more failed login events associated with the same username and source IP within a five-minute window.

### UC-02 – Successful Login After Repeated Failures

Detects a successful login following five failed login attempts from the same username and source IP, according to the configured time conditions.

### UC-03 – Unexpected Privilege Change

Detects a successful privilege transition from `standard_user` to `administrator`.

## Evaluation Results

| Detection Rule | True Positives | False Positives | True Negatives | False Negatives | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| UC-01 | 1 | 0 | 2 | 0 | 100% | 100% |
| UC-02 | 1 | 0 | 1 | 0 | 100% | 100% |
| UC-03 | 1 | 0 | 2 | 0 | 100% | 100% |

The results indicate that all three rules correctly identified their expected detection scenarios in the supplied test datasets.

## Boundary Testing

The repeated authentication failure rule was additionally evaluated using three boundary scenarios.

| Scenario | Events | Expected Result | Actual Result |
|---|---|---|---|
| Alice | Four failures within three minutes | No alert | No alert |
| Bob | Five failures within four minutes | Alert | Alert |
| Charlie | Five failures spanning five minutes and one second | No alert | No alert |

The results demonstrate that the configured threshold and time-window conditions behaved as expected in these scenarios.

## Automated Testing

The project includes 25 automated tests covering:

- CSV event loading.
- Event validation.
- Event processing.
- Detection rule behaviour.
- Main application integration.
- Boundary and edge-case conditions.

All 25 tests passed during the complete test-suite execution.

## Analysis and Discussion

The evaluation demonstrates that the implemented detection rules can identify the predefined synthetic security scenarios.

UC-01 successfully distinguished between four failed login attempts and five failed attempts within the configured time window.

UC-02 identified a successful login following repeated authentication failures.

UC-03 detected the successful transition from a standard user role to an administrator role while excluding the unsuccessful privilege-change event.

The generated incident timelines also provided chronological event information to support further investigation.

However, the evaluation dataset is small and manually constructed. Therefore, the results cannot establish how the detection rules would perform against complex, noisy or previously unseen real-world security events.

## Limitations

The current implementation has several limitations:

- It uses manually created synthetic datasets.
- It does not collect events from live systems.
- Detection thresholds are predefined.
- It does not provide a graphical dashboard.
- It does not integrate with an external SIEM platform.
- It does not perform automated incident containment.
- Its evaluation results are limited to the implemented test scenarios.

## Conclusion

The Mini SOC and Threat Detection Laboratory successfully demonstrates a basic security event monitoring and detection workflow.

The application loads and validates CSV events, applies three detection rules, generates alerts, creates incident timelines and evaluates detection outcomes.

All 25 automated tests passed, and the three detection rules produced the expected results in the predefined synthetic scenarios.

The project provides a practical foundation for understanding security monitoring, event analysis, detection logic and evidence-based incident investigation.

The evaluation results should be interpreted within the limitations of the controlled laboratory environment.

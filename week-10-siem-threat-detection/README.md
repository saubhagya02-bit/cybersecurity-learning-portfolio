# Week 10 – SIEM and Practical Threat Detection

## Overview

This week focuses on understanding Security Information and Event Management (SIEM) concepts and developing practical event-analysis and threat-detection skills.

The investigation uses a lightweight Python-based local log-analysis approach with synthetic security event datasets.

The activities demonstrate event filtering, aggregation, detection hypotheses, threshold-based detection, boundary testing and data-quality validation.

## Learning objectives

- Understand SIEM architecture and its purpose.
- Compare self-hosted SIEM platforms with lightweight local log analysis.
- Understand security event collection and analysis.
- Develop basic detection rules using Python.
- Evaluate detection results using controlled synthetic datasets.
- Investigate the effects of duplicate events and missing timestamps.
- Understand false positives, false negatives and detection limitations.

## Environment

| Component | Details |
|---|---|
| Operating system | Ubuntu 22.10 |
| Virtualisation | Oracle VirtualBox |
| Programming language | Python 3 |
| Event format | CSV |
| Analysis approach | Local Python-based event analysis |

## Investigation activities

| Activity | Description |
|---|---|
| Tool selection | Compared Wazuh with lightweight local event analysis. |
| Event preparation | Created a synthetic security event dataset. |
| Event analysis | Used Linux commands to search, filter and aggregate events. |
| Detection implementation | Developed Python logic for three detection use cases. |
| Boundary testing | Tested events below configured detection thresholds. |
| Detection evaluation | Compared expected and observed results. |
| Detection refinement | Investigated the effect of duplicate records. |
| Data-quality testing | Tested handling of events with missing timestamps. |

## Detection use cases

Three detection scenarios were implemented:

1. **Repeated authentication failures:** Detects five or more failed login events for the same user and source IP within five minutes.
2. **Repeated unsuccessful HTTP requests:** Detects three or more unsuccessful requests for the same resource and source IP within two minutes.
3. **Unrecognised privilege changes:** Identifies privilege-change events performed by accounts outside the manually defined approved account list.

## Repository contents

- `README.md` – Week 10 overview and activity summary.
- `learning-record.md` – Learning activities, practical work and reflections.
- `environment-setup.md` – Monitoring environment preparation.
- `tool-selection.md` – Comparison and selection of monitoring approaches.
- `detection-use-cases.md` – Detection hypotheses and rule definitions.
- `detection-evaluation.md` – Detection testing and evaluation results.
- `refinement-report.md` – Duplicate-event testing and detection refinement.
- `screenshots/` – Sanitised evidence of practical activities.

## Important limitations

This investigation uses synthetic event records and a lightweight local analysis script. It is not a full SIEM deployment and does not demonstrate real-world detection accuracy.

Generated alerts identify records that require further investigation; they do not independently prove malicious activity.

## Key learning outcome

This investigation developed foundational knowledge of security event analysis and practical threat detection. It demonstrated the importance of event validation, appropriate detection thresholds, data quality and evidence-based investigation.

## Authorised-use statement

All practical activities were conducted in a controlled learning environment using synthetic datasets. The work is intended for educational purposes.
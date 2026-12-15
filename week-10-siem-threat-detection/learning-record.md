# Week 10 – Learning Record: SIEM and Practical Threat Detection

## Learning objectives

The objective of this week's activities was to understand how security monitoring and event analysis support practical threat detection.

The main learning objectives were to:

- Understand the purpose of Security Information and Event Management (SIEM) systems.
- Compare a self-hosted SIEM with lightweight local log analysis.
- Understand event collection, filtering, searching and aggregation.
- Develop detection hypotheses based on observable event patterns.
- Implement basic detection logic using Python.
- Evaluate detection behaviour using synthetic event datasets.
- Identify limitations such as duplicate events, missing timestamps and false alerts.
- Refine detection logic to improve the quality of event analysis.

## Monitoring environment

The investigation was conducted in an isolated Ubuntu virtual machine using a lightweight local event-analysis workflow.

The environment was selected after considering the available virtual machine resources.

| Component | Environment |
|---|---|
| Operating system | Ubuntu 22.10 |
| Virtualisation | Oracle VirtualBox |
| Programming language | Python 3 |
| Event storage | CSV files |
| Analysis method | Python-based local log analysis |
| Working directory | `~/week10-siem-lab` |

A full SIEM deployment was not selected because the available virtual machine resources were limited. Instead, a lightweight approach was used to demonstrate event processing and detection concepts.

**Important:** This implementation is a local event-analysis exercise, not a fully deployed SIEM platform.

## Tool selection and justification

Two approaches were considered:

### Approach A – Wazuh SIEM

Wazuh is an open-source security monitoring platform that supports centralised log collection, security event analysis, alerting and endpoint monitoring.

Advantages:

- Centralised security monitoring.
- Security event collection and analysis.
- Alert generation and investigation.
- Support for endpoint monitoring.

Limitations:

- Requires additional system resources.
- Deployment and configuration are more complex.
- May be unsuitable for the available virtual machine resources.

### Approach B – Lightweight local log analysis

The selected approach used CSV datasets and Python scripts to process and analyse security events.

Advantages:

- Low resource requirements.
- Simple to configure.
- Provides practical experience with event processing.
- Allows controlled testing with synthetic events.
- Makes detection logic easier to understand and document.

**Selection:** Lightweight local log analysis was selected because it was appropriate for the available environment and the learning objectives.

## Practical investigation activities

### Environment preparation

Created a dedicated working directory:

```bash
mkdir -p ~/week10-siem-lab
cd ~/week10-siem-lab
```

Collected information about the operating system, available disk space, memory and Python version.

This established the available resources before selecting the monitoring approach.

### Tool comparison

Compared Wazuh with lightweight local log analysis.

The comparison considered:

- Hardware requirements.
- Supported data sources.
- Event searching and filtering.
- Deployment complexity.
- Licensing and documentation.
- Suitability for the available environment.

The comparison and selection rationale were documented in `tool-selection.md`.

### Synthetic event dataset creation

Created `sample-events.csv` containing synthetic authentication, HTTP request and privilege-change events.

The dataset included:

- Successful authentication events.
- Repeated failed authentication events.
- Normal HTTP requests.
- Repeated unsuccessful HTTP requests.
- Approved privilege changes.
- An unrecognised privilege-change record.

The dataset contained 15 event records.

The events were intentionally created for controlled detection testing and do not represent actual security incidents.

### Event searching, filtering and aggregation

Used Linux commands to inspect and filter the dataset.

Examples:

```bash
head -n 5 sample-events.csv
```

```bash
grep ',auth,login,' sample-events.csv | grep ',failure,'
```

```bash
grep ',web,http_request,' sample-events.csv | grep ',failure,'
```

```bash
grep ',system,privilege_change,' sample-events.csv
```

Event aggregation was performed using:

```bash
tail -n +2 sample-events.csv | cut -d',' -f2 | sort | uniq -c
```

The resulting event-source counts were:

| Event source | Number of events |
|---|---:|
| Authentication | 8 |
| Web | 5 |
| System | 2 |
| **Total** | **15** |

This activity demonstrated how filtering and aggregation can help identify patterns in event data.

### Python-based detection logic

Created `detect.py` to analyse the synthetic event dataset.

The script loads CSV records, validates event information, processes timestamps and evaluates three detection use cases.

| Detection ID | Detection scenario | Detection condition |
|---|---|---|
| UC-01 | Repeated authentication failures | Five or more failed logins for the same user and source IP within five minutes. |
| UC-02 | Repeated unsuccessful HTTP requests | Three or more unsuccessful requests for the same resource and source IP within two minutes. |
| UC-03 | Unrecognised privilege changes | A privilege-change event performed by an account outside the approved account list. |

The initial execution successfully processed all 15 records and generated the expected alerts for the three designed scenarios.

The results demonstrated how detection hypotheses can be translated into basic programmatic detection logic.

### Boundary testing

Created `boundary-events.csv` to test activity that remained below the configured detection thresholds.

The dataset contained:

- Four failed authentication events for the same user and source IP.
- Two unsuccessful HTTP requests for the same resource and source IP.
- One normal successful login.
- One normal successful HTTP request.
- One approved privilege change.

The script processed all nine events.

**Observed results:**

| Detection | Expected result | Observed result |
|---|---|---|
| UC-01 | No alert because there were fewer than five failures. | No alert |
| UC-02 | No alert because there were fewer than three unsuccessful requests. | No alert |
| UC-03 | No alert because the privilege change was performed by an approved account. | No alert |

This confirmed that the detection rules did not generate alerts for the tested below-threshold and approved activities.

### Detection evaluation

Documented the expected and observed results for the primary and boundary datasets in `detection-evaluation.md`.

The evaluation considered:

- Whether each detection condition was triggered.
- Whether normal activity was ignored.
- Whether the configured thresholds behaved as expected.
- Whether alternative explanations could exist for an alert.

Because the datasets were synthetic and did not represent a labelled real-world environment, no real-world detection accuracy or precision and recall claims were made.

### Duplicate-event testing and detection refinement

Created `duplicate-events.csv` to investigate how duplicate records could affect detection results.

The original detection script processed six records, including one exact duplicate. It generated a UC-01 alert because the duplicate record increased the event count to the configured threshold.

A refined version, `detect-refined.py`, was developed to ignore exact duplicate CSV rows before applying detection logic.

The refined approach was designed to:

- Identify exact duplicate records.
- Ignore repeated copies of the same record.
- Count valid unique events.
- Continue analysing the remaining records.

The original and refined outputs were used to investigate how duplicate events can influence threshold-based detection.

### Missing-timestamp testing

Created `missing-timestamp-events.csv` to examine how the detection script handles incomplete event records.

The dataset contained five records:

- One successful login.
- One failed login with a missing timestamp.
- Three additional failed login events with valid timestamps.

Executed the test using:

```bash
python3 detect-missing-test.py
```

**Observed terminal results:**

| Test result | Observed value |
|---|---:|
| Total input records | 5 |
| Valid events loaded | 4 |
| Rows skipped | 1 |
| UC-01 alerts | 0 |
| UC-02 alerts | 0 |
| UC-03 alerts | 0 |

The script reported:

```text
Skipping invalid or incomplete CSV row: 3
```

The record with the missing timestamp was skipped because the timestamp could not be parsed.

The remaining three failed authentication events did not meet the five-event detection threshold. Therefore, UC-01 correctly generated no alert.

This test demonstrated why timestamp validation is important when processing security event data.

## Key concepts learned

### Centralised monitoring and event analysis

Learned that SIEM platforms collect and analyse security events from multiple sources to support monitoring and investigation.

### Event filtering and aggregation

Learned how filtering and counting events can reveal patterns that may not be obvious when examining individual records.

### Detection hypotheses

A detection rule should begin with a clear hypothesis that identifies:

- The event source.
- Relevant event fields.
- Suspicious conditions.
- Thresholds.
- Time windows.
- Expected behaviour.

### False positives and false negatives

A false positive occurs when normal activity is incorrectly identified as suspicious.

A false negative occurs when suspicious activity is not detected.

Detection rules must be evaluated carefully because thresholds alone cannot establish whether an activity is malicious.

### Data quality

Duplicate records and missing timestamps can affect detection results.

Event validation, deduplication and consistent timestamps are important for reliable event analysis.

### Threat hunting and alert-driven investigation

Alert-driven investigation starts with an alert generated by a detection rule.

Threat hunting involves proactively examining available event data for patterns that may not already trigger an alert.

Both approaches require evidence-based interpretation.

## Challenges and limitations

The investigation highlighted several limitations:

1. A lightweight local analysis script does not provide all the capabilities of a full SIEM.
2. The datasets were synthetic and did not represent real enterprise security logs.
3. Detection thresholds were configured for demonstration rather than derived from long-term baseline activity.
4. Exact duplicate detection does not identify every possible form of duplicate or repeated event.
5. Missing timestamps prevent accurate placement of an event within a time window.
6. A detection alert does not prove that a security incident occurred.
7. The approved account list was manually defined for this exercise.
8. The investigation did not establish real-world detection accuracy.

## Overall learning outcome

Through this week's activities, I gained practical experience in preparing an event-analysis environment, comparing monitoring approaches, creating synthetic security datasets, filtering and aggregating events, and implementing basic detection logic using Python.

The boundary, duplicate-event and missing-timestamp tests helped demonstrate why detection rules must be evaluated beyond their initial successful execution.

I also learned that security monitoring is not simply about generating alerts. It requires understanding the data, validating event quality, defining reasonable detection conditions and investigating alternative explanations.

The practical exercise provided a foundation for understanding SIEM concepts and the importance of reliable event data in security operations.

## Evidence and screenshots

The following screenshots document the practical work:

| Screenshot | Description |
|---|---|
| `01-monitoring-environment.png` | Ubuntu monitoring environment and resource information. |
| `02-synthetic-event-dataset.png` | Synthetic event dataset. |
| `03-event-search-and-filtering.png` | Event searching and filtering commands. |
| `04-event-aggregation.png` | Event-source aggregation results. |
| `05-detection-script-results.png` | Initial Python detection results. |
| `06-boundary-test-results.png` | Boundary testing results. |
| `07-refinement-comparison.png` | Original and refined duplicate-event test results. |
| `08-missing-timestamp-test.png` | Missing-timestamp validation results. |

## References

- Bolen, S. (2025). *Step-by-Step Guide to Practicing with SIEMs (Free).* Medium.
- Wazuh Documentation. https://documentation.wazuh.com/
- OTRF Security Datasets. https://github.com/OTRF/Security-Datasets

---

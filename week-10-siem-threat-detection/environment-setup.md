# Week 10 — Monitoring Environment Setup

## Objective

Establish a lightweight local environment for practising security event collection, searching, filtering and detection.

## Environment

- Operating System: Ubuntu 22.10
- Virtualisation: Oracle VirtualBox
- Programming Language: Python 3.10.7
- Monitoring Approach: Local log analysis
- Dataset Format: CSV
- Dataset Type: Synthetic security events

## Resource Considerations

The Ubuntu virtual machine has approximately:

- RAM: 1.9 GiB
- Available disk space: 6.8 GB
- Python version: 3.10.7

Due to the available resources, local log analysis was selected instead of installing a full SIEM platform.

## Lab Workspace

The following directory was created:

`~/week10-siem-lab`

The workspace contains:

- `sample-events.csv` — Synthetic security event dataset.
- `detect.py` — Python detection script (to be created in a later task).

## Dataset Description

The synthetic dataset contains 15 event records covering:

- Authentication successes and failures.
- HTTP requests and unsuccessful responses.
- System privilege-change events.

The dataset will be used to develop and evaluate three detection use cases.

## Monitoring Workflow

1. Prepare synthetic event data.
2. Import and inspect the CSV dataset.
3. Search and filter events.
4. Aggregate event records.
5. Develop detection logic.
6. Test normal, suspicious and boundary cases.
7. Refine one detection based on the results.

## Limitations

This is a lightweight local log-analysis environment, not a complete SIEM deployment. It does not provide automatic multi-system collection, a centralised SIEM dashboard or enterprise-level correlation.

## Evidence

- `01-monitoring-environment.png`
- `02-synthetic-event-dataset.png`

These screenshots document the environment and synthetic dataset preparation.
# Synthetic Security Event Datasets

## Purpose

This directory contains fictional security event records created for the Mini SOC and Threat Detection Laboratory.

The datasets support the development and evaluation of three detection use cases:

- UC-01: Repeated authentication failures.
- UC-02: Successful login following repeated failures.
- UC-03: Unexpected privilege changes.

## Data Source

All records are manually created synthetic data.

No real authentication logs, personal information, production system records, or third-party private datasets are included.

## CSV Schema

| Field | Description |
|---|---|
| event_id | Unique event identifier |
| timestamp | Date and time of the event |
| username | Fictional account name |
| source_ip | Documentation-only IP address |
| event_type | Type of security event |
| status | Event outcome |
| source_role | Previous role during a privilege change |
| target_role | New role during a privilege change |

## Dataset Files

| File | Purpose |
|---|---|
| normal-events.csv | Represents ordinary user activity |
| authentication-failures.csv | Tests repeated authentication failure detection |
| login-after-failures.csv | Tests successful login following repeated failures |
| privilege-changes.csv | Tests unexpected privilege changes |
| boundary-test-events.csv | Tests threshold and time-window boundaries |

## Data Handling

- All usernames are fictional.
- IP addresses use documentation-only ranges.
- Timestamps are synthetic.
- No real credentials or passwords are stored.
- The datasets are intended for local educational testing only.

## Limitations

Synthetic records do not represent every condition found in real enterprise environments. Detection results must be interpreted as investigation indicators rather than proof of malicious activity.

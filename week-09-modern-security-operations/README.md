# Week 9 — Modern Security Operations

## Overview

Week 9 focuses on modern cybersecurity and security operations, exploring how organisations protect their infrastructure, applications, identities, and data through coordinated defensive activities.

This week connects concepts from previous investigations, including Linux administration, network analysis, web application security, and professional security reviews, to the wider security operations process.

The main learning objective is to understand how organisations design defensive architectures, analyse security events, and select appropriate monitoring and response technologies.

## Learning Objectives

- Understand preventive, detective, and corrective security controls.
- Understand identity and access management, least privilege, and Zero Trust.
- Explain the role of a Security Operations Centre (SOC).
- Understand security events, alerts, incidents, and escalation.
- Examine system logs and interpret ordinary and unusual activity.
- Understand centralised logging and security monitoring.
- Compare SIEM, IDS, IPS, EDR, XDR, and SOAR.
- Recommend proportionate defensive technologies for a small organisation.
- Recognise the importance of privacy, log protection, and evidence-based investigation.

## Learning Resources

**Primary learning resource:** Microsoft Security 101

Selected learning areas:

- Module 1 — Basic Security Concepts
- Module 2 — Identity and Access Management
- Module 3 — Network Security
- Module 4 — Security Operations
- Module 6 — Infrastructure Security
- Module 7 — Data Security

Additional practical reference:

- Practicing with SIEMs — Scott Bolen

## Repository Structure

```text
week-09-modern-security-operations/
│
├── README.md
│
├── learning-record.md
│
├── enterprise-security-architecture.md
│
├── security-event-analysis.md
│
├── defensive-technology-comparison.md
│
├── reflection.md
│
└── screenshots/
    ├── 01-journalctl-recent.png
    ├── 02-var-log-listing.png
    ├── 03-syslog-tail.png
    └── 04-auth-log-tail.png
```

*The screenshot filenames above are examples. Include only screenshots that correspond to commands actually executed and evidence actually collected.*

## Weekly Investigations

### Investigation A — Enterprise Security Architecture

**Objective:** Design a proposed security architecture for a small organisation.

The scenario includes:

- A public-facing web application.
- An application server and database.
- Employee workstations.
- Remote employee access.
- Network security controls.
- Centralised log collection and monitoring.

The investigation identifies:

- Important organisational assets.
- Trust boundaries and security zones.
- Potential threats and vulnerabilities.
- Preventive, detective, and corrective controls.
- Relevant security event sources.
- Central monitoring responsibilities.
- Visibility gaps and monitoring limitations.

**Deliverable:** `enterprise-security-architecture.md`

The architecture is a proposed design for the scenario. It does not represent a deployed enterprise environment.

### Investigation B — Security Event Analysis

**Objective:** Examine authorised Ubuntu system logs and distinguish ordinary activity from events that may require further investigation.

The investigation examines available log sources, including:

- Systemd journal, where available.
- `/var/log/syslog`, where available.
- `/var/log/auth.log`, where available.
- Other relevant system log files.

The analysis considers:

- Timestamps and event sources.
- User and process information.
- Event messages and outcomes.
- Ordinary system activity.
- Unusual events and possible explanations.
- Additional evidence required for further investigation.
- Limitations of the available log data.

**Deliverable:** `security-event-analysis.md`

**Evidence:** Sanitised screenshots stored in `screenshots/`.

An unusual log entry is not automatically evidence of a security incident. Findings are based on the actual entries examined.

### Investigation C — Defensive Technology Comparison

**Objective:** Compare the roles and limitations of important defensive security technologies.

Technologies examined:

- Security Information and Event Management (SIEM).
- Intrusion Detection System (IDS).
- Intrusion Prevention System (IPS).
- Endpoint Detection and Response (EDR).
- Extended Detection and Response (XDR).
- Security Orchestration, Automation and Response (SOAR).

The comparison considers:

- Inputs and outputs.
- Operational purpose.
- Limitations.
- Staffing requirements.
- Event volume.
- Privacy.
- Cost and operational complexity.

The investigation concludes with a recommended technology combination for the small organisation described in Investigation A.

**Deliverable:** `defensive-technology-comparison.md`

This is a conceptual comparison and recommendation, not a claim that these enterprise tools were installed or tested.

## Learning Record

`learning-record.md` documents the concepts studied using Microsoft Security 101 and connects the learning material to the weekly investigations.

Topics include:

- Security fundamentals and risk management.
- Identity and access management.
- Zero Trust.
- Network and infrastructure security.
- Security Operations Centres.
- Logging and SIEM.
- Application security.
- Infrastructure and data protection.

## Reflection

`reflection.md` discusses the main lessons learned during Week 9, including:

- Why preventive controls alone are insufficient.
- The difference between events, alerts, and incidents.
- The importance of reliable timestamps and complete logs.
- The relationship between Zero Trust and continuous monitoring.
- Privacy risks associated with excessive logging and retention.
- Connections between Week 9 and previous cybersecurity investigations.
- Preparation for Week 10 SIEM and detection activities.

## Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Ubuntu Linux | Authorised system log investigation |
| Oracle VirtualBox | Isolated virtual machine environment |
| `journalctl` | Inspect systemd journal entries, where available |
| `systemctl` | Examine system services |
| Linux `/var/log` files | Review available system and authentication logs |
| Microsoft Security 101 | Study security concepts and operations |
| PlantUML / diagramming tool | Represent the proposed enterprise architecture |
| Git and GitHub | Version control and portfolio documentation |

## Ethical Scope

All practical investigations are limited to systems owned by me or environments for which I have explicit authorisation.

This week's work uses my own Ubuntu virtual machine and a hypothetical small-organisation architecture.

The investigation does not involve monitoring other people, testing public services, or accessing systems without permission.

Before publishing evidence:

- Remove usernames, hostnames, IP addresses, and other identifying information where appropriate.
- Never publish passwords, access tokens, or credentials.
- Do not upload private logs or personal information.
- Use only permitted learning resources and datasets.

No paid software, cloud subscription, or AI API is required for these investigations.

## Key Learning Outcomes

By completing Week 9, I developed a better understanding of:

1. How defensive controls work together to protect organisational assets.
2. How security architecture supports monitoring and access control.
3. How Linux system logs can provide evidence of system activity.
4. Why unusual events require contextual investigation.
5. How SIEM, IDS/IPS, EDR, XDR, and SOAR support security operations.
6. Why technology selection must consider organisational resources and operational requirements.
7. Why log privacy, integrity, and retention are important.

# Week 9 — Reflection

## Introduction

Week 9 focused on modern security operations and how organisations protect their infrastructure, applications, identities, and data through coordinated defensive activities.

Through the learning materials and three investigations, I developed a better understanding of how security architecture, system logging, monitoring technologies, and incident response work together.

The main lesson I learned is that cybersecurity is not achieved through preventive controls alone. Organisations also need to monitor activity, investigate unusual events, and respond appropriately when potential security issues are identified.

## Why Preventive Controls Are Not Enough

Preventive controls are important because they reduce the likelihood of security incidents.

Examples include:

- Firewalls that control network access.
- Multi-factor authentication that strengthens account protection.
- Access controls that restrict access to authorised users.
- Network segmentation that limits unnecessary communication.
- System hardening and security updates that reduce vulnerabilities.

However, preventive controls cannot guarantee that every threat will be blocked.

For example, a user account may be compromised even when an organisation uses authentication controls. An application may also contain an unexpected vulnerability that was not identified during development.

Therefore, organisations need detective controls such as security monitoring, log analysis, IDS, and SIEM capabilities.

Corrective controls are also necessary to help organisations respond to incidents, restore affected systems, and reduce the likelihood of similar problems occurring again.

I learned that preventive, detective, and corrective controls should work together as part of a defence-in-depth strategy.

## Event, Alert, and Incident

One important concept from this week was understanding the difference between a security event, an alert, and a security incident.

- **Security event:** An observable activity recorded by a system, such as a user login, service startup, or application request.
- **Security alert:** A notification generated when an event or combination of events matches a detection rule or condition that requires attention.
- **Security incident:** An event or series of events that has been assessed and determined to involve an actual or suspected security impact requiring an organised response.

For example, a failed login attempt is a security event. Several failed attempts may trigger an alert. However, the alert does not automatically prove that an account has been compromised.

Further investigation is required to determine whether the activity represents a genuine security incident.

This distinction helped me understand why security analysts must examine evidence and context before making conclusions.

## Importance of Logs and Monitoring

Investigation B helped me understand how system logs provide evidence about activity occurring within an operating system.

By examining Ubuntu logs, I observed information about:

- User and administrative activity.
- Package-management operations.
- Service and application activity.
- Network connection events.
- System warnings and errors.

I also learned that log entries contain useful information such as timestamps, process names, user identifiers, event messages, and operation outcomes.

However, logs do not always provide a complete explanation of an event.

For example, a service timeout or application traceback may indicate a technical problem, but it does not independently establish malicious activity.

Missing logs can also create visibility gaps. If a system does not record an important activity, investigators may not have enough evidence to reconstruct what happened.

Incorrect timestamps or inconsistent time zones can make it difficult to build an accurate event timeline.

Therefore, organisations should configure reliable time synchronisation, collect logs from relevant sources, protect log integrity, and retain records for appropriate periods.

## Zero Trust and Continuous Monitoring

Zero Trust is based on the principle that access should not automatically be trusted simply because a user or device is inside an organisational network.

Access decisions should consider identity, permissions, device context, and the sensitivity of the requested resource.

Important principles include:

- Verify explicitly.
- Apply least-privilege access.
- Limit unnecessary access.
- Continuously evaluate relevant security signals.

I learned that Zero Trust and security monitoring complement each other.

Access controls help determine who can access a resource, while monitoring helps organisations understand what activity occurs before, during, and after access is granted.

For example, an authenticated user may still generate unusual activity that requires investigation.

## Risks of Excessive Logging and Retention

Although collecting logs is important, collecting everything without a clear purpose can introduce additional risks.

Excessive logging can:

- Increase storage and processing costs.
- Make important events harder to identify.
- Collect unnecessary personal or sensitive information.
- Increase the impact of unauthorised access to log repositories.
- Create additional responsibilities for data retention and deletion.

Organisations should collect information that supports security and operational requirements rather than retaining unnecessary information indefinitely.

Logs should be protected through access controls, secure transmission, suitable storage, and clearly defined retention periods.

Sensitive information such as passwords, access tokens, and unnecessary personal data should not be exposed in logs.

## Defensive Technologies and Their Roles

Investigation C helped me understand that defensive technologies provide different capabilities.

- **SIEM:** Collects and correlates security events from multiple sources to support centralised monitoring.
- **IDS:** Detects potentially suspicious network or system activity.
- **IPS:** Detects and can apply configured prevention actions against suspicious activity.
- **EDR:** Monitors endpoints and supports investigation and response.
- **XDR:** Combines security information from multiple domains to provide broader detection and investigation.
- **SOAR:** Coordinates and automates suitable security workflows.

I learned that these technologies should not be selected simply because they are available.

The appropriate combination depends on organisational size, staffing, event volume, privacy requirements, cost, and operational needs.

For a small organisation, a manageable combination of centralised log monitoring, endpoint protection, and appropriate network security controls may be more practical than deploying several overlapping enterprise platforms.

## Connections to Previous Weeks

Week 9 connected several concepts from my earlier cybersecurity investigations.

- **Week 1 — Security Foundations:** Risk, threats, vulnerabilities, controls, and defence in depth provide the foundation for security operations.
- **Week 2 — Wireshark:** Network traffic analysis helps explain how network activity can become useful security evidence.
- **Week 3 — Linux Foundations:** Linux commands, permissions, users, services, and system logs support operating-system monitoring.
- **Week 4 — Network Discovery and Traffic Analysis:** Network discovery and packet analysis provide context for network security monitoring.
- **Week 5 — HTTP Investigation:** Browser requests, application responses, and server-side behaviour are useful sources of application security events.
- **Week 6 — Vulnerability Mechanisms:** Understanding injection and access-control weaknesses helps identify application risks that monitoring should support.
- **Week 7 — Burp Request Analysis:** Request analysis helps explain how application behaviour can be investigated and documented.
- **Week 8 — Professional Security Review:** Architecture review, risk assessment, and evidence-based recommendations connect directly to enterprise security operations.

These connections helped me understand that security operations depend on knowledge from multiple areas rather than one individual tool or technology.

## What I Learned from the Investigations

### Investigation A — Enterprise Security Architecture

I learned how different organisational assets can be separated into security zones and protected using appropriate controls.

I also understood the importance of centralised monitoring and identifying visibility gaps.

A proposed architecture can show where logs should be collected, but a diagram alone does not prove that the controls have been deployed or tested.

### Investigation B — Security Event Analysis

I learned how to examine actual Ubuntu system logs and interpret ordinary and unusual entries.

I also learned that an unusual event is not automatically evidence of compromise.

A reliable investigation requires timestamps, event context, supporting evidence, alternative explanations, and an honest discussion of limitations.

### Investigation C — Defensive Technology Comparison

I learned that SIEM, IDS/IPS, EDR, XDR, and SOAR have different purposes and limitations.

Selecting defensive technologies requires consideration of the organisation's actual needs, available resources, privacy responsibilities, and ability to operate the tools effectively.

## Preparation for Week 10

Week 9 provided a foundation for the practical SIEM and detection work planned for Week 10.

Two useful log sources for further investigation are:

1. **Ubuntu authentication logs:** These can provide information about login activity, privilege-related operations, and authentication events.
2. **Ubuntu system journal:** This can provide information about system services, application activity, warnings, and errors.

The next step is to understand how events can be collected, searched, filtered, and analysed to develop detection hypotheses.

I also need to understand how detection rules, thresholds, time windows, and false positives affect the quality of security alerts.

## Final Reflection

Overall, Week 9 improved my understanding of how security operations connect architecture, monitoring, event analysis, and incident response.

Before this week, I mainly associated cybersecurity with preventing vulnerabilities and protecting systems through individual security controls. I now understand that organisations also need continuous visibility into system activity and a structured process for investigating potential threats.

The most important lesson is that security decisions should be evidence-based. A warning, unusual event, or alert should not automatically be treated as proof of compromise. Investigators must understand the context, identify missing information, consider alternative explanations, and communicate the limitations of their findings.

This week also helped me understand that effective security operations are not necessarily based on using the largest number of security tools. They depend on selecting appropriate controls, collecting useful evidence, protecting sensitive information, and ensuring that security events can be investigated and handled responsibly.
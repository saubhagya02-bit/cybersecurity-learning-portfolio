# Investigation C — Defensive Technology Comparison

## Objective

Compare five important defensive security technologies: Security Information and Event Management (SIEM), Intrusion Detection and Prevention Systems (IDS/IPS), Endpoint Detection and Response (EDR), Extended Detection and Response (XDR), and Security Orchestration, Automation and Response (SOAR).

The comparison focuses on their inputs, outputs, operational purposes, and limitations. It also recommends a proportionate combination of technologies for the small organisation described in Investigation A.

The recommendation considers:

- Organisation size and available security staff.
- Volume of security events and logs.
- Privacy and protection of collected information.
- Implementation and operational costs.
- Ability to investigate and respond to security events.

## Organisation Scenario

The organisation used for this comparison is a small business with the following environment:

- A public-facing web application.
- An application server and database.
- Employee workstations.
- Remote employees who connect to organisational resources.
- Network security devices such as firewalls.
- Centralised log collection and security monitoring.

The organisation needs to monitor its infrastructure, identify unusual activity, investigate possible security incidents, and respond appropriately without introducing unnecessary operational complexity.

## Defensive Technology Comparison

### 1. Security Information and Event Management (SIEM)

**Definition**

A Security Information and Event Management (SIEM) system collects, aggregates, normalises, and analyses security logs and events from different sources across an organisation.

It helps security teams identify patterns and possible threats by correlating information from multiple systems.

**Inputs**

- Firewall logs.
- Server and operating-system logs.
- Application logs.
- Authentication and identity events.
- IDS/IPS alerts.
- Endpoint security alerts.
- Other security-related event data.

**Outputs**

- Security alerts and notifications.
- Correlated events.
- Dashboards and visual reports.
- Searchable security event records.
- Investigation information and reports.

**Operational purpose**

SIEM provides centralised visibility across an organisation's IT environment. It helps security teams detect suspicious patterns, investigate events, and understand activity that may involve multiple systems.

For example, repeated authentication failures followed by an unusual successful login could be correlated to create an alert for further investigation.

**Limitations**

- Requires suitable log sources and correct configuration.
- Large volumes of logs can increase storage and processing costs.
- Poor-quality or incomplete logs can reduce detection accuracy.
- Detection rules may generate false positives.
- Security staff must investigate and interpret alerts.
- Sensitive log data requires appropriate access controls and retention policies.

### 2. Intrusion Detection System (IDS) and Intrusion Prevention System (IPS)

**Definition**

An Intrusion Detection System (IDS) monitors network or system activity to identify patterns that may indicate suspicious or unauthorised behaviour.

An Intrusion Prevention System (IPS) performs a similar monitoring role but can also take configured preventive actions against detected activity.

**Inputs**

- Network traffic.
- Network packets and connection metadata.
- Traffic patterns.
- Configured detection rules and signatures.
- In some implementations, system activity or host-based events.

**Outputs**

- Suspicious activity alerts.
- Detection records and event logs.
- Reports about possible network threats.
- For IPS, configured prevention actions or traffic-blocking events.

**Operational purpose**

IDS helps identify potentially suspicious network activity and provides information for investigation.

IPS can help prevent certain detected network threats by applying configured blocking or prevention rules.

For example, an IDS may generate an alert when network activity matches a suspicious pattern, while an IPS may block traffic that matches an enabled prevention rule.

**Limitations**

- Encrypted traffic can limit visibility into application content.
- Incorrect rules may produce false positives or false negatives.
- Network-based systems may not see activity that does not pass through their monitoring point.
- IPS blocking actions can disrupt legitimate traffic if rules are incorrect.
- Detection depends on suitable placement, configuration, and updates.

### 3. Endpoint Detection and Response (EDR)

**Definition**

Endpoint Detection and Response (EDR) monitors endpoint devices such as workstations and servers to identify suspicious activity and support investigation and response.

It provides visibility into activity occurring on individual devices rather than focusing only on network traffic.

**Inputs**

- Endpoint process and application activity.
- Operating-system events.
- File and device activity.
- Endpoint security telemetry.
- Relevant security alerts.

**Outputs**

- Endpoint security alerts.
- Investigation timelines.
- Information about suspicious processes and activities.
- Device-level investigation records.
- Supported response actions, such as isolating an endpoint.

**Operational purpose**

EDR helps security teams investigate possible threats affecting employee workstations and servers.

For example, if a workstation generates an alert about suspicious application behaviour, EDR can provide endpoint activity information to help an analyst investigate the event.

**Limitations**

- Requires endpoint agents or supported endpoint integration.
- Coverage may be incomplete if devices are unmanaged or unsupported.
- Endpoint telemetry can generate large amounts of data.
- Alerts require investigation and appropriate response decisions.
- Deployment, licensing, maintenance, and staff training may increase costs.

### 4. Extended Detection and Response (XDR)

**Definition**

Extended Detection and Response (XDR) integrates security telemetry from multiple sources to provide broader threat detection, investigation, and response capabilities.

It extends endpoint-focused detection by combining information from areas such as endpoints, network traffic, cloud services, and email.

**Inputs**

- Endpoint security telemetry.
- Network activity and security events.
- Cloud service events.
- Email security events.
- Identity and authentication events.
- Threat intelligence information, where integrated.

**Outputs**

- Correlated security alerts.
- Prioritised incident information.
- Unified investigation views.
- Threat activity timelines.
- Supported investigation and response actions.

**Operational purpose**

XDR helps security teams understand threats that may involve multiple parts of an organisation's environment.

For example, suspicious email activity followed by unusual endpoint behaviour and related network activity may be connected into a broader investigation.

**Limitations**

- The quality of detection depends on available data sources and integrations.
- Some solutions work best within a particular vendor ecosystem.
- Licensing and implementation costs may be high.
- Analysts still need to validate alerts and understand the context.
- Incomplete telemetry can leave visibility gaps.
- Centralising data from multiple sources creates privacy and data-governance responsibilities.

### 5. Security Orchestration, Automation and Response (SOAR)

**Definition**

Security Orchestration, Automation and Response (SOAR) helps security teams coordinate security tools and automate repeatable incident-response workflows.

It can use predefined playbooks to perform approved actions when particular events or alerts occur.

**Inputs**

- SIEM alerts.
- EDR and XDR alerts.
- Threat intelligence information.
- Security incident details.
- Information from integrated security tools.

**Outputs**

- Automated or coordinated workflows.
- Incident tickets and notifications.
- Investigation records.
- Approved response actions.
- Workflow and activity reports.

**Operational purpose**

SOAR reduces repetitive manual work by coordinating security tools and automating suitable response tasks.

For example, when a high-priority alert is received, a workflow may create an incident ticket, notify the responsible administrator, and collect related investigation information.

**Limitations**

- Requires carefully designed and tested workflows.
- Incorrect automation can cause operational disruption.
- Integration with other tools may require additional configuration.
- Automated decisions may lack sufficient context.
- Human review is important for high-impact actions.
- Implementation and maintenance may be unnecessary overhead for a small organisation with limited staff.

## Comparison Summary

| Technology | Main inputs | Main outputs | Primary purpose | Important limitation |
|---|---|---|---|---|
| SIEM | Logs and security events from multiple sources | Correlated alerts, dashboards, reports | Centralised monitoring and event analysis | Requires good-quality logs, configuration, storage, and analyst attention |
| IDS | Network or system activity | Detection alerts and event records | Identify potentially suspicious activity | Does not normally block detected activity |
| IPS | Network traffic and configured detection rules | Alerts and configured prevention actions | Detect and help prevent suspicious traffic | Incorrect blocking rules can affect legitimate traffic |
| EDR | Endpoint and operating-system telemetry | Endpoint alerts, investigation information, response actions | Detect and investigate endpoint threats | Requires endpoint coverage and management |
| XDR | Endpoint, network, cloud, email, and other integrated telemetry | Correlated alerts, incident views, response actions | Provide broader detection and investigation across security domains | Integration, licensing, and data coverage can be challenging |
| SOAR | Alerts and information from integrated security tools | Automated workflows, tickets, notifications, response actions | Coordinate and automate repeatable security processes | Poorly designed automation can create additional risks |

## Recommended Technology Combination

### 1. Recommendation

For the small organisation described in Investigation A, I recommend a proportionate combination of:

1. **Centralised log collection with a suitable SIEM or lightweight log-analysis solution.**
2. **Endpoint protection with EDR capabilities for employee workstations and important servers.**
3. **A firewall with suitable network monitoring and, where justified, IDS/IPS capabilities.**
4. **Limited automation for repetitive administrative and alert-management tasks.**

### 2. Why this combination is suitable

**Centralised log collection and SIEM**

The organisation needs visibility into authentication activity, application events, server activity, and network security events.

A suitable central monitoring solution can collect and correlate these events, helping administrators investigate activity across different systems.

**EDR for endpoints**

Employee workstations and servers are important organisational assets. EDR can provide endpoint visibility that network monitoring alone may not provide.

This is particularly useful when investigating suspicious activity on an individual device.

**Firewall and IDS/IPS capabilities**

A firewall provides network access control. IDS/IPS capabilities can add detection and, where configured appropriately, prevention of certain suspicious network activities.

These technologies complement centralised monitoring and endpoint protection.

**Limited automation**

The organisation can begin with straightforward workflows such as creating incident tickets, notifying administrators, and collecting relevant alert information.

More advanced SOAR deployment can be considered when the number of alerts and the workload justify it.

## Selection Considerations

The recommended combination should be evaluated against the organisation's operational requirements.

| Consideration | Organisational requirement | Recommended approach |
|---|---|---|
| Staffing | Limited dedicated security personnel | Select tools that are manageable by the existing IT team and avoid unnecessary platform complexity. |
| Data volume | A relatively small number of systems and event sources | Start with essential logs and expand collection as monitoring needs grow. |
| Privacy | Logs may contain usernames, IP addresses, device details, and other sensitive information | Apply access controls, secure storage, appropriate retention periods, and data minimisation. |
| Cost | Limited implementation and maintenance budget | Prioritise essential monitoring and endpoint protection before adopting multiple advanced platforms. |
| Operational complexity | Small IT environment | Prefer integrated and manageable solutions with clear responsibilities. |
| Incident response | Alerts need timely investigation and follow-up | Establish a basic incident-handling process and clear escalation responsibilities. |
| Scalability | The organisation may expand over time | Choose solutions that can accommodate additional systems and event sources. |

## Centralised Monitoring and Technology Relationships

The technologies work together rather than operating as completely independent solutions.

A simplified relationship is:

```text
Employee Workstations
        |
        v
       EDR
        |
        v
   Security Alerts
        |
        v
+---------------------+
|                     |
|   Central SIEM      |
|                     |
+---------------------+
        ^
        |
        +------ Firewall / IDS / IPS
        |
        +------ Web Application Logs
        |
        +------ Server and Database Logs
        |
        +------ Identity and Authentication Logs
        |
        v
  Security Administrator
        |
        v
 Investigation and Response
        |
        v
 Optional Automation / SOAR
```

In this design:

- EDR provides endpoint-related security information.
- Firewall and IDS/IPS capabilities provide network-related information.
- Application, server, database, and identity systems provide additional events.
- SIEM or another central monitoring solution collects and analyses available events.
- Security administrators review alerts and decide whether further investigation is required.
- SOAR can later coordinate suitable repeatable workflows.


## Risks and Operational Considerations

### 1. False Positives and False Negatives

A false positive occurs when normal activity is incorrectly identified as suspicious.

A false negative occurs when genuinely suspicious activity is not detected.

The organisation should review detection rules, maintain suitable log coverage, and investigate alerts using supporting evidence.

An alert should not automatically be treated as confirmation of a security incident.

### 2. Privacy and Log Protection

Centralised monitoring may collect sensitive information from multiple systems.

The organisation should:

- Collect only information needed for security and operational purposes.
- Restrict access to authorised personnel.
- Protect logs during transmission and storage.
- Define appropriate retention and deletion periods.
- Avoid storing passwords, access tokens, or unnecessary personal information in logs.
- Protect collected records against unauthorised modification or deletion.

### 3. Staffing and Alert Management

Security tools cannot replace human judgement.

Even when detection and automation are available, someone must review alerts, establish context, investigate possible incidents, and decide on suitable responses.

For a small organisation, the monitoring process should be simple enough for the available IT staff to operate consistently.

### 4. Cost and Scalability

The organisation should consider more than initial software licensing.

Other costs may include:

- Storage and processing resources.
- Deployment and integration.
- Maintenance and updates.
- Staff training.
- Monitoring and incident-response responsibilities.

A staged implementation allows the organisation to begin with essential controls and expand when operational needs justify additional capabilities.

## Final Recommendation

The most suitable initial approach for this small organisation is a combination of centralised log collection, a manageable SIEM or log-analysis solution, endpoint protection with EDR capabilities, and appropriate firewall and network monitoring controls.

This combination provides visibility into important organisational assets without immediately introducing the complexity of several overlapping enterprise security platforms.

SOAR-style automation can be introduced gradually for repetitive and well-understood tasks. XDR can be evaluated later if the organisation requires broader integration across endpoint, network, cloud, and email security sources.

The final selection should be based on actual organisational requirements, available staff, event volume, privacy obligations, and total operational cost.

The main lesson is that effective security operations do not depend on purchasing the largest number of security tools. They depend on selecting suitable technologies, configuring them correctly, collecting useful evidence, and ensuring that alerts can be investigated and acted upon.

## Conclusion

SIEM, IDS/IPS, EDR, XDR, and SOAR provide different but complementary security capabilities.

SIEM supports centralised event collection and correlation. IDS identifies suspicious activity, while IPS can also apply configured prevention actions. EDR focuses on endpoint monitoring and response. XDR combines telemetry across multiple security domains. SOAR coordinates and automates suitable security workflows.

For a small organisation, a practical and manageable combination is more appropriate than deploying every technology independently. Effective monitoring requires good-quality event data, suitable access controls, trained personnel, and a clear incident-response process.
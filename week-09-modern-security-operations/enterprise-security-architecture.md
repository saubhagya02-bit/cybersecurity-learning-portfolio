# Enterprise Security Architecture

## Objective

The objective of this investigation is to design a conceptual security architecture for a small organisation. The architecture demonstrates how a public web application, database, employee workstations, and remote access can be protected through coordinated security controls and centralised monitoring.

The design identifies:

- Important organisational assets
- Trust boundaries and network zones
- Potential threats and security risks
- Preventive, detective, and corrective controls
- Security event sources
- Centralised logging and monitoring
- Potential visibility gaps and limitations

## Scenario and scope

This investigation considers a hypothetical small retail organisation that operates an online store and has a small number of employees.

The organisation uses:

- A public-facing web application for customers.
- An application server to process requests.
- A database to store application and business information.
- Employee workstations for daily business activities.
- Remote access for authorised employees and administrators.
- Network security controls to separate internal and external systems.
- Centralised log collection to support security monitoring.

**Scope:** This is a proposed architecture for a hypothetical organisation. It is not a diagram of a real company's infrastructure or evidence that these controls have been deployed.

## Proposed security architecture

The architecture separates public-facing services, internal resources, employee devices, and security monitoring into distinct logical areas.

### Architecture diagram

![Anterprise Security Architecture](screenshots/01-enterprise-security-architecture.png)

**Diagram interpretation:** Solid arrows represent proposed application or access communication paths. Dotted arrows represent proposed security-event forwarding paths. The diagram is conceptual and does not represent observed network traffic.

## Identified assets

| Asset | Purpose | Security importance |
|---|---|---|
| Public web application | Provides online shopping services | Must protect customer interactions and application availability |
| Application server | Processes application requests and business logic | Must prevent unauthorised access and insecure processing |
| Database server | Stores business and application data | Requires confidentiality, integrity, and availability |
| Employee workstations | Support daily organisational activities | May be exposed to phishing, malware, or unauthorised access |
| Remote access gateway | Provides controlled access to internal resources | Must verify remote users and restrict access |
| Identity and access management | Manages user identities and permissions | Helps prevent unauthorised account and resource access |
| Firewall and WAF | Apply network and web traffic security controls | Help reduce unwanted or harmful traffic |
| Central log collector and SIEM | Collect and analyse security events | Support monitoring, detection, and investigation |

## Trust boundaries and network zones

A trust boundary separates systems or environments that have different levels of trust or access requirements.

| Zone / boundary | Description | Security consideration |
|---|---|---|
| Internet boundary | Separates external users from organisational infrastructure | Treat incoming traffic as untrusted |
| Perimeter security boundary | Contains firewall, WAF, and remote access controls | Inspect and restrict incoming connections |
| Public application zone | Contains the web application and application server | Limit access to required services |
| Restricted data zone | Contains the database server | Allow database access only from authorised services and administrators |
| Internal employee network | Contains employee workstations and identity services | Apply authentication, endpoint protection, and least privilege |
| Security monitoring zone | Contains central logging and monitoring components | Restrict access to security records and monitoring tools |

The architecture follows a Zero Trust approach: access should be verified rather than automatically trusted because a user or device is connected to an internal network.

## Potential threats and defensive controls

| Potential threat | Affected assets | Proposed defensive controls |
|---|---|---|
| Unauthorised access | Web application, database, employee accounts | MFA, authentication, RBAC, least privilege |
| Malicious or unexpected web requests | Public web application | WAF, secure application development, application logging |
| Database exposure | Database server | Network segmentation, restricted database permissions, encryption |
| Compromised employee device | Employee workstation and internal resources | Endpoint protection, patching, least privilege |
| Misuse of remote access | Remote access gateway and internal resources | VPN, MFA, access restrictions, remote access logging |
| Network-based attacks | Public-facing infrastructure | Firewall rules, network segmentation, monitoring |
| Privilege misuse | Administrative accounts and critical systems | Privileged access management, access reviews, audit logging |
| Data loss or unauthorised disclosure | Database and business information | Access controls, encryption, backups, data protection policies |


## Preventive, detective, and corrective controls

Security requires multiple layers of protection rather than relying on one control.

| Control category | Purpose | Examples in this architecture |
|---|---|---|
| Preventive | Reduce the likelihood of security incidents | Firewall, WAF, MFA, least privilege, network segmentation, secure configuration |
| Detective | Identify suspicious activity and policy violations | Centralised logging, SIEM, endpoint monitoring, database auditing |
| Corrective | Support recovery and reduce the impact of incidents | Incident response procedures, backups, account restriction, patching, recovery processes |

For example, MFA helps reduce the risk of unauthorised account access. Authentication logs can help identify unusual sign-in activity. If an account is confirmed to be compromised, the organisation can follow its incident response process to restrict access and recover securely.

## Centralised logging and security monitoring

Centralised monitoring belongs in a dedicated security monitoring zone with restricted administrative access.

Relevant systems should forward security events to a central log collector. The collected events can then be normalised, correlated, and analysed by a SIEM platform.

### Proposed event sources

| Event source | Example information to collect | Monitoring purpose |
|---|---|---|
| Firewall | Allowed and blocked network connections | Identify unexpected network activity |
| WAF | Web requests and security rule matches | Identify potentially suspicious web activity |
| Web application | Application errors, user actions, and access outcomes | Investigate application behaviour |
| Application server | Service events, errors, and authentication-related events | Identify unexpected application activity |
| Database server | Authentication, access, and audit events | Monitor access to sensitive information |
| VPN gateway | Remote sign-ins and connection outcomes | Review remote access activity |
| Identity service | Successful and failed authentication, permission changes | Identify unusual identity activity |
| Employee workstations | Endpoint security events and system activity | Identify possible endpoint-related risks |

### Centralised monitoring process

1. Systems generate events during normal operations and security-relevant activities.
2. Relevant event sources forward logs to the central log collector.
3. Logs are transported securely and access to the collection system is restricted.
4. Events are normalised to make information from different sources easier to compare.
5. The SIEM analyses and correlates events to identify patterns that may require investigation.
6. Security personnel review alerts and gather additional evidence.
7. Confirmed incidents are handled according to the organisation's incident response procedures.

Centralised monitoring does not automatically prove that an incident has occurred. An alert is an indication that activity requires review.

### Log protection considerations

- Use secure log transport, such as TLS-protected connections where supported.
- Authenticate systems that are permitted to send logs.
- Restrict access to collected security information.
- Protect logs against unauthorised modification or deletion.
- Use consistent timestamps and time synchronisation.
- Define retention periods according to organisational and legal requirements.
- Avoid collecting unnecessary personal or sensitive information.

## Potential visibility gaps

Even with centralised monitoring, some activities may remain difficult to observe.

| Visibility gap | Why it matters | Possible improvement |
|---|---|---|
| Missing application logs | Some user actions or application errors may not be recorded | Configure appropriate application audit logging |
| Limited endpoint monitoring | Workstation activity may not be fully visible | Use endpoint security monitoring |
| Unmonitored database activity | Database access may not be sufficiently recorded | Enable suitable database audit logs |
| Encrypted network traffic | Network monitoring may not reveal the contents of encrypted communication | Use endpoint and application-level telemetry where appropriate |
| Incomplete remote access logs | Remote connections may not be fully traceable | Centralise VPN and identity logs |
| Incorrect timestamps | Events from different systems may be difficult to correlate | Configure consistent time synchronisation |
| Log collection failures | Important events may never reach the monitoring platform | Monitor log-source health and collection status |
| Excessive or poorly managed logging | Important events may be difficult to identify, and sensitive information may be retained unnecessarily | Apply filtering, access restrictions, and retention policies |

A missing event does not establish that an activity did not occur. It may indicate that the relevant system did not generate the event, the event was not collected, or the available retention period was insufficient.

## Zero Trust considerations

The proposed architecture applies the following Zero Trust principles:

- **Verify explicitly:** Authenticate users and devices before granting access.
- **Use least privilege:** Give users only the permissions required for their responsibilities.
- **Assume breach:** Do not automatically trust internal network traffic.
- **Monitor access:** Record and review relevant authentication and resource-access activities.
- **Protect privileged accounts:** Apply stronger controls to administrative access.

For example, an employee should not receive unrestricted database access simply because they are connected to the internal network. Access should be based on identity, role, and the resources required for their work.

## Architecture limitations and assumptions

This design is a simplified conceptual model. The following points would require further investigation before implementation:

- The organisation's actual number of users and devices is unknown.
- The web application hosting environment has not been specified.
- The exact network topology and IP addressing plan have not been defined.
- The organisation's regulatory and data protection requirements have not been assessed.
- The proposed SIEM and endpoint security products have not been selected.
- Staffing, monitoring responsibilities, and incident response arrangements require confirmation.
- The architecture does not demonstrate that any control has been configured or tested.

The design should be adapted to the organisation's size, budget, operational requirements, and security risks.

## Conclusion

This investigation demonstrates how a small organisation can organise its public application, database, employee workstations, and remote access into separate security zones.

The proposed architecture uses layered defensive controls, including firewalls, a WAF, MFA, least-privilege access, network segmentation, endpoint protection, and centralised logging.

Centralised monitoring provides a way to collect and correlate security events from different systems. However, its effectiveness depends on the quality, completeness, and protection of the collected logs.

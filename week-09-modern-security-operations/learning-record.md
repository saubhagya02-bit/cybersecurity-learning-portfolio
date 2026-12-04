# Week 9 — Learning Record: Modern Cybersecurity and Security Operations

## Learning Objective

The objective of Week 9 was to understand how organisations protect their infrastructure, applications, identities, networks and data through coordinated security operations.

This week's learning focused on connecting previously studied cybersecurity concepts, Linux administration, network analysis and web application security with modern enterprise security practices.

The main learning resource was **Microsoft Security 101**, covering security fundamentals, identity and access management, network security, security operations, application security, infrastructure security and data protection.

---

## Concepts Studied

### 1. Cybersecurity Fundamentals

Cybersecurity is the practice of protecting computer systems, networks, devices and information from unauthorised access, damage, theft and other digital threats.

I reviewed the CIA triad:

- **Confidentiality:** Ensuring information is accessible only to authorised individuals.
- **Integrity:** Protecting information from unauthorised modification or destruction.
- **Availability:** Ensuring systems and information remain accessible when required.

I also studied three additional security concepts:

- **Authenticity:** Ensuring that information, communications and entities are genuine.
- **Non-repudiation:** Providing evidence that a particular action or transaction occurred.
- **Privacy:** Protecting personal and sensitive information from inappropriate access or disclosure.

These principles help organisations establish the security requirements for their systems and information.

### 2. Cybersecurity Threats and Risk Management

I studied common cybersecurity threats, including:

- Phishing and social engineering.
- Malware and ransomware.
- Denial-of-Service (DoS) and Distributed Denial-of-Service (DDoS).
- SQL injection.
- Cross-Site Scripting (XSS).
- Credential-based attacks.
- Zero-day vulnerabilities.

Important risk management terminology:

| Term | Explanation |
|---|---|
| Asset | Something valuable that an organisation needs to protect |
| Threat agent | An individual, group or system capable of causing harm |
| Threat | A potential event or action that could cause harm |
| Vulnerability | A weakness in a system, application or process |
| Risk | The potential for harm when a threat exploits a vulnerability |
| Exposure | A condition in which an asset is susceptible to potential threats |
| Security control | A safeguard used to prevent, detect or reduce security risks |

I learned that identifying a vulnerability does not automatically mean that an incident has occurred. Risk assessment requires considering the likelihood and potential impact of a threat.

### 3. Security Controls

Security controls are safeguards used to protect organisational systems and information.

I studied the following categories:

| Control Category | Purpose | Examples |
|---|---|---|
| Administrative | Establish security policies and procedures | Security policies, employee training |
| Technical | Enforce security through technology | Firewalls, encryption, access controls |
| Physical | Protect physical assets and facilities | Locks, security cameras |
| Operational | Maintain secure day-to-day activities | Backups, logging, change management |
| Legal and Regulatory | Support compliance obligations | Data protection requirements and industry standards |

I also reviewed three control functions:

- **Preventive controls:** Attempt to stop security problems before they occur.
- **Detective controls:** Identify suspicious activities or security events.
- **Corrective controls:** Help address problems and restore normal operations.

An effective security strategy uses multiple types of controls rather than depending on a single security mechanism.

### 4. Identity and Access Management (IAM)

Identity and Access Management is concerned with managing digital identities and controlling access to organisational resources.

I studied the following concepts:

- **Authentication:** Verifying the identity of a user or system.
- **Authorisation:** Determining which resources and actions an authenticated identity is permitted to access.
- **Least privilege:** Granting only the minimum permissions required to perform a task.
- **Segregation of duties:** Dividing critical responsibilities between individuals to reduce the risk of errors and misuse.

I also explored identity security capabilities:

| Capability | Purpose |
|---|---|
| Multi-Factor Authentication (MFA) | Requires multiple forms of identity verification |
| Single Sign-On (SSO) | Allows access to multiple services using one authentication session |
| Role-Based Access Control (RBAC) | Assigns permissions according to user roles |
| Adaptive Authentication | Adjusts authentication requirements according to risk and context |
| Privileged Access Management (PAM) | Protects accounts with elevated permissions |
| Identity Governance and Administration (IGA) | Manages identity and access throughout the user lifecycle |

These concepts are important for protecting organisational accounts, applications and sensitive resources.

### 5. Zero Trust Security

Zero Trust is a security approach based on the principle that no user, device or application should automatically be trusted.

I learned that traditional perimeter-based security is less sufficient in modern environments because employees may access applications and data from remote locations, cloud services and different devices.

Important Zero Trust principles include:

- Verify identities before granting access.
- Apply least-privilege permissions.
- Consider device security and access context.
- Restrict access to sensitive resources.
- Continuously evaluate access and security conditions.

I also studied network segmentation as a way to separate systems and restrict unnecessary communication between network segments.

### 6. Network Security

I revisited networking concepts and studied how they support enterprise security.

Topics included:

- IPv4 and IPv6 addressing.
- The seven layers of the OSI model.
- TCP and UDP communication.
- Network port numbers.
- Encryption at rest and encryption in transit.
- Network segmentation.
- End-to-end encryption.

I also explored defensive network technologies:

| Technology | Purpose |
|---|---|
| Traditional Firewall | Filters network traffic according to security rules |
| Web Application Firewall (WAF) | Inspects HTTP traffic to protect web applications |
| VPN | Provides encrypted remote network connectivity |
| CDN | Improves content delivery and can help with traffic distribution and availability |
| Load Balancer | Distributes traffic across multiple servers |
| Bastion Host | Provides a controlled administrative access point |
| DDoS Protection | Helps identify and mitigate denial-of-service traffic |

I understood that network security and identity security work together. Network boundaries alone are not sufficient to establish trust.

### 7. Security Operations and SOC

Security Operations is responsible for monitoring, detecting, investigating and responding to cybersecurity threats and incidents.

I studied the responsibilities of a Security Operations Centre (SOC), including:

- Monitoring security events.
- Identifying suspicious activities.
- Investigating alerts.
- Supporting incident response.
- Managing security risks.
- Communicating and escalating incidents.

I also learned about different security operations functions:

| Function | Responsibility |
|---|---|
| SOC Team | Monitors and investigates security events |
| Incident Response Team | Coordinates investigation and incident handling |
| Threat Hunting Team | Proactively searches for suspicious or hidden activity |
| Red Team | Evaluates security through authorised adversarial simulations |
| Blue Team | Focuses on defensive monitoring and protection |
| MSSP | Provides managed security services to organisations |

Security operations differ from traditional IT operations. IT operations primarily focus on maintaining system functionality and availability, while security operations focus on identifying, investigating and reducing security risks.

### 8. Security Logging and Centralised Monitoring

I studied the importance of collecting logs from different systems and applications.

Potential log sources include:

- Servers and operating systems.
- Firewalls and network devices.
- Applications and databases.
- Authentication systems.
- Endpoint security tools.

Important logging considerations include:

- Correct timestamps and time synchronisation.
- Identifying the source of each event.
- Recording relevant user identities and event outcomes.
- Securely transporting logs.
- Controlling access to collected logs.
- Defining suitable retention periods.
- Protecting logs from unauthorised modification.

Centralised log collection allows security teams to analyse events from multiple sources and investigate activity across an organisation.

I also studied the purpose of SIEM platforms, which collect, aggregate, correlate and analyse security event information.

### 9. Application Security

I connected the application-security concepts studied in Weeks 5–8 with the Microsoft Security 101 material.

I reviewed the importance of:

- Secure application architecture.
- Input validation and secure query handling.
- Authentication and authorisation.
- Secure session management.
- Secure error handling and logging.
- Dependency security.
- Security testing throughout the software development lifecycle.

I also studied common application security tools and approaches:

| Technology | Purpose |
|---|---|
| SAST | Analyses application source code for security weaknesses |
| DAST | Tests running applications for vulnerabilities |
| IAST | Analyses application behaviour during runtime |
| RASP | Monitors and protects applications during execution |
| WAF | Filters potentially malicious web traffic |
| Dependency Scanning | Identifies vulnerabilities in third-party components |

This reinforced the importance of integrating security throughout the software development lifecycle rather than treating security as a final testing activity.

### 10. Infrastructure Security

Infrastructure security focuses on protecting the underlying systems and services that support applications.

I studied:

- Security hygiene and maintaining secure configurations.
- Security posture management.
- Regular software and firmware patching.
- Vulnerability management.
- Container security.
- Cloud Security Posture Management (CSPM).
- Cloud-Native Application Protection Platforms (CNAPP).

I learned that vulnerability management involves several stages:

1. Identification.
2. Assessment.
3. Prioritisation.
4. Mitigation.
5. Verification.
6. Continuous monitoring.

I also explored container security considerations, including image security, runtime isolation, network controls, access permissions, logging and secrets management.

### 11. Data Security

Data security focuses on protecting information from unauthorised access, disclosure, modification and destruction.

I studied the following concepts:

- **Data classification:** Categorising information according to its sensitivity and importance.
- **Data lifecycle management:** Managing information from creation and storage through processing, archival and disposal.
- **Data Loss Prevention (DLP):** Detecting and preventing inappropriate disclosure or transfer of sensitive information.
- **Encryption:** Protecting stored and transmitted information.
- **Access controls:** Restricting access to information according to permissions and responsibilities.

I understood that different types of organisational data require different levels of protection and retention.

---

## Key Learning Outcomes

Through Microsoft Security 101, I developed a broader understanding of modern cybersecurity and defensive operations.

The main learning outcomes were:

1. Understanding how security principles and risk management guide organisational protection.
2. Distinguishing threats, vulnerabilities, assets, exposure and security risks.
3. Understanding different categories and functions of security controls.
4. Explaining authentication, authorisation and least privilege.
5. Understanding Zero Trust and identity-centred security.
6. Recognising the importance of network segmentation and encryption.
7. Understanding SOC responsibilities and security monitoring.
8. Explaining the purpose of centralised logging and SIEM platforms.
9. Recognising application and infrastructure security practices.
10. Understanding data classification, lifecycle management and protection.

---

## Connection to Previous Weeks

The concepts studied in Week 9 build upon my earlier practical learning.

| Previous Week | Connection to Week 9 |
|---|---|
| Week 1 — Security Foundations | Risk management, security principles and controls |
| Week 2 — Wireshark | Network traffic visibility and security monitoring |
| Week 3 — Linux Foundations | Operating system logs, users and permissions |
| Week 4 — Network Discovery | Network architecture, services and defensive controls |
| Week 5 — HTTP Investigation | Application requests, responses and security logging |
| Week 6 — Vulnerability Mechanisms | Application security risks and remediation |
| Week 7 — Burp Suite | HTTP request inspection and application security testing |
| Week 8 — Professional Security Review | Security assessment, evidence evaluation and recommendations |

This connection helped me understand how previously studied technical skills contribute to a broader organisational security strategy.

---

## Technical Reflection

Before studying modern security operations, I mainly focused on understanding individual security concepts and investigating technical behaviour within small lab environments.

Microsoft Security 101 helped me understand how these concepts fit together in an organisation.

One important lesson was that cybersecurity requires more than preventive controls. Firewalls, authentication mechanisms, encryption and secure configurations help reduce risks, but organisations also need monitoring, logging and incident response capabilities.

I also gained a better understanding of identity-centred security. Remote work and cloud environments make traditional network boundaries less reliable as the only method of protection. Identity verification, least privilege, device security and contextual access decisions are important parts of a modern Zero Trust approach.

The security operations material helped me understand why centralised logging is important. Individual logs provide information about specific systems, while collecting events from multiple sources can provide a broader view of organisational activity.

I also recognised that security alerts require investigation. An unusual event does not automatically prove that a system has been compromised. Analysts need to examine timestamps, event sources, user activity, system context and additional evidence before reaching a conclusion.

As a Software Engineering undergraduate, I found the application security and secure development topics particularly relevant. Security needs to be considered during application design, implementation, testing, deployment and maintenance.

Overall, this week's learning expanded my understanding from individual security tools and vulnerabilities to coordinated defensive security operations.

---

## Conclusion

Week 9 developed my understanding of modern cybersecurity and security operations through Microsoft Security 101.

I studied how organisations protect identities, networks, applications, infrastructure and data using multiple defensive controls and coordinated security processes.

The learning provided a foundation for the upcoming practical work involving security event collection, SIEM platforms, detection engineering and incident investigation.

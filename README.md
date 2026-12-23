# 🛡️ Cybersecurity Learning Portfolio

\<p align="center">   \<strong>Learn • Practise • Investigate • Explain • Document\</strong> \</p>

\<p align="center">   A hands-on cybersecurity learning journey covering security foundations, networking, Linux, web application security, vulnerability investigation, defensive security, and security operations. \</p>

---

## 👋 About This Portfolio

Welcome to my Cybersecurity Learning Portfolio!

I am a Software Engineering undergraduate at the University of Kelaniya, developing my cybersecurity knowledge through structured learning, practical exercises, controlled investigations, and independent projects.

This repository documents my learning journey across cybersecurity concepts, network analysis, Linux system administration, web application security, vulnerability mechanisms, defensive security practices, and security operations.

My approach is based on understanding how security concepts apply to real systems, practising in controlled and authorised environments, analysing technical evidence, and documenting findings clearly.

**This is an evolving learning portfolio.** It brings together my work across the 12-week cybersecurity learning programme. I will continue improving existing documentation, refining practical implementations, and adding new investigations and projects as I develop my skills.

All practical security testing is conducted within my own lab environments or explicitly authorised training platforms.

---

## 🎯 Learning Objectives

- Understand fundamental cybersecurity concepts and security principles.
- Identify assets, threats, vulnerabilities, risks, and appropriate security controls.
- Develop practical knowledge of networking protocols and communication.
- Capture and analyse network traffic using Wireshark.
- Use Linux commands to inspect systems, users, processes, and permissions.
- Perform basic network discovery in authorised lab environments.
- Understand HTTP communication and web application architecture.
- Investigate common web application vulnerability mechanisms.
- Use Burp Suite to inspect and analyse HTTP requests and responses.
- Evaluate security observations and recommend appropriate mitigations.
- Understand defensive security monitoring and security operations.
- Develop Python-based security automation and event analysis skills.
- Build reproducible security experiments and evaluate their results.
- Communicate technical findings through structured reports and documentation.

---

## 📚 Learning Roadmap

### Phase 1 — Cybersecurity Foundations (Weeks 1–4)

| Week   | Learning Area                        | Practical Work                                                                                |
| ------ | ------------------------------------ | --------------------------------------------------------------------------------------------- |
| Week 1 | Security Foundations                 | Student Portal risk analysis, CIA triad, security controls, architecture, and threat analysis |
| Week 2 | Networking & Wireshark               | Networking fundamentals and ICMP, DNS, TCP, and TLS traffic observations                      |
| Week 3 | Linux Foundations                    | Linux command journal, file permissions, and system observations                              |
| Week 4 | Network Discovery & Traffic Analysis | Basic Nmap scanning, Wireshark packet investigation, and network traffic analysis report      |

### Phase 2 — Web Application Security (Weeks 5–8)

| Week   | Learning Area                        | Practical Work                                                                                                                                      |
| ------ | ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Week 5 | HTTP & Web Application Investigation | Web architecture, HTTP request/response analysis, browser DevTools, and application behaviour investigation                                         |
| Week 6 | Vulnerability Mechanisms             | SQL injection, XSS, broken access control, IDOR, and security case studies using training labs                                                      |
| Week 7 | Burp Suite & Request Analysis        | Proxy configuration, HTTP history, request inspection, Repeater, and controlled request comparison                                                  |
| Week 8 | Professional Security Review         | Application scope, architecture analysis, normal behaviour, controlled security investigation, evidence evaluation, and remediation recommendations |

### Phase 3 — Defensive Security & Security Operations (Weeks 9–11)

This phase develops knowledge of defensive security practices, security monitoring, investigation, and related technologies.

| Week        | Learning Area                        | Focus                                                                                                          |
| ----------- | ------------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| Week 9      | Modern Security Operations           | Enterprise security architecture, security event analysis, defensive technology comparison, and reflection     |
| Weeks 10–11 | Advanced Defensive Security Learning | Further security concepts, practical investigations, and preparation for an independent cybersecurity capstone |

### Phase 4 — Independent Cybersecurity Capstone (Week 12)

| Week    | Project                                  | Description                                                                                                                                                                                                                      |
| ------- | ---------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Week 12 | Mini SOC and Threat Detection Laboratory | A Python-based educational prototype that processes synthetic security events, validates records, detects selected suspicious activity patterns, generates alerts, creates incident timelines, and evaluates detection scenarios |

The capstone brings together concepts from the earlier weeks through a reproducible defensive security project.

---

## 🚀 Featured Project — Mini SOC and Threat Detection Laboratory

**Week 12 Independent Cybersecurity Capstone**

The Mini SOC and Threat Detection Laboratory is a lightweight Python project that demonstrates how a basic security monitoring workflow can analyse event records and identify activity requiring further investigation.

### Project objectives

- Process structured security event records from CSV datasets.
- Validate event data before analysis.
- Detect selected authentication and privilege-related activity patterns.
- Generate structured security alerts.
- Create incident timelines to support investigation.
- Evaluate detection behaviour using controlled test scenarios.

### Detection use cases

| Use Case | Detection Objective                                                            |
| -------- | ------------------------------------------------------------------------------ |
| UC-01    | Identify repeated authentication failures within a defined time window         |
| UC-02    | Identify a successful login following repeated authentication failures         |
| UC-03    | Identify a successful privilege change from `standard_user` to `administrator` |

### Technologies

- Python
- CSV-based synthetic event datasets
- Python standard library
- `unittest` automated testing
- Ubuntu Linux
- Git and GitHub

The project uses synthetic data and is intended for educational demonstration. It is not a production SIEM or a complete Security Operations Center platform.

See [`week-12-mini-soc-capstone/`](week-12-mini-soc-capstone/) for the project documentation, implementation, datasets, tests, and reports.

---

## 🗂️ Repository Structure

```text
cybersecurity-learning-portfolio/
│
├── README.md
│
├── week-01-security-foundations/
├── week-02-networking-wireshark/
├── week-03-linux-foundations/
├── week-04-network-discovery-traffic-analysis/
│
├── week-05-http-web-application-investigation/
├── week-06-vulnerability-mechanisms/
├── week-07-burp-request-analysis/
├── week-08-professional-security-review/
│
├── week-09-modern-security-operations/
├── week-10-siem-threat-detection
├── week-11-incident-investigation-ai-security
│
└── week-12-mini-soc-capstone/
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    ├── docs/
    ├── src/
    ├── datasets/
    ├── tests/
    ├── evidence/
    ├── reports/
    └── screenshots/
```

Each weekly folder contains its relevant learning records, practical exercises, investigations, reports, and supporting evidence where applicable.

---

## 🧰 Tools and Technologies

| Area                            | Tools and Concepts                                                   |
| ------------------------------- | -------------------------------------------------------------------- |
| Security Fundamentals           | CIA Triad, risk assessment, security controls, threat modelling      |
| Networking                      | TCP/IP, DNS, HTTP/HTTPS, ports, TCP handshake                        |
| Network Analysis                | Wireshark, Nmap, packet analysis                                     |
| Operating Systems               | Linux, Ubuntu, Windows                                               |
| Virtualisation                  | Oracle VirtualBox                                                    |
| System Observation              | Linux commands, processes, listening ports, file permissions         |
| Web Application Security        | OWASP, SQL injection, XSS, IDOR, access control                      |
| HTTP Investigation              | Browser DevTools, HTTP requests and responses                        |
| Security Testing                | Burp Suite Proxy, HTTP history, Repeater                             |
| Training Platforms              | PortSwigger Web Security Academy                                     |
| Defensive Security              | Security event analysis, monitoring concepts, incident investigation |
| Security Automation             | Python, CSV processing, event validation, detection rules            |
| Testing                         | Python `unittest`, test scenarios, boundary-condition testing        |
| Documentation & Version Control | Markdown, Git, GitHub                                                |

---

## 🔍 Key Learning Outcomes

### Security Foundations and Networking

- Explain confidentiality, integrity, and availability.
- Distinguish assets, threats, vulnerabilities, and risks.
- Understand authentication, authorisation, and security controls.
- Observe ICMP, DNS, TCP, and TLS traffic using Wireshark.
- Understand the TCP three-way handshake.
- Perform basic network discovery in an authorised virtual lab.

### Linux and System Administration

- Inspect Linux users, network configuration, processes, and listening sockets.
- Understand Linux file permissions and access restrictions.
- Use command-line tools for basic system observation.
- Compare network discovery results with local listening-port information.

### Web Application Security

- Understand HTTP requests, responses, status codes, and headers.
- Explore web application architecture and browser-to-server communication.
- Investigate common vulnerability mechanisms such as SQL injection, XSS, and broken access control.
- Use Burp Suite to inspect and compare HTTP requests and responses.
- Evaluate observations and identify appropriate security improvements.

### Defensive Security and Security Operations

- Understand the purpose of security monitoring and event analysis.
- Examine security event records and identify activity requiring investigation.
- Understand how detection rules can identify selected event patterns.
- Generate alerts and construct incident timelines.
- Test detection logic using normal, suspicious, and boundary-condition scenarios.
- Evaluate implementation results and document limitations.

### Security Development and Documentation

- Build a small Python-based security analysis application.
- Organise code into reusable modules.
- Write automated tests for application components.
- Document implementation decisions, test results, and recommendations.
- Maintain a structured technical portfolio using Git and GitHub.

---

## 🧪 Learning Methodology

My learning process follows five stages:

1. **Learn** — Understand the relevant security concepts and technologies.
2. **Practise** — Apply the concepts in a controlled laboratory environment.
3. **Investigate** — Observe system behaviour, inspect evidence, and analyse results.
4. **Explain** — Interpret findings and understand their security implications.
5. **Document** — Record procedures, results, limitations, and lessons learned.

This methodology helps connect theoretical knowledge with practical cybersecurity skills.

---

## 📈 Progress and Future Improvements

This portfolio represents my ongoing development in cybersecurity.

Future improvements may include:

- Expanding the Mini SOC project with additional detection scenarios.
- Exploring structured security log formats and real-world defensive monitoring concepts.
- Improving automated testing and detection evaluation.
- Exploring security dashboards and visual reporting.
- Developing secure coding and DevSecOps knowledge.
- Adding further practical projects and investigations.
- Improving existing reports and documentation as my understanding grows.

My goal is to build a structured record of my learning and demonstrate my ability to understand security concepts, investigate technical behaviour, evaluate evidence, develop practical solutions, and communicate findings professionally.

---

## 🔐 Ethical Scope

All practical activities in this portfolio are intended for educational and defensive security purposes.

- Testing is limited to systems I own or environments where I have explicit authorisation.
- Training-platform exercises are conducted within their permitted scope.
- Synthetic datasets are used in the Mini SOC capstone.
- Sensitive information, credentials, and private data should not be published.
- Security observations are interpreted carefully rather than automatically treated as proof of malicious activity.

---

## 🤝 Connect

- **LinkedIn:** [Ushani Saubhagya](https://www.linkedin.com/in/ushani-saubhagya-5216992a4)

---

\<p align="center">
&#x20; \<strong>Learning cybersecurity one concept, one lab, and one investigation at a time. 🚀\</strong>
\</p>

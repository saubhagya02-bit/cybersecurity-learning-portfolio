# Week 11 – Incident Investigation and Emerging AI Security

## Overview

Week 11 focuses on evidence-led incident investigation, incident response, and emerging security risks in AI-enabled applications.

This work builds on the security monitoring and detection concepts explored in Week 10. It applies structured investigation methods to synthetic security incidents and examines security considerations for a hypothetical AI-enabled university application.

## Professional Objective

Develop practical incident investigation skills and understand emerging security risks in AI-enabled applications.

## Part A – Incident Investigation and Response

Two simulated security incidents were investigated using synthetic CSV evidence.

### Incident 1 – Repeated Authentication Failures

The first investigation examines repeated failed login attempts involving a simulated user account.

Activities included:

- Defining the investigation scope and initial alert.
- Examining synthetic authentication evidence.
- Reconstructing events in chronological order.
- Separating confirmed observations from hypotheses.
- Considering alternative explanations.
- Reviewing possible MITRE ATT&CK relevance.
- Assessing potential impact and proposing response actions.

### Incident 2 – Unexpected Privilege Change

The second investigation examines a simulated account privilege change from a standard user role to an administrator role.

Activities included:

- Reviewing the synthetic role-change evidence.
- Reconstructing the event timeline.
- Examining administrative access and approval evidence.
- Identifying missing information.
- Considering legitimate and potentially suspicious explanations.
- Proposing proportionate investigation and response measures.

### Incident Investigation Principles

Both investigations emphasise:

- Evidence preservation.
- Accurate timestamps and chronological timelines.
- Clear separation of facts and hypotheses.
- Consideration of alternative explanations.
- Proportionate containment and recovery recommendations.
- Documentation of evidence gaps and limitations.

The incidents are simulated learning scenarios. They do not represent confirmed real-world security breaches.

## Part B – AI and Emerging Security Threats

A hypothetical AI-enabled University Assistant was selected for security analysis.

The investigation considers:

- Prompt injection.
- Sensitive information disclosure.
- Weak application access controls.
- Trust boundaries between users, application services, AI components and university data.
- Security monitoring and audit requirements.
- AI-assisted security operations.
- Reliability and limitations of AI-generated security assessments.

An architecture diagram was prepared to illustrate the main application components and trust boundaries.

No live AI service, paid API or model training was required.

## Part C – Capstone Preparation

A preliminary Week 12 capstone proposal was prepared.

**Proposed project:** Mini SOC and Threat Detection Laboratory

The proposal builds on the lightweight Python and CSV log-analysis work from Week 10.

Proposed detection scenarios include:

1. Repeated authentication failures.
2. Successful login following repeated failures.
3. Unexpected account privilege changes.

The proposal includes the problem statement, objectives, proposed tools, available data, methodology, evaluation plan, expected deliverables and scope limitations.

The proposal is preliminary and remains subject to mentor review.

## Tools and Technologies

- Ubuntu Linux virtual machine.
- Python 3.
- CSV-based synthetic security event datasets.
- Linux terminal.
- Nano text editor.
- Git and GitHub.
- PlantUML for architecture documentation.
- MITRE ATT&CK knowledge base.
- NIST incident response guidance.
- OWASP GenAI Security Project resources.

## Repository Structure

```text
week-11-incident-investigation-ai-security/
├── README.md
├── learning-record.md
├── part-a-incident-investigation/
│   ├── incident-case-study-01-authentication.md
│   ├── incident-01-evidence.csv
│   ├── incident-01-evidence-notes.md
│   ├── incident-01-timeline.md
│   ├── incident-01-response-plan.md
│   ├── incident-case-study-02-privilege-change.md
│   ├── incident-02-evidence.csv
│   ├── incident-02-timeline.md
│   └── incident-response-comparison.md
├── part-b-ai-security/
│   └── ai-security-threat-analysis.md
├── part-c-capstone-preparation/
│   └── capstone-proposal.md
└── screenshots/
    ├── 01-week11-environment.png
    ├── 02-incident-01-evidence.png
    ├── 03-incident-02-evidence.png
    ├── 04-ai-threat-model.png
```

## Learning Outcomes

Through this week's activities, I developed a better understanding of:

- How to investigate security alerts using structured evidence.
- How to reconstruct incidents using chronological timelines.
- Why evidence must be preserved and interpreted carefully.
- How to distinguish confirmed facts from assumptions.
- How to consider alternative explanations before reaching conclusions.
- How AI-enabled applications introduce additional security risks.
- Why access controls, monitoring and trust boundaries are important in AI systems.
- How to prepare a realistic cybersecurity capstone proposal.

## Important Scope and Safety Note

All practical incident evidence used in this portfolio is synthetic and intended for educational purposes.

The investigations were documentation-based exercises. No real user accounts, production systems or third-party networks were targeted or modified.

This portfolio documents learning activities and preliminary analysis. It does not claim to demonstrate a full enterprise incident response operation or production AI security assessment.

## References

- [MITRE ATT&CK](https://attack.mitre.org/)
- [NIST SP 800-61 Rev. 3 – Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [OWASP GenAI Security Project](https://genai.owasp.org/)
- [Microsoft Security](https://www.microsoft.com/en-us/security)

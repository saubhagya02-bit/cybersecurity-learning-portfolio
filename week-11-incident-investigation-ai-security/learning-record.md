# Week 11 – Learning Record

## Introduction

Week 11 focused on incident investigation, incident response and emerging security threats in AI-enabled applications.

The main objective was to develop evidence-led investigation skills, understand how security incidents are analysed and explore security risks associated with AI applications.

The practical work used synthetic datasets and a hypothetical AI university assistant.

## Part A – Incident Investigation and Response

### Incident 1 – Authentication Activity

I investigated a synthetic authentication dataset containing:

- Five failed login attempts.
- One successful login.
- One successful profile access event.

The investigation involved examining the evidence, constructing a chronological timeline and identifying possible explanations.

I learned that repeated authentication failures followed by a successful login deserve investigation, but do not independently prove account compromise.

### Incident 2 – Privilege-Change Activity

I investigated a synthetic audit dataset involving a role change from `standard_user` to `administrator`.

The evidence included an administrator login, a successful role change, subsequent administrative activity and an approval-check event with the result `not_found`.

I learned that missing approval evidence is an investigation gap rather than proof of unauthorised activity.

### Incident Response Lessons

Through both investigations, I developed an understanding of:

- Initial incident triage.
- Evidence preservation.
- Chronological timeline reconstruction.
- Indicators of compromise.
- Confirmed facts versus hypotheses.
- Alternative explanations.
- Potential impact assessment.
- Containment, eradication and recovery recommendations.
- Post-incident improvements.

I also learned that incident response actions should be proportionate to the available evidence.

## Part B – AI and Emerging Security Threats

I examined a hypothetical AI University Assistant.

The analysis covered:

### Prompt Injection

I learned that untrusted input can attempt to manipulate an AI system's behaviour.

### Sensitive Information Disclosure

I examined how inappropriate retrieval or handling of private information could expose sensitive student records.

### AI Application Access Controls

I learned that authentication and authorisation must be enforced by trusted application components rather than relying on the AI model.

### Security Monitoring

I identified useful monitoring events, including authentication failures, authorisation failures, unusual data retrieval and administrative configuration changes.

### AI Reliability

I learned that AI-generated security assessments may contain inaccurate or unsupported conclusions.

Important security decisions should therefore be verified against original evidence and reviewed by a human analyst.

## Part C – Capstone Preparation

I prepared a proposal titled:

**Mini SOC and Threat Detection Laboratory**

The proposed project will reuse knowledge gained from Week 10 and Week 11.

Its planned features include:

- Python-based security event analysis.
- Synthetic security datasets.
- Repeated authentication failure detection.
- Successful login following repeated failures detection.
- Unexpected privilege-change detection.
- Evidence-based investigation reports.
- Evaluation using labelled test scenarios.

The proposal is intended for mentor review before implementation.

## Technical Skills Developed

During Week 11, I practised:

- Creating and organising Linux directories.
- Editing Markdown and CSV files using Nano.
- Examining structured event records.
- Reconstructing chronological timelines.
- Documenting investigation findings.
- Designing a security architecture using PlantUML.
- Preparing a cybersecurity project proposal.
- Maintaining a structured GitHub portfolio.

## Challenges and Limitations

One practical challenge was that Gedit was not available in my Ubuntu virtual machine.

I used Nano as an alternative text editor.

Another challenge was distinguishing an unusual event from confirmed malicious activity.

The synthetic datasets also had limited context. They did not include complete identity-provider records, device information, session details or independently verified approval records.

These limitations prevented me from making definitive conclusions about compromise.

## Key Lessons Learned

1. Security investigations should be based on evidence.
2. Event timelines help reconstruct activity.
3. Missing evidence should be documented.
4. Alternative explanations must be considered.
5. Privileged account changes require appropriate monitoring and accountability.
6. AI applications require security controls beyond prompt instructions.
7. AI-generated conclusions should be independently verified.
8. Clear documentation improves investigation reproducibility.

## Overall Reflection

Week 11 helped me connect security monitoring with incident investigation and emerging AI security concerns.

The two incident investigations demonstrated the importance of analysing events in context instead of immediately assuming malicious activity.

The AI security assessment also showed that AI-enabled applications require strong authentication, authorisation, information protection and monitoring controls.

Preparing the Week 12 proposal helped me identify how previous practical work can be combined into a larger cybersecurity project.

Overall, this week improved my understanding of evidence-based security analysis, incident response and secure AI application design.
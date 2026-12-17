# AI University Assistant – Security Threat Analysis

## Introduction

This document examines security risks in a hypothetical AI-enabled university assistant.

The application allows students to ask questions about courses, examinations, academic policies and other university information.

The assessment focuses on prompt injection, sensitive information disclosure, access control, monitoring and the reliability of AI-generated security assessments.

No live AI service or university system is used.

## Application Overview

### Main Components

The hypothetical application contains:

1. Student web interface.
2. Backend application server.
3. Authentication and authorisation service.
4. AI processing component.
5. University information database.
6. Document retrieval component.
7. Security monitoring and audit system.

### Information Assets

| Asset | Description | Security requirement |
|---|---|---|
| Student account information | User identity and account details | Confidentiality |
| Academic records | Student-related academic information | Confidentiality and integrity |
| Course information | Public course descriptions | Integrity and availability |
| Examination information | Examination dates and notices | Integrity and availability |
| Authentication tokens | Credentials used to establish sessions | Confidentiality |
| AI conversation records | Student questions and generated responses | Confidentiality and integrity |

## Trust Boundaries

The application has several trust boundaries:

- Students interact with the application through an external web interface.
- The backend communicates with the authentication service.
- The backend sends permitted context to the AI component.
- The AI component receives retrieved university documents.
- The database contains information with different access permissions.
- Security logs are stored separately from ordinary application responses.

Untrusted student input must not automatically receive access to internal university information.

The AI component should not be trusted to make access-control decisions by itself.

## Threat 1 – Prompt Injection

### Description

Prompt injection occurs when untrusted input attempts to influence an AI system's instructions or behaviour.

For example, a student could submit text that asks the assistant to ignore its original instructions and disclose restricted information.

### Potential Impact

- Unwanted disclosure of information.
- Incorrect AI-generated responses.
- Attempts to influence application workflows.
- Misuse of connected application capabilities.

### Recommended Controls

- Treat user prompts and retrieved documents as untrusted input.
- Separate trusted system instructions from user-provided content.
- Restrict the AI component's access to external tools and application functions.
- Require backend authorisation before accessing protected resources.
- Validate AI-generated actions before execution.
- Test prompt-injection resistance using approved, non-sensitive test content.

## Threat 2 – Sensitive Information Disclosure

### Description

The AI assistant may receive information that a particular student is not authorised to access.

For example, an application might retrieve academic records belonging to another student and unintentionally include them in the AI context.

### Potential Impact

- Exposure of private student information.
- Disclosure of internal university documents.
- Unauthorised access to academic records.
- Loss of trust in the application.

### Recommended Controls

- Apply access control before retrieving information.
- Retrieve only the information required for the current request.
- Separate public university information from restricted student records.
- Remove unnecessary sensitive information from AI prompts.
- Apply data minimisation and appropriate retention policies.
- Review AI responses for possible sensitive information disclosure.

## Threat 3 – Weak AI Application Access Controls

### Description

An AI application may incorrectly assume that the AI model can determine which users should access particular information.

This is unsafe because the model should not replace the application's authentication and authorisation mechanisms.

### Potential Impact

- Unauthorised academic information access.
- Exposure of administrative functions.
- Access to resources belonging to other students.

### Recommended Controls

- Enforce authentication through the application.
- Enforce authorisation in the backend.
- Apply role-based access control.
- Use least-privilege permissions for AI components.
- Verify resource ownership before returning information.
- Prevent the model from directly accessing unrestricted databases.

## Threat 4 – Inadequate Monitoring

### Description

Without appropriate monitoring, the organisation may fail to identify unusual AI application activity.

### Potential Impact

- Delayed detection of information disclosure.
- Repeated misuse of application features.
- Difficulty investigating security incidents.
- Limited accountability.

### Recommended Controls

Record appropriate security events, including:

- Authentication successes and failures.
- Authorisation failures.
- Access to restricted resources.
- AI tool and retrieval requests.
- Prompt-injection detection signals.
- Sensitive-information filtering events.
- Administrative configuration changes.

Logs should avoid unnecessarily storing passwords, authentication tokens or sensitive student information.

## Threat 5 – Unreliable AI-Generated Assessments

### Description

AI systems can generate incorrect or unsupported statements.

If an organisation relies entirely on AI-generated security assessments, it may make inappropriate decisions.

### Potential Impact

- False security alerts.
- Missed security incidents.
- Incorrect incident classifications.
- Poor prioritisation of investigation work.

### Recommended Controls

- Verify AI-generated findings against original evidence.
- Require human review for important security decisions.
- Record the evidence supporting each assessment.
- Clearly distinguish confirmed facts from hypotheses.
- Evaluate outputs using known test cases.
- Monitor incorrect and inconsistent AI responses.

## Security Monitoring Requirements

| Event | Monitoring purpose |
|---|---|
| Repeated authentication failures | Identify unusual login activity |
| Authorisation failures | Identify attempted access to restricted resources |
| Unexpected data retrieval | Identify unusual information-access patterns |
| Prompt-injection signals | Identify potentially manipulated input |
| Sensitive-data filtering | Identify attempted or detected disclosure |
| Administrative configuration changes | Maintain accountability |
| Unusual AI tool usage | Identify unexpected application behaviour |

## AI-Assisted Security Operations

AI can support security operations by:

- Summarising large volumes of security events.
- Grouping related alerts.
- Explaining technical log entries.
- Suggesting investigation questions.
- Drafting preliminary incident reports.

However, AI-generated conclusions must be checked against original evidence.

An AI assistant should support analysts rather than independently approve sensitive actions or declare incidents confirmed.

## Overall Risk Assessment

| Threat | Potential severity | Priority |
|---|---|---|
| Prompt injection | High | High |
| Sensitive information disclosure | High | High |
| Weak access controls | High | High |
| Inadequate monitoring | Medium | Medium |
| Unreliable AI assessments | Medium | Medium |

These are preliminary qualitative assessments for the hypothetical application. Actual severity would depend on implementation details, data sensitivity and the effectiveness of existing controls.

## Conclusion

AI-enabled applications introduce security concerns that extend beyond ordinary application vulnerabilities.

Prompt injection, sensitive information disclosure, weak access controls, inadequate monitoring and unreliable AI-generated assessments require careful consideration.

The most important principle is that security controls must remain enforced by trusted application components rather than relying on the AI model to follow instructions correctly.

A secure AI university assistant should apply least privilege, protect sensitive information, monitor important events and require human verification for significant security decisions.

## References

- Microsoft Security: Security 101 – AI security learning material.
- OWASP GenAI Security Project: https://genai.owasp.org/
- OWASP Top 10 for Large Language Model Applications: https://genai.owasp.org/llm-top-10/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
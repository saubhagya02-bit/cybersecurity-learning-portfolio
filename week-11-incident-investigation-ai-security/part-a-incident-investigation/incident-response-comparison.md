# Incident Response Comparison – Week 11

## Introduction

This document compares two synthetic security incidents investigated during Week 11.

- Incident 1: Repeated authentication failures followed by a successful login.
- Incident 2: An unexpected privilege change followed by administrative activity.

The objective is to compare their evidence, potential impacts, investigation requirements and recommended responses.

## Incident Comparison

| Area | Incident 1 – Authentication | Incident 2 – Privilege Change |
|---|---|---|
| Main event | Repeated login failures followed by success | Role changed from standard user to administrator |
| Affected account | charlie | david |
| Main concern | Possible unauthorised account access | Possible unauthorised privilege escalation |
| Evidence source | Synthetic authentication and application events | Synthetic authentication and audit events |
| Key observation | Five failures followed by successful login | Successful role change followed by administrative access |
| Main uncertainty | Whether the successful login was legitimate | Whether the role change was authorised |
| Potential impact | Unauthorised account access | Unauthorised administrative capabilities |
| Investigation priority | Review authentication and session evidence | Verify administrator identity and approval records |

## Evidence Comparison

### Incident 1

The evidence recorded:

- Five failed login attempts.
- One successful login.
- One successful profile access event.

The sequence deserves investigation, but does not prove that the account was compromised.

### Incident 2

The evidence recorded:

- An administrator login.
- A successful role change.
- Administrative dashboard access.
- Application settings access.
- An approval-check result of `not_found`.

The missing approval record is an evidence gap, not proof that the change was unauthorised.

## Investigation Challenges

### Incident 1 Challenges

- Determining whether the login was recognised by the account owner.
- Establishing whether multi-factor authentication was used.
- Identifying the device and session involved.
- Distinguishing user error from unauthorised activity.

### Incident 2 Challenges

- Identifying who initiated the role change.
- Verifying whether approval was granted.
- Determining whether the role change was expected.
- Establishing what administrative actions followed.

## Recommended Response Comparison

| Response area | Incident 1 | Incident 2 |
|---|---|---|
| Triage | Review authentication patterns | Review role-change audit event |
| Evidence preservation | Preserve authentication and session records | Preserve role-change and approval records |
| Investigation | Verify login context and account activity | Verify initiating identity and authorisation |
| Possible containment | Restrict account or revoke sessions if compromise is confirmed | Revert unauthorised privileges if verified |
| Recovery | Restore secure account access | Restore approved account permissions |
| Prevention | MFA, login monitoring and rate limiting | Least privilege, approval workflows and role-change monitoring |

These actions are recommendations for hypothetical cases. No real systems or accounts were changed.

## Common Lessons Learned

The two investigations demonstrate several important security principles:

1. Individual log events should be interpreted in context.
2. A successful authentication event does not automatically prove legitimate access.
3. A privilege change should have traceable authorisation.
4. Evidence should be preserved before investigation changes are made.
5. Missing records must be identified rather than treated as proof of malicious activity.
6. Alternative explanations should be considered.
7. Incident response actions should be proportionate to the available evidence.

## Improvements to Security Monitoring

Recommended monitoring improvements include:

- Alerting on repeated authentication failures.
- Monitoring successful logins following repeated failures.
- Recording administrator role changes.
- Recording the identity that initiated each privilege change.
- Maintaining approval and change-management records.
- Monitoring administrative activity after role changes.
- Using consistent timestamps across log sources.
- Reviewing alerts with supporting evidence before escalation.

## Investigation Limitations

Both investigations use small synthetic datasets.

The datasets do not contain complete identity-provider records, device information, session details or independently verified approval records.

Consequently, neither investigation establishes a confirmed compromise.

The findings are preliminary and demonstrate an investigation methodology rather than a real incident response operation.

## Final Conclusion

Incident 1 highlights the importance of authentication monitoring, while Incident 2 demonstrates the importance of access-control and privilege-change monitoring.

Both cases show why security analysts must preserve evidence, reconstruct timelines, consider alternative explanations and distinguish confirmed facts from hypotheses.

Reliable incident investigation requires more than identifying unusual events. It requires sufficient context to support conclusions and proportionate response decisions.

## References

- NIST SP 800-61 Rev. 3 – Incident Response Recommendations and Considerations for Cybersecurity Risk Management: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- MITRE ATT&CK: https://attack.mitre.org/
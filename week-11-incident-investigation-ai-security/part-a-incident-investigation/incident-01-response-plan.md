# Incident 01 – Impact Assessment and Response Plan

## Incident Summary

The investigation examined a synthetic authentication dataset containing repeated failed login attempts, a subsequent successful login and a successful profile access event.

The events involved the account `charlie` and the documentation-only source IP address `192.0.2.12`.

The available evidence indicates authentication activity that requires further investigation. However, the dataset does not establish that an unauthorised person accessed the account.

## Potential Impact Assessment

| Area | Potential impact | Evidence status |
|---|---|---|
| Account security | Possible unauthorised account access | Not confirmed |
| User information | Possible exposure of profile information | Profile access observed; exposure not established |
| Application security | Possible weakness in authentication monitoring | Requires further investigation |
| Service availability | No demonstrated disruption | Not observed |
| Data integrity | No demonstrated modification | Not observed |

### Overall Assessment

The incident is classified as requiring further investigation.

The evidence demonstrates repeated authentication failures followed by successful authentication. It does not establish who performed the successful login or whether the activity was legitimate.

## Evidence Preservation

Before making incident response decisions, an investigation team should preserve relevant evidence.

Recommended actions:

1. Keep the original CSV evidence unchanged.
2. Record the evidence filename and collection source.
3. Record the date and time of evidence collection.
4. Maintain a separate working copy for analysis.
5. Record any investigation changes in an evidence-handling log.
6. Restrict access to investigation records.

For a real authorised investigation, a cryptographic hash such as SHA-256 can help verify that an evidence file has not changed.

## Triage and Investigation

Recommended investigation steps:

- Review the five failed authentication events.
- Compare the successful login with the account's normal activity.
- Check whether multi-factor authentication was used.
- Review available session and application audit records.
- Confirm whether the account owner recognises the activity through an approved organisational process.
- Check whether similar events occurred for other accounts.

### Alternative Explanations

Possible explanations include:

- The legitimate user entered an incorrect password several times.
- An application or device used outdated credentials.
- An authentication service experienced an issue.
- The successful login was legitimate.
- The activity involved unauthorised access.

Additional evidence is required to distinguish these explanations.

## Containment Recommendations

If a real organisation independently confirmed unauthorised access, proportionate containment could include:

- Temporarily restricting the affected account.
- Revoking affected active sessions.
- Requiring a password reset through the approved identity-management process.
- Reviewing multi-factor authentication protection.
- Monitoring related account activity.

These are recommendations for a hypothetical incident. No real accounts or systems were changed during this lab.

## Eradication and Recovery

If compromise were confirmed, the organisation should:

1. Remove unauthorised access or persistence identified during the investigation.
2. Correct any confirmed authentication or configuration weaknesses.
3. Restore normal account access using approved procedures.
4. Verify that security controls operate correctly.
5. Continue monitoring for repeated suspicious activity.

The current synthetic evidence does not establish that eradication or recovery actions are necessary.

## Preventive Improvements

Recommended improvements include:

- Implement multi-factor authentication.
- Apply appropriate login rate limiting.
- Monitor repeated authentication failures.
- Generate alerts for unusual login patterns.
- Maintain reliable timestamps across log sources.
- Record authentication outcomes and relevant session events.
- Review account activity regularly.

## Missing Evidence

The following evidence would improve the investigation:

| Missing evidence | Why it matters |
|---|---|
| Multi-factor authentication logs | Helps establish whether additional verification occurred |
| Device and browser information | Helps compare the login with recognised devices |
| Session records | Helps determine what happened after authentication |
| Historical login records | Provides a baseline for normal behaviour |
| Account-owner confirmation | Helps assess whether the activity was recognised |
| Detailed application audit logs | Provides more context about profile access |

Without these records, the investigation cannot confidently determine whether the successful login was legitimate.

## Final Conclusion

The synthetic incident demonstrates why authentication events should be investigated in context.

Five failed login attempts followed by a successful login are sufficient to justify further investigation, but they are not proof of account compromise.

A professional response should preserve evidence, investigate alternative explanations, assess potential impact and apply proportionate controls only when supported by reliable evidence.

## Reference

- NIST, SP 800-61 Rev. 3 – Incident Response Recommendations and Considerations for Cybersecurity Risk Management: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- MITRE ATT&CK – Brute Force (T1110): https://attack.mitre.org/techniques/T1110/


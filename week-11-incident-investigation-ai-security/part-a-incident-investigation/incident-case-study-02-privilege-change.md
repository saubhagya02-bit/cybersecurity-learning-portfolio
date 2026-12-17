# Incident 02 – Unrecognised Privilege-Change Investigation

## Incident Overview

This case study investigates a synthetic security event involving an unexpected change to a user account's privileges.

The audit record indicates that the account `david` changed from the role `standard_user` to `administrator`.

The purpose of this investigation is to determine whether the change was authorised and assess its potential security impact.

No real account or organisation is involved.

## Investigation Scope

**Investigation type:** Privilege-change activity

**Affected account:** `david`

**Previous role:** `standard_user`

**New role:** `administrator`

**Evidence source:** Synthetic application audit events

**Investigation objective:** Examine the privilege-change event, identify missing evidence and recommend proportionate incident response actions.

## Initial Alert

The hypothetical security monitoring system generates an alert:

> An account's privileges changed from standard user to administrator.

This event deserves investigation because administrator privileges may allow access to sensitive application functions and resources.

However, a role change alone does not prove malicious activity.

## Initial Hypothesis

The initial hypothesis is:

An unauthorised privilege change may have occurred, potentially allowing an account to perform administrative actions.

This hypothesis must be tested against available evidence.

## Evidence Required

The investigation should examine:

- The timestamp of the privilege change.
- The account whose privileges changed.
- The previous and new roles.
- The identity of the person or service that initiated the change.
- Whether an approval or change request exists.
- Relevant authentication records.
- Application audit logs.
- Subsequent administrative activity.

## Alternative Explanations

Possible explanations include:

1. An authorised administrator performed an approved role change.
2. A scheduled account-management process updated the role.
3. An application migration changed account permissions.
4. An administrative mistake occurred.
5. An unauthorised person changed the account's privileges.

The available evidence must be reviewed before deciding which explanation is most likely.

## Potential Security Impact

If the change was unauthorised, the affected account might gain access to administrative functions that were not previously available.

Potential consequences include:

- Unauthorised access to restricted application features.
- Changes to application settings.
- Access to additional information.
- Changes to other user permissions.

These are potential impacts, not confirmed outcomes.

## Preliminary Assessment

The privilege-change event should be treated as requiring further investigation.

The investigation cannot establish whether the event was legitimate without information about the initiating identity, approval records and subsequent activity.

## Investigation Limitations

The initial scenario does not provide:

- The identity of the person who initiated the change.
- Approval or change-management records.
- Authentication and session history.
- Details of subsequent administrator actions.
- Historical role-change patterns.

These gaps limit the confidence of any conclusion.

## Conclusion

Unexpected privilege changes are important security events because they can affect access to sensitive resources.

A reliable investigation must establish who initiated the change, whether it was authorised and what activity followed it.

The investigation should distinguish confirmed evidence from assumptions and avoid classifying an event as malicious without sufficient supporting information.
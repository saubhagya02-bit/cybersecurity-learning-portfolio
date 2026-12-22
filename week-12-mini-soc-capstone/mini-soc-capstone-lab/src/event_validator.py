"""
Mini SOC and Threat Detection Laboratory

Module: Event Validator

Purpose:
    Validate synthetic security event records
    before they are processed by detection rules.
"""

from datetime import datetime
import ipaddress

REQUIRED_FIELDS = [
    "event_id",
    "timestamp",
    "username",
    "source_ip",
    "event_type",
    "status",
    "source_role",
    "target_role",
]

NON_EMPTY_FIELDS = [
    "event_id",
    "timestamp",
    "username",
    "source_ip",
    "event_type",
    "status",
]

VALID_EVENT_TYPES = ["login", "logout", "role_change"]

VALID_STATUSES = ["success", "failure"]


def validate_event(event):
    """
    Validate one security event.

    Returns:
        A tuple containing:
        (is_valid, list_of_errors)
    """

    errors = []

    # Check that all required fields exist
    for field in REQUIRED_FIELDS:
        if field not in event:
            errors.append(f"Missing required field: {field}")

    if errors:
        return False, errors

    # Check fields that must always contain values
    for field in NON_EMPTY_FIELDS:
        if not isinstance(event[field], str) or not event[field].strip():
            errors.append(f"Empty or invalid required field: {field}")

    # Validate ISO 8601 timestamp
    try:
        datetime.fromisoformat(event["timestamp"])
    except ValueError:
        errors.append("Invalid timestamp format")

    # Validate source IP address
    try:
        ipaddress.ip_address(event["source_ip"])
    except ValueError:
        errors.append("Invalid source IP address")

    # Validate event type
    if event["event_type"] not in VALID_EVENT_TYPES:
        errors.append("Invalid event type")

    # Validate event status
    if event["status"] not in VALID_STATUSES:
        errors.append("Invalid event status")

    # Validate role information for role-change events
    if event["event_type"] == "role_change":

        if (
            not isinstance(event["source_role"], str)
            or not event["source_role"].strip()
        ):
            errors.append("Empty or invalid source_role for role change")

        if (
            not isinstance(event["target_role"], str)
            or not event["target_role"].strip()
        ):
            errors.append("Empty or invalid target_role for role change")

    return len(errors) == 0, errors

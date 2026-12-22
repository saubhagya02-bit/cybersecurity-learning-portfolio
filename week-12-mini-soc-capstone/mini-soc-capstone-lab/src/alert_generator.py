from src.detection_rules import (
    detect_repeated_authentication_failures,
    detect_login_after_failures,
    detect_unexpected_privilege_changes,
)


def generate_alerts(events):
    """
    Run all detection rules against validated events
    and return a combined list of alerts.
    """

    alerts = []

    alerts.extend(detect_repeated_authentication_failures(events))

    alerts.extend(detect_login_after_failures(events))

    alerts.extend(detect_unexpected_privilege_changes(events))

    return alerts

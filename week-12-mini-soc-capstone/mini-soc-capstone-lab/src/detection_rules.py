"""
Mini SOC and Threat Detection Laboratory

Module: Detection Rules

Purpose:
    Analyse validated security events and identify
    suspicious authentication and privilege activity.
"""

from collections import defaultdict
from datetime import datetime, timedelta

# Experimental detection settings
FAILED_LOGIN_THRESHOLD = 5
FAILED_LOGIN_WINDOW_MINUTES = 5


def parse_timestamp(event):
    """Convert an event timestamp into a datetime object."""

    return datetime.fromisoformat(event["timestamp"])


def detect_repeated_authentication_failures(events):
    """
    UC-01:
    Detect at least five failed login events for the
    same user and source IP within five minutes.
    """

    alerts = []
    grouped_events = defaultdict(list)

    for event in events:
        if event["event_type"] == "login" and event["status"] == "failure":
            key = (event["username"], event["source_ip"])
            grouped_events[key].append(event)

    for (username, source_ip), user_events in grouped_events.items():

        user_events.sort(key=parse_timestamp)

        for index, first_event in enumerate(user_events):

            first_time = parse_timestamp(first_event)

            matching_events = [
                event
                for event in user_events[index:]
                if parse_timestamp(event) - first_time
                <= timedelta(minutes=FAILED_LOGIN_WINDOW_MINUTES)
            ]

            if len(matching_events) >= FAILED_LOGIN_THRESHOLD:

                alerts.append(
                    {
                        "rule_id": "UC-01",
                        "rule_name": "Repeated Authentication Failures",
                        "username": username,
                        "source_ip": source_ip,
                        "event_count": len(matching_events),
                        "first_event": matching_events[0]["event_id"],
                        "last_event": matching_events[-1]["event_id"],
                        "description": (
                            f"{len(matching_events)} failed login events "
                            f"detected for user {username} from {source_ip} "
                            f"within five minutes."
                        ),
                    }
                )

                break

    return alerts


def detect_login_after_failures(events):
    """
    UC-02:
    Detect a successful login following at least five
    failed logins for the same user and source IP.

    The successful login must occur within five minutes
    after the fifth failed login.
    """

    alerts = []
    grouped_events = defaultdict(list)

    for event in events:
        if event["event_type"] == "login":
            key = (event["username"], event["source_ip"])
            grouped_events[key].append(event)

    for (username, source_ip), user_events in grouped_events.items():

        user_events.sort(key=parse_timestamp)

        failures = []

        for event in user_events:

            if event["status"] == "failure":
                failures.append(event)

            elif event["status"] == "success":

                if len(failures) >= FAILED_LOGIN_THRESHOLD:

                    recent_failures = failures[-FAILED_LOGIN_THRESHOLD:]

                    first_failure_time = parse_timestamp(recent_failures[0])

                    fifth_failure_time = parse_timestamp(recent_failures[-1])

                    success_time = parse_timestamp(event)

                    failure_window = fifth_failure_time - first_failure_time

                    success_delay = success_time - fifth_failure_time

                    if failure_window <= timedelta(
                        minutes=FAILED_LOGIN_WINDOW_MINUTES
                    ) and timedelta(0) <= success_delay <= timedelta(
                        minutes=FAILED_LOGIN_WINDOW_MINUTES
                    ):

                        alerts.append(
                            {
                                "rule_id": "UC-02",
                                "rule_name": "Successful Login After Failures",
                                "username": username,
                                "source_ip": source_ip,
                                "failed_login_count": len(recent_failures),
                                "successful_event": event["event_id"],
                                "description": (
                                    f"Successful login detected for user "
                                    f"{username} after repeated failed logins "
                                    f"from {source_ip}."
                                ),
                            }
                        )

                        break

                # Reset the failure sequence after a successful login
                failures = []

    return alerts


def detect_unexpected_privilege_changes(events):
    """
    UC-03:
    Detect successful privilege changes from
    standard_user to administrator.
    """

    alerts = []

    for event in events:

        if (
            event["event_type"] == "role_change"
            and event["status"] == "success"
            and event["source_role"] == "standard_user"
            and event["target_role"] == "administrator"
        ):

            alerts.append(
                {
                    "rule_id": "UC-03",
                    "rule_name": "Unexpected Privilege Change",
                    "username": event["username"],
                    "source_ip": event["source_ip"],
                    "event_id": event["event_id"],
                    "source_role": event["source_role"],
                    "target_role": event["target_role"],
                    "description": (
                        f"Successful privilege change detected for "
                        f"user {event['username']}: "
                        f"{event['source_role']} to "
                        f"{event['target_role']}."
                    ),
                }
            )

    return alerts

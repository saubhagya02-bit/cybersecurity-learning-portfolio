from datetime import datetime


def generate_incident_timeline(events, username, source_ip, event_ids=None):
    """
    Generate a chronological timeline.

    If event_ids are supplied, include only those events.
    Otherwise, include all events matching the user and source IP.
    """

    matching_events = [
        event
        for event in events
        if event["username"] == username and event["source_ip"] == source_ip
    ]

    if event_ids is not None:
        matching_events = [
            event for event in matching_events if event["event_id"] in event_ids
        ]

    matching_events.sort(key=lambda event: datetime.fromisoformat(event["timestamp"]))

    timeline = []

    for event in matching_events:
        timeline.append(
            {
                "event_id": event["event_id"],
                "timestamp": event["timestamp"],
                "event_type": event["event_type"],
                "status": event["status"],
                "source_role": event["source_role"],
                "target_role": event["target_role"],
            }
        )

    return timeline

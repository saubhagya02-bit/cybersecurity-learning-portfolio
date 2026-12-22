"""
Mini SOC and Threat Detection Laboratory

Module: Event Processor

Purpose:
    Load security events, validate them,
    and separate valid and invalid records.
"""

from src.event_loader import load_events
from src.event_validator import validate_event


def process_events(file_path):
    """
    Load and validate security events from a CSV file.

    Args:
        file_path: Path to the CSV dataset.

    Returns:
        A tuple containing:
        (valid_events, invalid_events)
    """

    events = load_events(file_path)

    valid_events = []
    invalid_events = []

    for event in events:

        is_valid, errors = validate_event(event)

        if is_valid:
            valid_events.append(event)

        else:
            invalid_events.append({"event": event, "errors": errors})

    print("\nEvent Processing Summary")
    print("------------------------")
    print(f"Total events: {len(events)}")
    print(f"Valid events: {len(valid_events)}")
    print(f"Invalid events: {len(invalid_events)}")

    return valid_events, invalid_events

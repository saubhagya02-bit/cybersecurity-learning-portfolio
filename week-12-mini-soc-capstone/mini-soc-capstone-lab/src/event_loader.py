"""
Mini SOC and Threat Detection Laboratory

Module: Event Loader

Purpose:
    Load synthetic security events from CSV files
    and convert them into Python dictionaries.
"""

import csv
from pathlib import Path


def load_events(file_path):
    """
    Load security events from a CSV file.

    Args:
        file_path: Path to the CSV dataset.

    Returns:
        A list of dictionaries representing event records.
    """

    events = []
    path = Path(file_path)

    if not path.exists():
        print(f"Error: Dataset file not found: {path}")
        return events

    try:
        with path.open(mode="r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)

            if reader.fieldnames is None:
                print(f"Error: CSV file is empty: {path}")
                return events

            for row in reader:
                events.append(row)

        print(f"Loaded {len(events)} events from {path.name}")

    except OSError as error:
        print(f"Error reading dataset: {error}")

    except csv.Error as error:
        print(f"CSV processing error: {error}")

    return events

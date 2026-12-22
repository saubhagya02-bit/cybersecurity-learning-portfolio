"""
Mini SOC and Threat Detection Laboratory

Tests for the Event Loader module.
"""

import unittest
from pathlib import Path

from src.event_loader import load_events

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestEventLoader(unittest.TestCase):

    def test_load_normal_events(self):
        """Check that normal events are loaded correctly."""

        dataset_path = PROJECT_ROOT / "datasets" / "normal-events.csv"

        events = load_events(dataset_path)

        self.assertEqual(len(events), 8)
        self.assertEqual(events[0]["username"], "alice")
        self.assertIn("event_type", events[0])

    def test_missing_file(self):
        """Check that a missing dataset returns an empty list."""

        missing_path = PROJECT_ROOT / "datasets" / "nonexistent.csv"

        events = load_events(missing_path)

        self.assertEqual(events, [])

    def test_event_records_are_dictionaries(self):
        """Check that loaded event records are dictionaries."""

        dataset_path = PROJECT_ROOT / "datasets" / "normal-events.csv"

        events = load_events(dataset_path)

        self.assertTrue(all(isinstance(event, dict) for event in events))


if __name__ == "__main__":
    unittest.main()

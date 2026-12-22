"""
Mini SOC and Threat Detection Laboratory

Tests for the Event Processor module.
"""

import unittest

from src.event_processor import process_events


class TestEventProcessor(unittest.TestCase):

    def test_normal_events(self):
        """All normal dataset records should be valid."""

        valid, invalid = process_events("datasets/normal-events.csv")

        self.assertEqual(len(valid), 8)
        self.assertEqual(len(invalid), 0)

    def test_privilege_change_events(self):
        """All privilege-change records should be valid."""

        valid, invalid = process_events("datasets/privilege-changes.csv")

        self.assertEqual(len(valid), 4)
        self.assertEqual(len(invalid), 0)

    def test_invalid_dataset_path(self):
        """A missing dataset should return empty results."""

        valid, invalid = process_events("datasets/nonexistent.csv")

        self.assertEqual(valid, [])
        self.assertEqual(invalid, [])


if __name__ == "__main__":
    unittest.main()

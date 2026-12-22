"""
Mini SOC and Threat Detection Laboratory

Tests for the Event Validator module.
"""

import unittest

from src.event_validator import validate_event


class TestEventValidator(unittest.TestCase):

    def setUp(self):
        """Create a valid sample event for testing."""

        self.valid_event = {
            "event_id": "EVT001",
            "timestamp": "2026-12-20 10:00:00",
            "username": "alice",
            "source_ip": "192.0.2.10",
            "event_type": "login",
            "status": "success",
            "source_role": "",
            "target_role": "",
        }

    def test_valid_event(self):
        """A correctly formatted event should pass validation."""

        is_valid, errors = validate_event(self.valid_event)

        self.assertTrue(is_valid)
        self.assertEqual(errors, [])

    def test_missing_required_field(self):
        """An event missing a required field should fail."""

        invalid_event = self.valid_event.copy()
        del invalid_event["username"]

        is_valid, errors = validate_event(invalid_event)

        self.assertFalse(is_valid)
        self.assertIn("Missing required field: username", errors)

    def test_invalid_timestamp(self):
        """An event with an invalid timestamp should fail."""

        invalid_event = self.valid_event.copy()
        invalid_event["timestamp"] = "20-12-2026"

        is_valid, errors = validate_event(invalid_event)

        self.assertFalse(is_valid)
        self.assertIn("Invalid timestamp format", errors)

    def test_invalid_ip_address(self):
        """An event with an invalid IP address should fail."""

        invalid_event = self.valid_event.copy()
        invalid_event["source_ip"] = "invalid-ip"

        is_valid, errors = validate_event(invalid_event)

        self.assertFalse(is_valid)
        self.assertIn("Invalid source IP address", errors)

    def test_invalid_event_type(self):
        """An unsupported event type should fail."""

        invalid_event = self.valid_event.copy()
        invalid_event["event_type"] = "unknown"

        is_valid, errors = validate_event(invalid_event)

        self.assertFalse(is_valid)
        self.assertIn("Invalid event type", errors)

    def test_invalid_status(self):
        """An unsupported event status should fail."""

        invalid_event = self.valid_event.copy()
        invalid_event["status"] = "unknown"

        is_valid, errors = validate_event(invalid_event)

        self.assertFalse(is_valid)
        self.assertIn("Invalid event status", errors)


if __name__ == "__main__":
    unittest.main()

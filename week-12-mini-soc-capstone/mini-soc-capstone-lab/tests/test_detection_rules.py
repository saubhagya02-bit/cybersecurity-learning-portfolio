import unittest

from src.event_processor import process_events
from src.detection_rules import (
    detect_repeated_authentication_failures,
    detect_login_after_failures,
    detect_unexpected_privilege_changes,
)


class TestDetectionRules(unittest.TestCase):

    def test_uc01_repeated_authentication_failures(self):
        valid_events, invalid_events = process_events(
            "datasets/authentication-failures.csv"
        )

        alerts = detect_repeated_authentication_failures(valid_events)

        self.assertEqual(len(invalid_events), 0)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["username"], "charlie")
        self.assertEqual(alerts[0]["event_count"], 5)

    def test_uc02_successful_login_after_failures(self):
        valid_events, invalid_events = process_events(
            "datasets/login-after-failures.csv"
        )

        alerts = detect_login_after_failures(valid_events)

        self.assertEqual(len(invalid_events), 0)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["username"], "bob")
        self.assertEqual(alerts[0]["failed_login_count"], 5)

    def test_uc03_unexpected_privilege_change(self):
        valid_events, invalid_events = process_events("datasets/privilege-changes.csv")

        alerts = detect_unexpected_privilege_changes(valid_events)

        self.assertEqual(len(invalid_events), 0)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["username"], "david")
        self.assertEqual(alerts[0]["target_role"], "administrator")


if __name__ == "__main__":
    unittest.main()

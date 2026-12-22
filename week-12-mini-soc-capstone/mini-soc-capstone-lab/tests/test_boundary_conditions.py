import unittest

from src.event_processor import process_events
from src.detection_rules import detect_repeated_authentication_failures


class TestBoundaryConditions(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.valid_events, cls.invalid_events = process_events(
            "datasets/boundary-test-events.csv"
        )

        cls.alerts = detect_repeated_authentication_failures(cls.valid_events)

    def test_dataset_contains_14_valid_events(self):

        self.assertEqual(len(self.valid_events), 14)
        self.assertEqual(len(self.invalid_events), 0)

    def test_four_failures_do_not_trigger_alert(self):

        alice_alerts = [alert for alert in self.alerts if alert["username"] == "alice"]

        self.assertEqual(len(alice_alerts), 0)

    def test_five_failures_within_window_trigger_alert(self):

        bob_alerts = [alert for alert in self.alerts if alert["username"] == "bob"]

        self.assertEqual(len(bob_alerts), 1)
        self.assertEqual(bob_alerts[0]["event_count"], 5)

    def test_failures_outside_window_do_not_trigger_alert(self):

        charlie_alerts = [
            alert for alert in self.alerts if alert["username"] == "charlie"
        ]

        self.assertEqual(len(charlie_alerts), 0)

    def test_only_bob_generates_an_alert(self):

        detected_users = [alert["username"] for alert in self.alerts]

        self.assertEqual(detected_users, ["bob"])


if __name__ == "__main__":

    unittest.main()

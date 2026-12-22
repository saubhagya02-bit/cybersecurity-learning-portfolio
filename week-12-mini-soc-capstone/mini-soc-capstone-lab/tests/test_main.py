import subprocess
import sys
import unittest

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class TestMainApplication(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.result = subprocess.run(
            [sys.executable, "-m", "src.main"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
        )

        cls.output = cls.result.stdout

    def test_application_completes_successfully(self):

        self.assertEqual(self.result.returncode, 0, msg=self.result.stderr)

        self.assertIn("MINI SOC ANALYSIS COMPLETED", self.output)

    def test_all_events_are_processed(self):

        self.assertIn("Total valid events loaded: 18", self.output)

    def test_four_security_alerts_are_generated(self):

        self.assertIn("Total alerts generated: 4", self.output)

    def test_uc02_timeline_contains_correct_events(self):

        self.assertIn("Timeline for bob (UC-02)", self.output)

        timeline_section = self.output.split("Timeline for bob (UC-02)", 1)[1].split(
            "Timeline for david (UC-03)", 1
        )[0]

        expected_events = [
            "EVT201",
            "EVT202",
            "EVT203",
            "EVT204",
            "EVT205",
            "EVT206",
        ]

        for event_id in expected_events:

            self.assertIn(event_id, timeline_section)

        self.assertNotIn("EVT303", timeline_section)

    def test_privilege_change_timeline(self):

        self.assertIn("Timeline for david (UC-03)", self.output)

        self.assertIn("EVT301", self.output)

        self.assertIn("standard_user -> administrator", self.output)


if __name__ == "__main__":

    unittest.main()

from datetime import datetime

from src.event_processor import process_events
from src.alert_generator import generate_alerts
from src.incident_timeline import generate_incident_timeline

DATASETS = [
    "datasets/authentication-failures.csv",
    "datasets/login-after-failures.csv",
    "datasets/privilege-changes.csv",
]


def main():

    print("=" * 60)
    print("MINI SOC AND THREAT DETECTION LABORATORY")
    print("=" * 60)

    all_events = []

    # --------------------------------------------------
    # 1. PROCESS DATASETS
    # --------------------------------------------------

    print("\n[1] EVENT PROCESSING")
    print("-" * 60)

    for dataset in DATASETS:

        valid_events, invalid_events = process_events(dataset)

        all_events.extend(valid_events)

    print("\nTotal valid events loaded:", len(all_events))

    # --------------------------------------------------
    # 2. GENERATE SECURITY ALERTS
    # --------------------------------------------------

    print("\n[2] SECURITY ALERT GENERATION")
    print("-" * 60)

    alerts = generate_alerts(all_events)

    print("\nTotal alerts generated:", len(alerts))

    for number, alert in enumerate(alerts, start=1):

        print(f"\nAlert {number}")
        print("-" * 40)

        for key, value in alert.items():
            print(f"{key}: {value}")

    # --------------------------------------------------
    # 3. GENERATE INCIDENT TIMELINES
    # --------------------------------------------------

    print("\n[3] INCIDENT TIMELINES")
    print("-" * 60)

    for alert in alerts:

        event_ids = []

        # UC-01: Repeated authentication failures
        if alert["rule_id"] == "UC-01":

            relevant_events = [
                event
                for event in all_events
                if event["username"] == alert["username"]
                and event["source_ip"] == alert["source_ip"]
                and event["event_type"] == "login"
                and event["status"] == "failure"
            ]

            relevant_events.sort(
                key=lambda event: datetime.fromisoformat(event["timestamp"])
            )

            event_ids = [event["event_id"] for event in relevant_events]

            # Keep the events associated with this alert.
            event_ids = event_ids[: alert["event_count"]]

        # UC-02: Successful login following repeated failures
        elif alert["rule_id"] == "UC-02":

            successful_event_id = alert["successful_event"]

            successful_event = next(
                event
                for event in all_events
                if event["event_id"] == successful_event_id
            )

            successful_timestamp = datetime.fromisoformat(successful_event["timestamp"])

            previous_failures = [
                event
                for event in all_events
                if event["username"] == alert["username"]
                and event["source_ip"] == alert["source_ip"]
                and event["event_type"] == "login"
                and event["status"] == "failure"
                and datetime.fromisoformat(event["timestamp"]) < successful_timestamp
            ]

            previous_failures.sort(
                key=lambda event: datetime.fromisoformat(event["timestamp"])
            )

            relevant_failures = previous_failures[-alert["failed_login_count"] :]

            event_ids = [event["event_id"] for event in relevant_failures]

            event_ids.append(successful_event_id)

        # UC-03: Unexpected privilege change
        elif alert["rule_id"] == "UC-03":

            event_ids = [alert["event_id"]]

        # Generate the filtered timeline
        timeline = generate_incident_timeline(
            all_events, alert["username"], alert["source_ip"], event_ids
        )

        print(f"\nTimeline for {alert['username']} " f"({alert['rule_id']})")

        print("-" * 40)

        for event in timeline:

            print(
                event["timestamp"],
                "|",
                event["event_id"],
                "|",
                event["event_type"],
                "|",
                event["status"],
            )

            if event["event_type"] == "role_change":

                print(
                    "Role transition:", event["source_role"], "->", event["target_role"]
                )

    print("\n" + "=" * 60)
    print("MINI SOC ANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()

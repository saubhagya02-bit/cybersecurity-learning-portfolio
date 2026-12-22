from src.event_processor import process_events
from src.detection_rules import (
    detect_repeated_authentication_failures,
    detect_login_after_failures,
    detect_unexpected_privilege_changes,
)


def evaluate_detection_rule(
    rule_name, expected_alerts, actual_alerts, expected_no_alerts
):

    true_positives = min(expected_alerts, actual_alerts)

    false_positives = max(0, actual_alerts - expected_alerts)

    false_negatives = max(0, expected_alerts - actual_alerts)

    true_negatives = expected_no_alerts

    print(f"\n{rule_name}")
    print("-" * 45)

    print("True Positives:", true_positives)
    print("False Positives:", false_positives)
    print("True Negatives:", true_negatives)
    print("False Negatives:", false_negatives)

    if true_positives + false_positives > 0:

        precision = (true_positives / (true_positives + false_positives)) * 100

    else:
        precision = 0

    if true_positives + false_negatives > 0:

        recall = (true_positives / (true_positives + false_negatives)) * 100

    else:
        recall = 0

    print(f"Precision: {precision:.2f}%")
    print(f"Recall: {recall:.2f}%")

    return {
        "rule": rule_name,
        "true_positives": true_positives,
        "false_positives": false_positives,
        "true_negatives": true_negatives,
        "false_negatives": false_negatives,
        "precision": precision,
        "recall": recall,
    }


def main():

    print("=" * 55)
    print("MINI SOC DETECTION PERFORMANCE EVALUATION")
    print("=" * 55)

    # UC-01: Repeated authentication failures

    valid_events, invalid_events = process_events(
        "datasets/authentication-failures.csv"
    )

    uc01_alerts = detect_repeated_authentication_failures(valid_events)

    boundary_events, _ = process_events("datasets/boundary-test-events.csv")

    boundary_alerts = detect_repeated_authentication_failures(boundary_events)

    evaluate_detection_rule(
        "UC-01: Repeated Authentication Failures",
        expected_alerts=1,
        actual_alerts=len(uc01_alerts),
        expected_no_alerts=2,
    )

    print("\nBoundary dataset result:")
    print("Expected alerts: 1")
    print("Actual alerts:", len(boundary_alerts))

    # UC-02: Successful login after repeated failures

    valid_events, invalid_events = process_events("datasets/login-after-failures.csv")

    uc02_alerts = detect_login_after_failures(valid_events)

    evaluate_detection_rule(
        "UC-02: Successful Login After Failures",
        expected_alerts=1,
        actual_alerts=len(uc02_alerts),
        expected_no_alerts=1,
    )

    # UC-03: Unexpected privilege changes

    valid_events, invalid_events = process_events("datasets/privilege-changes.csv")

    uc03_alerts = detect_unexpected_privilege_changes(valid_events)

    evaluate_detection_rule(
        "UC-03: Unexpected Privilege Changes",
        expected_alerts=1,
        actual_alerts=len(uc03_alerts),
        expected_no_alerts=2,
    )

    print("\n" + "=" * 55)
    print("DETECTION PERFORMANCE EVALUATION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()

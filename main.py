from pathlib import Path
from src.analyzer import load_harvest_log, calculate_statistics
from src.reporter import export_json_report
import sys

def main():
    csv_path = Path("data") / "harvest_log.csv"

    try:
        data = load_harvest_log(csv_path)
        stats = calculate_statistics(data)
        saved_path = export_json_report(stats, 'outputs/report.json')

    except (ValueError, OSError) as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)

    print("Harvest telemetry loaded successfully.")
    print(f"Total records: {len(data)}\n")
    print("--- ANALYSIS ---\n")
    print(f"Total attempts: {stats['total_attempts']}")
    print(f"Successful attempts: {stats['successful_attempts']}")
    print(f"Failed attempts: {stats['failed_attempts']}")
    print(f"Success rate: {stats['success_rate_percent']:.2f}%")
    print(f"Average confidence: {stats['average_confidence']}")
    print(f"Average duration: {stats['average_duration_ms']} ms\n")

    for robot, robot_stats in sorted(stats['robots'].items()):
        print(f"{robot}:")
        print(f"   Attempts: {robot_stats['attempts']}")
        print(f"   Successful attempts: {robot_stats['successful']}")
        print(f"   Failed attempts: {robot_stats['failed']}")
        print(f"   Success rate: {robot_stats['success_rate_percent']:.2f}%\n")
    
    print(f"Report successfully saved to {saved_path}")

if __name__ == '__main__':
    main()
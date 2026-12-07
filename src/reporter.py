from pathlib import Path
import json

def export_json_report(statistics, output_path):
    report_path = Path(__file__).resolve().parent.parent / output_path
    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(statistics, f, ensure_ascii=False, indent=4)

    return report_path
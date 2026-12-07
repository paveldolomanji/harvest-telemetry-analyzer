import csv
import math

REQUIRED_COLS = [
                 'event_id',
                 'timestamp',
                 'robot_id',
                 'confidence',
                 'harvested',
                 'duration_ms'
                ]

def load_harvest_log(path):
    harvest_log_list = []
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=',')

        missing_cols = set(REQUIRED_COLS) - set(reader.fieldnames or [])
        if missing_cols:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing_cols))}")

        identifiers = set()
        for row_num, row in enumerate(reader, start=2):
            # EMPTY VALUES VALIDATING
            if None in row:
                raise ValueError(f"Row {row_num}: too many values")

            for col in REQUIRED_COLS:
                val = row[col]
                if val is None or val.strip() == '':
                    raise ValueError(f"Row {row_num}: missing value for '{col}'")

            # DATA ENTRY            
            raw_harvested = row['harvested'].strip().lower()
            if raw_harvested == 'true':
                harvested = True
            elif raw_harvested == 'false':
                harvested = False
            else:
                raise ValueError(f"Row {row_num}: invalid boolean value: {row['harvested']!r}")
            
            try:
                raw_confidence = float(row['confidence'])
            except ValueError:
                raise ValueError(f"Row {row_num}: confidence must be a number between 0 and 1 (got {row['confidence']})")
            if not math.isfinite(raw_confidence) or (raw_confidence < 0) or (raw_confidence > 1):
                raise ValueError(f"Row {row_num}: confidence must be between 0 and 1 (got {raw_confidence})")
            else:
                confidence = raw_confidence

            raw_event_id = row['event_id']
            if raw_event_id not in identifiers:
                identifiers.add(raw_event_id)
            else:
                raise ValueError(f"Row {row_num}: duplicate event_id '{raw_event_id}'")

            try:
                raw_duration_ms = int(row['duration_ms'])
            except ValueError:
                raise ValueError(f"Row {row_num}: duration_ms must be an integer number (got {row['duration_ms']})")
            if raw_duration_ms <= 0:
                raise ValueError(f"Row {row_num}: duration_ms must be a positive integer (got {row['duration_ms']})")
            else:
                duration_ms = raw_duration_ms

            harvest_log_list.append({
                'event_id': row['event_id'],
                'timestamp': row['timestamp'],
                'robot_id': row['robot_id'],
                'confidence': confidence,
                'harvested': harvested,
                'duration_ms': duration_ms
            })
    
    if not harvest_log_list:
        raise ValueError("CSV file is empty (no records found)!")

    return harvest_log_list

def calculate_statistics(records):
    if not records:
        raise ValueError("CSV file is empty (no records found)!")

    total_attempts = len(records)
    successful_attempts = 0
    failed_attempts = 0
    confidences = 0
    durations = 0
    robots = dict()
    
    for record in records:
        confidences += record['confidence']
        durations += record['duration_ms']

        if record['harvested']:
            successful_attempts += 1
        else:
            failed_attempts += 1

        # ROBOTS STATS
        robot_id = record['robot_id']
        if robot_id not in robots:
            robots.update({robot_id: {
                'attempts': 1,
                'successful': int(record['harvested']),
                'failed': 1 - int(record['harvested']),
                'success_rate_percent': 0.0
            }})
        else:
            robots[robot_id]['attempts'] += 1
            robots[robot_id]['successful'] += int(record['harvested'])
            robots[robot_id]['failed'] += 1 - int(record['harvested'])

    for robot in robots.values():
        robot['success_rate_percent'] = round(
            robot['successful'] / robot['attempts'] * 100, 2
        )

    success_rate_percent = successful_attempts / total_attempts * 100
    average_confidence = confidences / total_attempts
    average_duration_ms = durations / total_attempts

    statistics = {
        'total_attempts': total_attempts,
        'successful_attempts': successful_attempts,
        'failed_attempts': failed_attempts,
        'success_rate_percent': round(success_rate_percent, 2),
        'average_confidence': round(average_confidence, 3),
        'average_duration_ms': round(average_duration_ms, 2),
        'robots': robots
    }

    return statistics
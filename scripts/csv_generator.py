import random
import csv
from pathlib import Path

def harvested_result(conf):
    return random.random() < conf

random.seed(42)

data_folder = Path("data")
data_folder.mkdir(parents=True, exist_ok=True)
csv_path = data_folder / "harvest_log.csv"

rows = [
    ["event_id", "timestamp", "robot_id", "confidence", "harvested", "duration_ms"]
]

ROBOT_IDS = [f"R-0{j}" for j in range(1,10)]

for i in range(999):
    event_id = f"E{i+1:03}"
    timestamp = f"2026-11-20T08:{i // 60 :02}:{i % 60 :02}"
    robot_id = random.choice(ROBOT_IDS)
    confidence = random.random()
    harvested = harvested_result(confidence)
    duration_ms = random.randrange(100, 10100, 100)
    rows.append([event_id, timestamp, robot_id, f"{confidence:.02f}", str(harvested).lower(), duration_ms])

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
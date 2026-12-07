# Harvest Telemetry Analyzer


A Python application for analyzing agricultural robot harvesting telemetry.

The program reads CSV records, validates input data, calculates overall and per-robot performance metrics, and exports the results to JSON.

## Features

- Read harvesting telemetry from CSV files.
- Validate required fields and detect invalid records.
- Calculate harvesting success rates and average metrics.
- Analyze individual robot performance.
- Export structured reports to JSON.
- Run automated tests using Python's unittest framework.

## Requirements

- Python 3
- No external Python packages required

## Usage

Run the application from the project root directory:

```bash
python main.py
```

The program reads `data/harvest_log.csv`, displays the statistics in the terminal, and saves the results to `outputs/report.json`.

To run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Synthetic Data Generator
- Synthetic data is used to test the analyzer and verify the correctness of its calculations.
- The generated dataset is entirely synthetic and does not represent actual robot performance.
- The code generates 999 records of synthetic data using a fixed random seed for nine simulated robots.
- Generated .csv file contains Event ID, Timestamp, Robot's ID, Confidence, Harvesting success status (true or false) and Duration (in ms)
- The generator simulates the outcome of each harvesting attempt based on the confidence score.

To regenerate the synthetic dataset, run:

```bash
python scripts/csv_generator.py
```

## Input Data
- The program reads telemetry records from `data/harvest_log.csv`.
- The CSV file is located in the `data/` directory.
- The data is represented by these 6 mandatory fields:

| Column | Type | Description |
|--------|------|-------------|
| event_id | string | Unique event identifier |
| timestamp | string | Timestamp of the harvesting event (ISO 8601) |
| robot_id | string | Unique robot identifier |
| confidence | float | Object detection confidence score (0–1) |
| harvested | boolean | Whether the harvesting attempt succeeded |
| duration_ms | integer | Duration of the operation in milliseconds |

## Output
- The program saves a report JSON file in the desired folder.
- Every report contains: total attempts, successful attempts, failed attempts, success rate (%), average confidence, average duration (ms), and the stats for every robot (total attempts, successful attempts, failed attempts, success rate (%)).
- The JSON report can be used by other applications for further analysis, visualization, or monitoring.
- If the output directory does not exist, the program creates it automatically. If the report file already exists, it is overwritten with the latest results.

## Project Structure
```bash
harvest-telemetry-analyzer/
├── data/
│   └── harvest_log.csv         # Telemetry data
├── scripts/
│   └── csv_generator.py        # Synthetic data generating
├── src/
│   ├── analyzer.py             # CSV loading and analytics
│   └── reporter.py             # JSON report export
├── outputs/                    # Generated folder
│   └── report.json
├── tests/
│   └── test_analyzer.py
├── main.py                     # Main program
├── .gitignore
└── README.md
```

## Data Validation
- All six required columns are checked for missing or empty values.
- Event IDs are case-sensitive. For example, `E001` and `e001` are different IDs.
- Confidence must be between 0 and 1, inclusive, and the duration is strictly greater than 0.
- If a required value is missing or it is empty, the program indicates the row and column for which this value is omitted.
- When an error occurs, the program terminates and displays an error message indicating the affected field and row number.

| Field | Validation Rule | Examples of Invalid Value |
|-------|-----------------|--------------------------|
| event_id | Should be unique | `'E001'`, ..., `'E001'` |
| timestamp | Must not be empty | Empty string |
| robot_id | Must not be empty | Empty string |
| confidence | Belongs to [0, 1] | `1.45`, `NaN`, `inf` |
| harvested | Has only two values: `true` and `false` | `okay`, `abc123` |
| duration_ms | It is strictly positive integer | `-1200`, `3200.0`, `-123.123` |

## Limitations

- The provided dataset is synthetic.
- Harvesting outcomes are simulated using detection confidence as an approximation of success probability.
- The application processes CSV files rather than live robot telemetry.
- Automated tests cover selected scenarios, not every possible input error.
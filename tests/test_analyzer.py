import unittest
from src.analyzer import calculate_statistics, load_harvest_log
from pathlib import Path
from tempfile import TemporaryDirectory

class TestAnalyzer(unittest.TestCase):
    def setUp(self):
        self.records = [
            {
                'robot_id': 'R-01',
                'confidence': 0.8,
                'harvested': True,
                'duration_ms': 1000
            },
            {
                'robot_id': 'R-02',
                'confidence': 0.6,
                'harvested': False,
                'duration_ms': 2000
            }
        ]

        self.statistics = calculate_statistics(self.records)
    
    def test_total_attempts(self):
        self.assertEqual(self.statistics['total_attempts'], 2)
        self.assertEqual(self.statistics['successful_attempts'], 1)
        self.assertEqual(self.statistics['failed_attempts'], 1)
    
    def test_success_rate(self):
        self.assertEqual(self.statistics['success_rate_percent'], 50.0)

    def test_average_metrics(self):
        self.assertEqual(self.statistics['average_confidence'], 0.7)
        self.assertEqual(self.statistics['average_duration_ms'], 1500)
    
    def test_empty_records(self):
        with self.assertRaises(ValueError):
            calculate_statistics([])
    
    def test_invalid_confidence(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / 'invalid.csv'
            file_path.write_text("event_id,timestamp,robot_id,confidence,harvested,duration_ms\nE001,2026-11-20T08:00:00,R-01,1.45,true,1500", encoding='utf-8')
            with self.assertRaises(ValueError):
                load_harvest_log(file_path)
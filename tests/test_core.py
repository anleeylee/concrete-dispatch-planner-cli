import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from concrete_dispatch_planner import compare_strategies, schedule_pours


class DispatchTests(unittest.TestCase):
    def test_even_split_avoids_fee(self):
        r = compare_strategies(24, 10, 8, 150)
        self.assertEqual(r["fill_first_loads"], [10, 10, 4])
        self.assertEqual(r["even_split_loads"], [8, 8, 8])
        self.assertEqual(r["fill_first_fee"], 150)
        self.assertEqual(r["even_split_fee"], 0)
        self.assertEqual(r["recommended"], "even_split")

    def test_tie_prefers_fill_first(self):
        self.assertEqual(compare_strategies(5.5, 10, 5, 150)["recommended"], "fill_first")

    def test_schedule_respects_capacity_and_fleet(self):
        schedule, summary = schedule_pours([{"pour_id": "P1", "order_yd3": "24", "earliest_start_min": "480"}], truck_count=2)
        self.assertEqual(len(schedule), 3)
        self.assertTrue(all(x["load_yd3"] <= 10 for x in schedule))
        self.assertEqual(summary[0]["short_load_fees"], 0)
        self.assertTrue(all(x["arrival_min"] >= 480 for x in schedule))


if __name__ == "__main__":
    unittest.main()

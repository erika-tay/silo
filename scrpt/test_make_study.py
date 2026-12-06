import unittest

import make_study


class PlanningStudyTests(unittest.TestCase):
    def test_outline_is_deterministic_and_non_executable(self):
        study = make_study.planning_study()
        self.assertEqual(study, make_study.planning_study())
        self.assertTrue(study["planning_only"])
        self.assertFalse(study["frozen"])
        self.assertIsNone(study["host"])
        self.assertEqual(len(study["pilots"]), 9)
        self.assertEqual(len(study["invocations"]), 36)

    def test_policy_orders_and_boundary_intervals(self):
        study = make_study.planning_study()
        for series, interval in (("main", 10000), ("matched-boundary", 1)):
            runs = [run for run in study["invocations"] if run["series"] == series]
            self.assertEqual(len(runs), 18)
            for seed, order in enumerate(make_study.ORDERS, 1):
                block = [run for run in runs if run["seed"] == seed]
                self.assertEqual(tuple(run["policy"] for run in block), order)
                self.assertEqual([run["cooperative_interval"] for run in block
                                  if run["policy"] == "cooperative"], [interval])
                self.assertTrue(all(run["workers"] == run["warehouses"] == 8
                                    for run in block))


if __name__ == "__main__":
    unittest.main()

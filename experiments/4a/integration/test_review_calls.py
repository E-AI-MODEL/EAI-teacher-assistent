"""Separate observation of actual decision-function calls; frozen inputs unchanged."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from integration_runtime import Runtime
from run_integration import load, run_case


class ReviewCalls(unittest.TestCase):
    def test_actual_review_function_calls(self):
        inputs, expected, fixture = load()
        for comparator in inputs['default']['comparators']:
            review_total = 0
            for case, target in zip(inputs['cases'], expected['cases']):
                with self.subTest(comparator=comparator['name'], case=case['id']):
                    observed = []

                    class Instrumented(Runtime):
                        def _review_strategy(self):
                            observed.append(self.traces[-1]['id'])
                            return super()._review_strategy()

                    record = {}
                    run_case(Instrumented, fixture, inputs['default'], comparator, case, target, record)
                    reviewed = [t['id'] for t in record['traces'] for e in t['events']
                                if e['kind'] == 'strategy_review']
                    reused = [t['id'] for t in record['traces'] for e in t['events']
                              if e['kind'] == 'strategy_reuse']
                    self.assertEqual(observed, reviewed)
                    self.assertTrue(set(observed).isdisjoint(reused))
                    self.assertEqual(len(observed), sum(r[comparator['name']]['reviews'] for r in target['rows']))
                    review_total += len(observed)
            print(f"{comparator['name']}: actual decision-function calls = {review_total}")


if __name__ == '__main__':
    unittest.main()

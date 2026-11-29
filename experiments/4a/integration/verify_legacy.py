"""Run the unchanged reference suite with the candidate's legacy defaults."""
import argparse
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from integration_runtime import Runtime as CandidateRuntime
import runtime


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    runtime.Runtime = CandidateRuntime
    import run
    if run.Runtime is not CandidateRuntime:
        raise RuntimeError('reference runner did not load candidate')
    sys.argv = [str(ROOT.parent / 'run.py'), '--report', str(args.report)]
    code = run.main()
    if code:
        return code
    import test_regressions
    import test_rule_contract
    if test_regressions.Runtime is not CandidateRuntime or test_rule_contract.Runtime is not CandidateRuntime:
        raise RuntimeError('regressions did not load candidate')
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromModule(module)
                              for module in (test_regressions, test_rule_contract))
    return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())


if __name__ == '__main__':
    sys.exit(main())

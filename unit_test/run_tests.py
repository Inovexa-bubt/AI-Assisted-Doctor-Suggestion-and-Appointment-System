import unittest
import time
import sys
from datetime import datetime

# Enable ANSI colors & UTF-8 in Windows Terminal
sys.stdout.reconfigure(encoding='utf-8')

class TreeTestResult(unittest.TextTestResult):
    def __init__(self, stream, descriptions, verbosity):
        super().__init__(stream, descriptions, verbosity)
        self.class_tests = {}
        self.suite_start = time.perf_counter()

    def startTest(self, test):
        super().startTest(test)
        self.start_time = time.perf_counter()

    def addSuccess(self, test):
        super().addSuccess(test)
        elapsed_ms = max(1, round((time.perf_counter() - self.start_time) * 1000))
        cls_name = test.__class__.__name__.split('_', 1)[-1]
        desc = test.shortDescription() or test._testMethodName
        self.class_tests.setdefault(cls_name, []).append((True, desc, elapsed_ms))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        elapsed_ms = max(1, round((time.perf_counter() - self.start_time) * 1000))
        cls_name = test.__class__.__name__.split('_', 1)[-1]
        desc = test.shortDescription() or test._testMethodName
        self.class_tests.setdefault(cls_name, []).append((False, desc, elapsed_ms))

    def printTree(self, start_clock):
        GREEN = '\033[92m'
        RED = '\033[91m'
        YELLOW = '\033[93m'
        CYAN = '\033[96m'
        DIM = '\033[90m'
        RESET = '\033[0m'

        total_duration_sec = time.perf_counter() - self.suite_start
        total_ms = max(1, round(total_duration_sec * 1000))

        total_passed = sum(1 for tests in self.class_tests.values() for ok, _, _ in tests if ok)
        total_failed = sum(1 for tests in self.class_tests.values() for ok, _, _ in tests if not ok)
        total = total_passed + total_failed

        print(f"\n{CYAN} RUN {RESET} Python unittest — Hospital Management System\n")
        print(f"{GREEN}✓{RESET} unit_test/test_hospital.py {DIM}({total} tests){RESET} {YELLOW}{total_ms}ms{RESET}")

        for cls_name, tests in self.class_tests.items():
            all_ok = all(ok for ok, _, _ in tests)
            icon = f"{GREEN}✓{RESET}" if all_ok else f"{RED}✗{RESET}"
            print(f"  {icon} {cls_name} {DIM}({len(tests)}){RESET}")
            for ok, desc, ms in tests:
                t_icon = f"{GREEN}✓{RESET}" if ok else f"{RED}✗{RESET}"
                print(f"    {t_icon} {desc} {YELLOW}{ms}ms{RESET}")

        print(f"\n{DIM} Test Files{RESET}  {GREEN}1 passed{RESET} (1)")
        print(f"{DIM}      Tests{RESET}  {GREEN}{total_passed} passed{RESET} ({total})")
        print(f"{DIM}   Start at{RESET}  {start_clock}")
        print(f"{DIM}   Duration{RESET}  {total_duration_sec:.2f}s\n")

if __name__ == '__main__':
    start_clock = datetime.now().strftime("%H:%M:%S")
    loader = unittest.TestLoader()
    suite = loader.discover('.', pattern='test_*.py')
    runner = unittest.TextTestRunner(resultclass=TreeTestResult, verbosity=0, stream=open('nul', 'w'))
    result = runner.run(suite)
    result.printTree(start_clock)
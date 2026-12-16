import unittest
from unittest.mock import Mock

from monitor.scheduler import run_schedule


class SchedulerTests(unittest.TestCase):
    def test_runs_exact_number_of_cycles(self):
        check = Mock()
        waits = []
        def wait(seconds):
            waits.append(seconds)
            return False

        completed = run_schedule(check, interval=5, count=3, wait=wait)

        self.assertEqual(completed, 3)
        self.assertEqual(check.call_count, 3)
        self.assertEqual(waits, [5, 5])

    def test_stop_signal_ends_schedule(self):
        check = Mock()
        completed = run_schedule(check, interval=1, count=0, wait=lambda _: True)
        self.assertEqual(completed, 1)
        check.assert_called_once()

    def test_zero_count_runs_until_wait_stops(self):
        check = Mock()
        waits = iter([False, False, True])
        completed = run_schedule(check, interval=2, count=0, wait=lambda _: next(waits))
        self.assertEqual(completed, 3)
        self.assertEqual(check.call_count, 3)

    def test_invalid_interval_and_count_are_rejected(self):
        with self.assertRaises(ValueError):
            run_schedule(Mock(), interval=0)
        with self.assertRaises(ValueError):
            run_schedule(Mock(), count=-1)
        with self.assertRaises(ValueError):
            run_schedule(Mock(), count=1.5)


if __name__ == "__main__":
    unittest.main()

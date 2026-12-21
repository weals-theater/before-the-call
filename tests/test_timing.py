from io import StringIO
from pathlib import Path
import subprocess
import sys
import unittest

from audit_timing import check, read_frames

ROOT = Path(__file__).resolve().parents[1]
HEADER = "event_id,onset_us,video_us,pose_us\n"


def frames():
    return [(1_000_000, t, t) for t in range(300_000, 800_000, 20_000)]


class TimingAuditTests(unittest.TestCase):
    def test_window_includes_start_and_excludes_cutoff_on_both_clocks(self):
        extra = [(1_000_000, v, p) for v, p in [
            (299_999, 300_000), (800_000, 799_999), (799_999, 800_000),
            (800_000, 800_000), (1_000_000, 1_000_000),
        ]]
        self.assertEqual(check(frames() + extra), (25, []))

    def test_missing_history(self):
        self.assertEqual(check([(1_000_000, 900_000, 900_000)]),
                         (0, ["no_usable_frames"]))
        _, flags = check(frames()[3:-3])
        self.assertIn("video_late_start", flags)
        self.assertIn("pose_early_end", flags)

    def test_gap_and_skew(self):
        rows = frames()
        rows[10] = (1_000_000, 500_000, 505_001)
        count, flags = check(rows)
        self.assertEqual(count, 24)
        self.assertEqual(flags, ["clock_skew", "pose_gap", "video_gap"])

    def test_repeated_and_reversed_pairs(self):
        rows = frames()
        for replacement in (rows[4], rows[3]):
            rows[5] = replacement
            _, flags = check(rows)
            self.assertIn("video_nonmonotone", flags)
            self.assertIn("pose_nonmonotone", flags)

    def test_malformed_manifests(self):
        for body in ("", "a,1,2\n", "a,1,2,3,4\n", "a,1.5,2,3\n",
                     "a,1,2,3\na,2,2,4\n", " ,1,2,3\n"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                read_frames(StringIO(HEADER + body))

    def test_nonconsecutive_events(self):
        data = read_frames(StringIO(HEADER + "a,10,2,3\nb,9,2,3\na,10,3,4\n"))
        self.assertEqual([len(data[k]) for k in ("a", "b")], [2, 1])

    def test_synthetic_cli(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "audit_timing.py"), str(ROOT / "examples/synthetic.csv")],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout.splitlines()[1], "synthetic-01,24,pass,")


if __name__ == "__main__":
    unittest.main()

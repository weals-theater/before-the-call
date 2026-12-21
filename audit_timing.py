"""Check paired video and pose timestamps before known single-caller onsets."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
import sys

FIELDS = ("event_id", "onset_us", "video_us", "pose_us")
START_US = 700_000
CUTOFF_US = 200_000
MAX_STEP_US = 30_000
MAX_SKEW_US = 5_000


def read_frames(stream):
    """Read integer microseconds on a single synchronized clock per event."""
    reader = csv.DictReader(stream)
    if tuple(reader.fieldnames or ()) != FIELDS:
        raise ValueError("expected header " + ",".join(FIELDS))
    events = defaultdict(list)
    for line, row in enumerate(reader, 2):
        if None in row or any(not (v or "").strip() for v in row.values()):
            raise ValueError(f"line {line} has missing or extra fields")
        event_id = row["event_id"].strip()
        try:
            onset, video, pose = (int(row[k]) for k in FIELDS[1:])
        except ValueError as exc:
            raise ValueError(f"line {line} requires integer microseconds") from exc
        if events[event_id] and events[event_id][0][0] != onset:
            raise ValueError(f"line {line} changes the onset for {event_id}")
        events[event_id].append((onset, video, pose))
    if not events:
        raise ValueError("no frame rows")
    return events


def check(frames):
    """Return the usable pair count and all timing concerns for one event."""
    onset = frames[0][0]
    start, cutoff = onset - START_US, onset - CUTOFF_US
    flags = set()
    usable = []
    for _, video, pose in frames:
        if not (start <= video < cutoff and start <= pose < cutoff):
            continue
        if abs(video - pose) > MAX_SKEW_US:
            flags.add("clock_skew")
            continue
        usable.append((video, pose))
    if not usable:
        return 0, sorted(flags | {"no_usable_frames"})
    for name, stamps in zip(("video", "pose"), zip(*usable)):
        if stamps[0] - start > MAX_STEP_US:
            flags.add(name + "_late_start")
        if cutoff - stamps[-1] > MAX_STEP_US:
            flags.add(name + "_early_end")
        for a, b in zip(stamps, stamps[1:]):
            if b <= a:
                flags.add(name + "_nonmonotone")
            if b - a > MAX_STEP_US:
                flags.add(name + "_gap")
    return len(usable), sorted(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        with args.manifest.open(newline="", encoding="utf-8-sig") as stream:
            events = read_frames(stream)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("event_id", "usable_pairs", "status", "flags"))
    failed = False
    for event_id in sorted(events):
        count, flags = check(events[event_id])
        writer.writerow((event_id, count, "review" if flags else "pass", "|".join(flags)))
        failed = failed or bool(flags)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())

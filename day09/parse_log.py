import re
import sys
from collections import Counter

LINE = re.compile(r"^(\S+) (\w+) \[(\w+)\] (.*)$")
DURATION = re.compile(r"Done in (\d+)s")


def parse(path):
    entries = []
    with open(path) as file:
        for text in file:
            match = LINE.match(text.strip())
            if match:
                time, level, stage, message = match.groups()
                entries.append({"level": level, "stage": stage, "message": message})
    return entries


def durations(entries):
    result = {}
    for entry in entries:
        match = DURATION.search(entry["message"])
        if match:
            result[entry["stage"]] = int(match.group(1))
    return result


def main():
    entries = parse("day09/pipeline1.log")
    levels = Counter(entry["level"] for entry in entries)
    print(f"Lines: {len(entries)}, errors: {levels['ERROR']}, warnings: {levels['WARN']}")

    times = durations(entries)
    slowest = max(times, key=times.get)
    print(f"Slowest stage: {slowest} ({times[slowest]}s)")

    errors = [entry for entry in entries if entry["level"] == "ERROR"]
    for entry in errors:
        print(f"{entry['stage']}: {entry['message']}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
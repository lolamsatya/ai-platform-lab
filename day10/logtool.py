import argparse
import json
import re
import sys

LINE = re.compile(r"^(\S+) (\w+) \[(\w+)\] (.*)$")


def parse(path):
    entries = []
    with open(path) as file:
        for text in file:
            match = LINE.match(text.strip())
            if match:
                time, level, stage, message = match.groups()
                entries.append({"time": time, "level": level, "stage": stage, "message": message})
    return entries


def build_parser():
    parser = argparse.ArgumentParser(description="Filter a pipeline log")
    parser.add_argument("path", help="log file to read")
    parser.add_argument("--level", choices=["INFO", "WARN", "ERROR"], help="show one level")
    parser.add_argument("--stage", help="show one stage, such as build")
    parser.add_argument("--json", action="store_true", help="print JSON")
    return parser


def main():
    args = build_parser().parse_args()
    try:
        entries = parse(args.path)
    except FileNotFoundError:
        print(f"No such file: {args.path}", file=sys.stderr)
        return 2

    if args.level:
        entries = [e for e in entries if e["level"] == args.level]
    if args.stage:
        entries = [e for e in entries if e["stage"] == args.stage]

    if args.json:
        print(json.dumps(entries, indent=2))
    else:
        for e in entries:
            print(f"{e['level']} {e['stage']}: {e['message']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
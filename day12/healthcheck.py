import argparse
import json
import subprocess
import sys

from checks import find_problems


def get_pods(namespace=None):
    command = ["kubectl", "get", "pods", "-o", "json", "--request-timeout=10s"]
    command += ["-n", namespace] if namespace else ["-A"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    except FileNotFoundError:
        raise RuntimeError("kubectl is not installed")
    except subprocess.TimeoutExpired:
        raise RuntimeError("kubectl did not answer within 30 seconds")
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    return json.loads(result.stdout)["items"]


def build_parser():
    parser = argparse.ArgumentParser(description="Report unhealthy pods")
    parser.add_argument("--namespace", help="check one namespace only")
    parser.add_argument("--max-restarts", type=int, default=3, help="allowed restarts (default: 3)")
    parser.add_argument("--json", action="store_true", help="print problems as JSON")
    return parser


def main():
    args = build_parser().parse_args()
    try:
        pods = get_pods(args.namespace)
    except RuntimeError as error:
        print(f"Could not reach the cluster: {error}", file=sys.stderr)
        return 2

    problems = find_problems(pods, args.max_restarts)

    if args.json:
        print(json.dumps(problems, indent=2))
    elif problems:
        for problem in problems:
            print(problem)
    else:
        print(f"All {len(pods)} pods are healthy")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

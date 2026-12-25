import json
import subprocess
import sys
from datetime import datetime


def get_pods():
    command = ["kubectl", "get", "pods", "-A", "-o", "json"]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr)
        sys.exit(2)
    return json.loads(result.stdout)["items"]


def find_problems(pods):
    problems = []
    for pod in pods:
        name = pod["metadata"]["name"]
        namespace = pod["metadata"]["namespace"]
        phase = pod["status"]["phase"]
        if phase != "Running":
            problems.append(f"{namespace}/{name} is {phase}")
    return problems


def save_report(path, total, problems):
    report = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "total_pods": total,
        "problems": problems,
    }
    with open(path, "w") as file:
        json.dump(report, file, indent=2)


def main():
    pods = get_pods()
    problems = find_problems(pods)
    save_report("report.json", len(pods), problems)
    print(f"{len(pods)} pods checked, {len(problems)} problems. Saved report.json")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
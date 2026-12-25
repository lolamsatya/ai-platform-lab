import json
import subprocess
import sys

command = ["kubectl", "get", "pods", "-A", "-o", "json"]
result = subprocess.run(command, capture_output=True, text=True)
if result.returncode != 0:
    print(result.stderr)
    sys.exit(2)

pods = json.loads(result.stdout)["items"]
per_namespace = {}
not_running = []

for pod in pods:
    name = pod["metadata"]["name"]
    namespace = pod["metadata"]["namespace"]
    phase = pod["status"]["phase"]

    per_namespace[namespace] = per_namespace.get(namespace, 0) + 1

    if phase != "Running":
        not_running.append(f"{namespace}/{name} is {phase}")

for namespace, count in per_namespace.items():
    print(f"{namespace}: {count} pods")

if not_running:
    for line in not_running:
        print(line)
    sys.exit(1)

print("All pods are Running")
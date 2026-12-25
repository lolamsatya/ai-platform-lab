import json
import subprocess
import sys

with open("day05/desired.json") as file:
    desired = json.load(file)

command = ["kubectl", "get", "deployments", "-o", "json"]
result = subprocess.run(command, capture_output=True, text=True)
if result.returncode != 0:
    print(result.stderr)
    sys.exit(2)

actual = {}
for item in json.loads(result.stdout)["items"]:
    name = item["metadata"]["name"]
    actual[name] = item["spec"]["replicas"]

drift = 0
for name, wanted in desired.items():
    found = actual.get(name)
    if found is None:
        print(f"{name}: MISSING")
        drift += 1
    elif found != wanted:
        print(f"{name}: DRIFT, wanted {wanted}, found {found}")
        drift += 1
    else:
        print(f"{name}: OK")

sys.exit(1 if drift else 0)
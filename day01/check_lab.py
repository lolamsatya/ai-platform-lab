import shutil
import subprocess

TOOLS = {
    "git": ["git", "--version"],
    "docker": ["docker", "version", "--format", "{{.Server.Version}}"],
    "kind": ["kind", "version"],
    "kubectl": ["kubectl", "version", "--client"],
    "ollama": ["ollama", "--version"],
}

for name, command in TOOLS.items():
    if shutil.which(name) is None:
        print(f"MISSING  {name}")
        continue
    result = subprocess.run(command, capture_output=True, text=True)
    status = "OK     " if result.returncode == 0 else "PROBLEM"
    lines = (result.stdout or result.stderr).strip().splitlines()
    print(f"{status}  {name}: {lines[0] if lines else ''}")
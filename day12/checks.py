def find_problems(pods, max_restarts=3):
    problems = []
    for pod in pods:
        name = f"{pod['metadata']['namespace']}/{pod['metadata']['name']}"
        phase = pod["status"]["phase"]
        if phase not in ("Running", "Succeeded"):
            problems.append(f"{name} is {phase}")
        restarts = sum(c["restartCount"] for c in pod["status"].get("containerStatuses", []))
        if restarts > max_restarts:
            problems.append(f"{name} restarted {restarts} times")
    return problems

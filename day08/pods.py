def find_problems(pods):
    problems = []
    for pod in pods:
        phase = pod["status"]["phase"]
        if phase != "Running":
            problems.append(f"{pod['metadata']['name']} is {phase}")
    return problems
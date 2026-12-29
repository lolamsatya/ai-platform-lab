from pods import find_problems


def make_pod(name, phase):
    return {"metadata": {"name": name}, "status": {"phase": phase}}


def test_running_pod_is_not_a_problem():
    assert find_problems([make_pod("web", "Running")]) == []


def test_pending_pod_is_reported():
    assert find_problems([make_pod("web", "Pending")]) == ["web is Pending"]
from checks import find_problems


def make_pod(phase="Running", restarts=0):
    return {
        "metadata": {"namespace": "default", "name": "web"},
        "status": {"phase": phase, "containerStatuses": [{"restartCount": restarts}]},
    }


def test_healthy_pod():
    assert find_problems([make_pod()]) == []


def test_pending_pod():
    assert find_problems([make_pod(phase="Pending")]) == ["default/web is Pending"]


def test_restarting_pod():
    assert find_problems([make_pod(restarts=5)]) == ["default/web restarted 5 times"]


def test_pod_without_container_statuses():
    pod = make_pod()
    del pod["status"]["containerStatuses"]
    assert find_problems([pod]) == []
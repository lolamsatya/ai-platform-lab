import pytest

from disk import disk_status


@pytest.mark.parametrize(
    "percent, expected",
    [(10, "OK"), (79.9, "OK"), (80, "WARNING"), (90, "CRITICAL")],
)
def test_disk_status(percent, expected):
    assert disk_status(percent) == expected
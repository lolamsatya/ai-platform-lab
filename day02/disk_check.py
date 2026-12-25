import shutil
import sys

WARN_PERCENT = 92
CRITICAL_PERCENT = 95

total, used, free = shutil.disk_usage("/")
percent = used / (used + free) * 100
free_gb = free / 1_000_000_000

if percent >= CRITICAL_PERCENT:
    status = "CRITICAL"
    exit_code = 2
elif percent >= WARN_PERCENT:
    status = "WARNING"
    exit_code = 1
else:
    status = "OK"
    exit_code = 0

print(f"{status}: disk {percent:.1f}% full, {free_gb:.1f} GB free")
sys.exit(exit_code)
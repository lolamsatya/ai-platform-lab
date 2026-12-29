def disk_status(percent):
    if percent >= 90:
        return "CRITICAL"
    if percent >= 80:
        return "WARNING"
    return "OK"
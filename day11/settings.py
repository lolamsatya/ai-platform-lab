import os
import sys

environment = os.environ.get("APP_ENV", "dev")
token = os.environ.get("APP_TOKEN")


def mask(value):
    if len(value) <= 8:
        return "****"
    return "****" + value[-4:]


if token is None:
    print("APP_TOKEN is not set", file=sys.stderr)
    sys.exit(2)

print(f"Environment: {environment}")
print(f"Token: {mask(token)}")
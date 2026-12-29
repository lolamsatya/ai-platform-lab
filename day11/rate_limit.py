import json
import os
import sys
import urllib.error
import urllib.request

request = urllib.request.Request("https://api.github.com/rate_limit")
token = os.environ.get("GITHUB_TOKEN")
if token:
    request.add_header("Authorization", f"Bearer {token}")

try:
    with urllib.request.urlopen(request, timeout=10) as response:
        core = json.load(response)["resources"]["core"]
except urllib.error.HTTPError as error:
    print(f"GitHub returned {error.code}: {error.reason}", file=sys.stderr)
    sys.exit(1)
except urllib.error.URLError as error:
    print(f"Could not connect: {error.reason}", file=sys.stderr)
    sys.exit(2)

who = "with a token" if token else "without a token"
print(f"Calls left {who}: {core['remaining']} of {core['limit']}")
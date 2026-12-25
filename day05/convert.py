import json

text = '{"name": "web", "replicas": 2, "public": true, "owner": null, "ports": [80, 443]}'
app = json.loads(text)

print(app["name"])
print(app["ports"][0])
print(app["public"], app["owner"])

app["replicas"] = 3
print(json.dumps(app, indent=2))
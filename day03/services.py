services = ["api", "web", "worker", "db"]
services.append("cache")

replicas = {"api": 3, "web": 2, "worker": 1, "cache": 1}


for name in services:
    count = replicas.get(name, 0)
    print(f"{name}: {count}")
    

print(f"Total services: {len(services)}")
print(f"Total replicas: {sum(replicas.values())}")
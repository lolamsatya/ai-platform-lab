import argparse

parser = argparse.ArgumentParser(description="Greet a service")
parser.add_argument("name", help="service name")
parser.add_argument("--replicas", type=int, default=1, help="number of replicas")
args = parser.parse_args()

print(f"{args.name} runs {args.replicas} replica(s)")
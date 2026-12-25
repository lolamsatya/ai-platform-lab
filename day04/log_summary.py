def count_levels(path):
    counts = {}
    with open(path) as file:
        for line in file:
            level = line.split()[0]
            counts[level] = counts.get(level, 0) + 1
    return counts


with open("sample.log", "w") as file:
    file.write("INFO service started\n")
    file.write("WARN disk at 82%\n")
    file.write("ERROR database timeout\n")
    file.write("INFO retry succeeded\n")

for level, count in count_levels("sample.log").items():
    print(f"{level}: {count}")
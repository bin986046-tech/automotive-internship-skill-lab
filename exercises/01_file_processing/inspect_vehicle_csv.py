import csv

path = r"E:\vehicle\实习项目\data\raw\telemetry.csv"

with open(path, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    print("字段名:",reader.fieldnames)

    for i, row in enumerate(reader,1):
        print(row["velocity"])

        if i == 5:
            break
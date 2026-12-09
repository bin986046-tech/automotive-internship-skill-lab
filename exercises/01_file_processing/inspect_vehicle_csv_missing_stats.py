import csv

path = r"E:\vehicle\shixi\data\raw\telemetry.csv"

with open(path, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    print("字段名:", reader.fieldnames)

    series_ids = set()
    count = 0
    velocity_missing_count = 0
    steering_missing_count = 0
    total_count = 0

    for i, row in enumerate(reader, 1):
        total_count += 1
        series_ids.add(row["series_id"])
        velocity_text = row["velocity"]

        if velocity_text == "":
            velocity_missing_count += 1
        else:
            velocity = float(velocity_text)

        steering_text = row["steering"]

        if steering_text == "":
            steering_missing_count += 1

        else:
            steering = float(steering_text)

    velocity_missing_rate = velocity_missing_count / total_count * 100

    steering_missing_rate = steering_missing_count / total_count * 100

    print("车速缺失数量：", velocity_missing_count)
    print("转向角缺失数量：", steering_missing_count)
    print("车速缺失率：", round(velocity_missing_rate, 2), "%")
    print("转向角缺失率：", round(steering_missing_rate, 2), "%")
    print("总记录数：", total_count)
    print("采集序列数量：", len(series_ids))

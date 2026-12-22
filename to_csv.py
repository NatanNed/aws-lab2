import csv
import json

with open("rates_2022.json", encoding="utf-8") as f:
    data = json.load(f)

with open("rates_2022.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["exchangedate", "cc", "rate"], extrasaction="ignore")
    w.writeheader()
    w.writerows(data)

print("rows written:", len(data))

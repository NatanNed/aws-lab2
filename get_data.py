import json
from urllib.request import urlopen

URL = ("https://bank.gov.ua/NBU_Exchange/exchange_site?start=20220101&end=20221231"
       "&valcode={}&sort=exchangedate&order=asc&json")

data = []
for code in ("usd", "eur"):
    with urlopen(URL.format(code), timeout=30) as r:
        rows = json.load(r)
    print(code.upper(), "records:", len(rows))
    data += rows

with open("rates_2022.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

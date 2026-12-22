import boto3
import pandas as pd
import matplotlib.pyplot as plt

BUCKET = "lab2-nedaikhlib-in31"
s3 = boto3.client("s3")

obj = s3.get_object(Bucket=BUCKET, Key="rates_2022.csv")
df = pd.read_csv(obj["Body"])
df["exchangedate"] = pd.to_datetime(df["exchangedate"], format="%d.%m.%Y")
table = df.pivot(index="exchangedate", columns="cc", values="rate")

ax = table.plot(figsize=(11, 5), grid=True)
ax.set_title("Офіційний курс гривні до USD та EUR, 2022 рік")
ax.set_xlabel("Дата")
ax.set_ylabel("Гривень за одиницю валюти")
plt.tight_layout()
plt.savefig("rates_2022.png", dpi=150)
s3.upload_file("rates_2022.png", BUCKET, "rates_2022.png")
print(table.describe())
plt.show()

import pandas as pd
import os

df = pd.read_csv("practice-data.csv")

assets = df.groupby("asset").agg(
    record_count=("event_id", "count"),
    services=("service", lambda x: ", ".join(sorted(x.unique())))
).reset_index()

assets["owner"] = "Not supplied"
assets["source"] = "practice-data.csv"
assets["notes"] = "Fictional lab asset; owner details not provided"

os.makedirs("../output", exist_ok=True)

assets.to_csv("../output/asset-register.csv", index=False)

print(assets.to_string(index=False))
print("\nSaved: ../output/asset-register.csv")

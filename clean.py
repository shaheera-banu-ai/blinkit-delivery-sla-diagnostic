import pandas as pd

# 1. Load raw data and reference table
raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

raw_rows = len(raw)

# 2. Remove exact duplicate rows
df = raw.drop_duplicates()
dups_removed = raw_rows - len(df)

# 3. Remove test records (customer_id == 'test_01')
before_test = len(df)
df = df[df["customer_id"] != "test_01"].copy()
test_removed = before_test - len(df)

# 4. Replace messy city spellings using dark_stores.csv and add cluster
df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")

# Reorder columns cleanly
cols = [
    "order_id", "customer_id", "store_id", "city", "cluster",
    "order_ts", "category", "items", "order_value_inr",
    "distance_km", "delivery_minutes", "status"
]
df = df[cols]

# 5. Save cleaned file
df.to_csv("orders_clean.csv", index=False)

# 6. Reconciliation table
clean_rows = len(df)
cancelled = (df["status"] == "cancelled").sum()
delivered = (df["status"] == "delivered").sum()

print("=== A1 Reconciliation Table ===")
print(f"Raw rows:              {raw_rows:,}")
print(f"Duplicates removed:    {dups_removed:,}")
print(f"Test records removed:  {test_removed:,}")
print(f"Clean rows:            {clean_rows:,}")
print(f"Cancelled:             {cancelled:,}")
print(f"Delivered:             {delivered:,}")

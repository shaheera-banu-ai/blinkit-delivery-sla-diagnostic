import pandas as pd

RAW_FILE = "orders_raw.csv"
STORES_FILE = "dark_stores.csv"


def clean(raw: pd.DataFrame, stores: pd.DataFrame) -> pd.DataFrame:
    df = raw.drop_duplicates()
    df = df[df["customer_id"] != "test_01"].copy()
    df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")
    cols = [
        "order_id", "customer_id", "store_id", "city", "cluster",
        "order_ts", "category", "items", "order_value_inr",
        "distance_km", "delivery_minutes", "status"
    ]
    return df[cols]


def check(raw: pd.DataFrame, cleaned: pd.DataFrame) -> None:
    raw_rows = len(raw)
    after_dups = raw.drop_duplicates()
    dups_removed = raw_rows - len(after_dups)
    test_removed = (after_dups["customer_id"] == "test_01").sum()
    clean_rows = len(cleaned)
    cancelled = (cleaned["status"] == "cancelled").sum()
    delivered = (cleaned["status"] == "delivered").sum()

    print("=== Pipeline Reconciliation ===")
    print(f"Raw rows:              {raw_rows:,}")
    print(f"Duplicates removed:    {dups_removed:,}")
    print(f"Test records removed:  {test_removed:,}")
    print(f"Clean rows:            {clean_rows:,}")
    print(f"Cancelled:             {cancelled:,}")
    print(f"Delivered:             {delivered:,}")


def summarize(cleaned: pd.DataFrame) -> None:
    d = cleaned[cleaned["status"] == "delivered"].copy()
    d["on_time"] = d["delivery_minutes"] <= 10

    overall = round(100 * d["on_time"].mean(), 2)
    print(f"\n=== Pipeline Summary ===")
    print(f"Overall SLA compliance: {overall}%")

    by_city = (
        d.groupby("city")["on_time"]
        .agg(delivered="count", on_time="sum", compliance_pct=lambda s: round(100 * s.mean(), 2))
        .reset_index()
    )
    print("\nBy City:")
    print(by_city.to_string(index=False))

    by_cluster = (
        d.groupby(["city", "cluster"])["on_time"]
        .agg(delivered="count", compliance_pct=lambda s: round(100 * s.mean(), 2))
        .reset_index()
        .sort_values("compliance_pct")
    )
    worst = by_cluster.iloc[0]
    print(f"\nWorst Cluster: {worst['city']} - {worst['cluster']} ({worst['compliance_pct']}%)")


if __name__ == "__main__":
    raw_df = pd.read_csv(RAW_FILE)
    stores_df = pd.read_csv(STORES_FILE)
    clean_df = clean(raw_df, stores_df)
    check(raw_df, clean_df)
    summarize(clean_df)
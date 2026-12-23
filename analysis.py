import sqlite3
import pandas as pd

# 1. Load cleaned data into SQLite (qc.db)
con = sqlite3.connect("qc.db")
df = pd.read_csv("orders_clean.csv")
df.to_sql("orders_clean", con, if_exists="replace", index=False)

delivered = df[df["status"] == "delivered"].copy()

# 2. A2: <= 10 vs < 10 check
n_deliv = len(delivered)
on_time_le = (delivered["delivery_minutes"] <= 10).sum()
on_time_lt = (delivered["delivery_minutes"] < 10).sum()
exact_10 = (delivered["delivery_minutes"] == 10.0).sum()

print("=== A2: <= 10 vs < 10 ===")
print(f"Delivered orders:             {n_deliv:,}")
print(f"On-time (<= 10 min):          {on_time_le:,} ({100 * on_time_le / n_deliv:.2f}%)")
print(f"On-time (< 10 min):           {on_time_lt:,} ({100 * on_time_lt / n_deliv:.2f}%)")
print(f"Orders at exactly 10.0 min:   {exact_10:,}")

# 3. A3: SQL vs pandas baseline
print("\n=== A3: SQL Overall ===")
sql_overall = pd.read_sql("""
SELECT
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean
WHERE status = 'delivered';
""", con)
print(sql_overall.to_string(index=False))

print("\n=== A3: SQL By City ===")
sql_city = pd.read_sql("""
SELECT
    city,
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean
WHERE status = 'delivered'
GROUP BY city
ORDER BY city;
""", con)
print(sql_city.to_string(index=False))

print("\n=== A3: SQL By Week ===")
sql_week = pd.read_sql("""
SELECT
    CAST(STRFTIME('%W', order_ts) AS INTEGER) - 43 AS week_num,
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean
WHERE status = 'delivered'
GROUP BY week_num
ORDER BY week_num;
""", con)
print(sql_week.to_string(index=False))

print("\n=== A3: Pandas Verification (Overall & By City) ===")
pd_overall = round(100 * (delivered["delivery_minutes"] <= 10).mean(), 2)
pd_city = (
    delivered.assign(on_time=delivered["delivery_minutes"] <= 10)
    .groupby("city")
    .agg(
        delivered_orders=("order_id", "count"),
        on_time_orders=("on_time", "sum"),
        compliance_pct=("on_time", lambda s: round(100 * s.mean(), 2))
    )
    .reset_index()
)
print(f"Pandas overall compliance: {pd_overall}%")
print(pd_city.to_string(index=False))

con.close()
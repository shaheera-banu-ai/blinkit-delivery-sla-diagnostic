\# Blinkit Delivery SLA Diagnostic — Dashboard Specification



\## C1. Five Worksheets



| # | Worksheet Name | Question Answered | Chart Type | Columns Shelf | Rows Shelf | Marks (Colour) | Filters | Values Shown |

|---|---|---|---|---|---|---|---|---|

| 1 | Overall SLA Compliance | Are we hitting the 90% SLA target overall? | Big Number (KPI Card) | — | — | Colour by Target (`#2E7D32` if ≥ 90%, `#C62828` if < 90%) | `status = 'delivered'`, `City` (all) | \*\*84.26%\*\* (16,659 / 19,772 delivered; 5.74 pp below 90% target) |

| 2 | Compliance by Week | Is SLA compliance improving or worsening week over week? | Line Chart | `Week` (1 to 4) | `SLA Compliance %` | Single line (`#1565C0`) with reference line at 90% | `status = 'delivered'`, `City` (all) | W1: \*\*86.51%\*\*, W2: \*\*85.52%\*\*, W3: \*\*83.73%\*\*, W4: \*\*81.26%\*\* |

| 3 | Compliance by Day-part | Which time of day misses the 10-minute promise most? | Bar Chart | `SLA Compliance %` | `Day-part` | Highlight `Evening (19-21)` in `#C62828`, others in `#2E7D32` | `status = 'delivered'`, `City` (all) | Evening: \*\*70.26%\*\*, Morning: \*\*92.19%\*\*, Midday: \*\*92.62%\*\*, Afternoon: \*\*92.83%\*\*, Night: \*\*92.89%\*\* |

| 4 | Compliance by Cluster | Which dark-store clusters fall below target? | Horizontal Bar Chart | `SLA Compliance %` | `City`, `Cluster` (sorted ascending) | Green (`#2E7D32`) if ≥ 90%, Red (`#C62828`) if < 90% | `status = 'delivered'`, `City` (all), `Top-N` by Excess Late Orders | Whitefield: \*\*74.46%\*\*, Lower Parel: \*\*83.43%\*\*, Andheri West: \*\*83.62%\*\*, Powai: \*\*83.66%\*\*, Bandra: \*\*83.72%\*\*, Koramangala: \*\*88.31%\*\*, Indiranagar: \*\*88.50%\*\*, HSR Layout: \*\*88.53%\*\* |

| 5 | Compliance by Category | Which product categories miss the SLA most? | Horizontal Bar Chart | `SLA Compliance %` | `Category` (sorted ascending) | Red (`#C62828`) below 85%, Amber (`#F9A825`) 85–89.9%, Green ≥ 90% | `status = 'delivered'`, `City` (all) | Fruits \& Veg: \*\*80.07%\*\*, Ice Cream \& Frozen: \*\*83.07%\*\*, Personal Care: \*\*84.82%\*\*, Grocery: \*\*85.56%\*\*, Dairy \& Bakery: \*\*85.95%\*\*, Snacks \& Bev: \*\*86.06%\*\* |



\## C2. Interactivity



\- \*\*City Filter:\*\* Single-value dropdown (`All`, `Bengaluru`, `Mumbai`) applied to \*\*all five worksheets\*\* so regional heads can toggle between the full network and an individual city.

\- \*\*Top-N Parameter:\*\* Integer parameter named `Top-N Clusters`, current value \*\*5\*\*, range \*\*3 to 8\*\* (step size 1), limiting Worksheet 4 (`Compliance by Cluster`) to the top \*N\* clusters ranked by \*\*Excess Late Orders\*\*.

\- \*\*Annotations (3):\*\*

&#x20; 1. \*\*Mark annotation (Worksheet 3 — Evening bar):\*\* \*"Evening (19–21) drives 1,034.0 excess late orders (70.26% compliance, 2,197 of 7,387 late)."\*

&#x20; 2. \*\*Point annotation (Worksheet 2 — Week 4 point):\*\* \*"Week 4 dropped to 81.26% — down 5.25 pp from Week 1 (86.51%)."\*

&#x20; 3. \*\*Area annotation (Worksheet 4 — Whitefield \& Mumbai clusters):\*\* \*"Whitefield (74.46%) is the only true cluster outlier; all 4 Mumbai clusters sit within 0.29 pp (83.43%–83.72%)."\*



\## C3. Layout \& Refresh (1200 × 768 Canvas)



Components in top-to-bottom, left-to-right placement order:

1\. \*\*Header Banner (1200 × 60):\*\* Title + `City` global filter + `Top-N Clusters` parameter — anchors context and controls before reading any chart.

2\. \*\*Row 1 — KPI Card (300 × 150) + Weekly Trend (900 × 150):\*\* Shows the headline gap to 90% next to the 4-week trajectory immediately.

3\. \*\*Row 2 — Day-part Bar Chart (600 × 270) + Cluster Bar Chart (600 × 270):\*\* Places the #1 bottleneck (Evening) beside the #2 bottleneck (Whitefield) for side-by-side comparison.

4\. \*\*Row 3 — Category Bar Chart (1200 × 240):\*\* Full-width bottom strip for the #3 bottleneck (Mumbai Fruits \& Vegetables) and secondary category splits.

5\. \*\*Footer (1200 × 48):\*\* Data window (2–29 Nov 2026), SLA definition (`delivery\_minutes <= 10`), and note on synthetic data.



\- \*\*Recommended Refresh Frequency:\*\* \*\*Daily batch refresh at 06:00 IST\*\* (covering the previous day's completed orders).

\- \*\*Why not real-time:\*\* Real-time streaming adds database load, API/compute costs, and dashboard latency without helping daily/weekly staffing or store-ops reviews—operations directors make cluster and shift decisions on daily/weekly trends, not minute-by-minute order ticks.


# Taxi Pipeline — Dataset Overview & Key Metrics

## 1. Dataset Date Range

**Question:**  
What is the start date and end date of the `taxi_pipeline.duckdb` dataset?

### Source

- **Database:** `taxi_pipeline.duckdb`
- **Table:** `trips`

### Dataset Coverage

| Metric                      | Timestamp            |
| --------------------------- | -------------------- |
| **Start date (min pickup)** | 2009-06-01T11:33:00Z |
| **End date (max pickup)**   | 2009-06-30T23:58:00Z |

### Summary

📅 The taxi trips dataset spans **June 2009**, from **June 1, 2009** to **June 30, 2009**.

---

# 2. Proportion of Trips Paid with Credit Card

**Question:**  
What proportion of trips are paid with a credit card?

### Payment Type Distribution (`trips` table)

| Payment Type | Number of Trips |
| ------------ | --------------- |
| CASH         | 7,235           |
| Credit       | 2,666           |
| Cash         | 97              |
| Dispute      | 1               |
| No Charge    | 1               |

### Calculation

Assuming **Credit** corresponds to **credit card payments**:

### Result

💳 **Approximately 26.7% of trips were paid with a credit card.**

---

# 3. Total Tips Collected

### Executed MCP Tool

`execute_sql_query`

### Query Input

```json
{
  "pipeline_name": "taxi_pipeline",
  "sql_select_query": "SELECT SUM(tip_amt) AS total_tips FROM trips;"
}
```

### Result

💰 Total tips collected across all trips: $6,063.41

# SQL platforms and large-scale data

SQLite runs without a server. PostgreSQL, SQL Server (T-SQL) and Oracle are relational platforms; Hive provides SQL-style warehouse access; Spark SQL/PySpark distributes computation. They have different runtimes, dialects and deployment needs. Practice joins, CTEs, windows, date handling, query plans, indexes and partitions.

| Platform | Practice focus | Requirement |
|---|---|---|
| SQLite | Joins, CTEs and windows | Python standard library |
| PostgreSQL | EXPLAIN, indexes, date_trunc | Optional server |
| SQL Server | TOP, DATEFROMPARTS, execution plans | Optional instance |
| Oracle | FETCH FIRST, TRUNC(date,'MM'), analytics | Optional instance |
| Hive | Warehouse tables and partitions | Optional warehouse |
| Spark | DataFrames, shuffle and partition pruning | Optional compatible Java/PySpark |

See [SQL query pack](sql/analysis.sql). LIMIT works in SQLite/PostgreSQL/Hive/Spark; SQL Server uses TOP or OFFSET/FETCH; Oracle uses FETCH FIRST. Loading syntax and date types differ. Use read-only access, parameter binding and synthetic data.

## Scale lab
```powershell
python modules/bsa-lab/scale_data.py --rows 100000 --output outputs/bsa-scale.csv
python modules/bsa-lab/chunk_lab.py outputs/bsa-scale.csv
```
Repeat with one million rows and a new filename. The generator streams independent fictional observations, not copied report IDs. Compare chunked totals with SQL and discuss memory and runtime. Optional Spark requires a separate compatible Java/PySpark environment; then run `python modules/bsa-lab/spark_lab.py outputs/bsa-scale.csv`. This writes local partitioned Parquet; local Spark is not production cluster experience.

```mermaid
flowchart LR
 A[Large raw CSV] --> B[Explicit schema]
 B --> C[Chunked or distributed processing]
 C --> D[Partitioned Parquet]
 D --> E[SQL aggregates]
 E --> F[Analytical product]
```

Official documentation: [PostgreSQL](https://www.postgresql.org/docs/current/tutorial-window.html), [SQL Server](https://learn.microsoft.com/en-us/sql/t-sql/language-reference), [Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/dwhsg/sql-analysis-reporting-data-warehouses.html), [Hive](https://hive.apache.org/docs/latest/language/languagemanual/), [Spark](https://spark.apache.org/docs/latest/).
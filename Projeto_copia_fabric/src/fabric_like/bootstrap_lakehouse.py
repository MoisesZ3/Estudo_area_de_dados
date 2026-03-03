"""
Bootstrap a local Fabric-like Lakehouse structure.
Creates a sample Delta table at lakehouse/Tables/dbo/sales using either:
 - delta-spark (if available and compatible), or
 - deltalake (delta-rs) as a fallback.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LH = ROOT / 'lakehouse'
TABLE = LH / 'Tables' / 'dbo' / 'sales'
FILES = LH / 'Files' / 'raw'

FILES.mkdir(parents=True, exist_ok=True)
TABLE.mkdir(parents=True, exist_ok=True)

# Seed CSV in Files/raw
seed = FILES / 'orders_seed.csv'
if not seed.exists():
    df_seed = pd.DataFrame({
        'order_id':[1,2,3,4],
        'customer':['Ana','Bruno','Carla','Diego'],
        'amount':[120.5, 89.9, 310.0, 42.3],
        'order_date': pd.to_datetime(['2025-12-01','2025-12-02','2025-12-03','2025-12-04'])
    })
    df_seed.to_csv(seed, index=False)

# Try delta-spark first
used_engine = None
try:
    from pyspark.sql import SparkSession
    spark = (SparkSession.builder
             .config('spark.sql.extensions', 'io.delta.sql.DeltaSparkSessionExtension')
             .config('spark.sql.catalog.spark_catalog', 'org.apache.spark.sql.delta.catalog.DeltaCatalog')
             .getOrCreate())
    sdf = spark.read.option('header', True).csv(str(seed))
    sdf.write.format('delta').mode('overwrite').save(str(TABLE))
    used_engine = 'pyspark+delta'
    out = spark.read.format('delta').load(str(TABLE))
    out_count = out.count()
    print(f'[OK] Wrote Delta with PySpark to {TABLE} | rows={out_count}')
    spark.stop()
except Exception as e:
    print('[Info] delta-spark path failed or incompatible, falling back to deltalake. Reason:', e)

if used_engine is None:
    from deltalake import write_deltalake, DeltaTable
    df = pd.read_csv(seed, parse_dates=['order_date'])
    write_deltalake(str(TABLE), df, mode='overwrite')
    dt = DeltaTable(str(TABLE))
    print(f'[OK] Wrote Delta with deltalake to {TABLE} | version={dt.version()} | files={len(dt.files())}')

print('[DONE] Fabric-like Lakehouse bootstrap complete.')

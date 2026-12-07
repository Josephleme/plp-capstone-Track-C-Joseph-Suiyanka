import pandas as pd
import sqlite3
import numpy as np
import os

def build_relational_db(trade_csv, factory_csv, db_path):
    """
    Ingests checked sugar datasets, creates structured relational SQLite tables,
    applies the requested soft-partitioning operational flags, and commits them.
    """
    print(f"--- Initiating Relational DB Compilation at {db_path} ---")
    
    # 1. Read cleaned target source files
    trade_df = pd.read_csv(trade_csv)
    factory_df = pd.read_csv(factory_csv)
    
    # Apply operational flag directly prior to database migration
    factory_df['is_actively_crushing'] = np.where(factory_df['cane_crushed_mt'] > 0, 1, 0)
    
    # Connect to local SQLite engine
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 2. Drop existing structures to prevent initialization collisions
    cursor.execute("DROP VIEW IF EXISTS v_master_sugar_analytics;")
    cursor.execute("DROP TABLE IF EXISTS factory_performance;")
    cursor.execute("DROP TABLE IF EXISTS national_trade_balance;")
    
    # 3. Create schema tables explicitly with field types and relational constraints
    cursor.execute("""
    CREATE TABLE national_trade_balance (
        month_year_key TEXT PRIMARY KEY,
        national_consumption_mt REAL,
        total_sugar_imports_mt REAL,
        cif_mombasa_import_price_per_ton REAL,
        ex_factory_price_per_50kg REAL,
        retail_market_price_per_kg REAL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE factory_performance (
        record_id INTEGER PRIMARY KEY,
        date TEXT,
        factory_name TEXT,
        county TEXT,
        catchment_segment TEXT,
        area_under_cane_ha REAL,
        cane_crushed_mt REAL,
        sugar_made_mt REAL,
        sugar_recovery_rate_pct REAL,
        producer_cane_price_per_ton REAL,
        factory_breakdown_hours REAL,
        monthly_precipitation_mm REAL,
        avg_temperature_c REAL,
        month_year_key TEXT,
        is_actively_crushing INTEGER,
        FOREIGN KEY (month_year_key) REFERENCES national_trade_balance(month_year_key)
    );
    """)
    
    # 4. Compile Unified Analytics Database View for future analysis notebooks
    cursor.execute("""
    CREATE VIEW v_master_sugar_analytics AS
    SELECT 
        f.*,
        t.national_consumption_mt,
        t.total_sugar_imports_mt,
        t.cif_mombasa_import_price_per_ton,
        t.ex_factory_price_per_50kg,
        t.retail_market_price_per_kg
    FROM factory_performance f
    INNER JOIN national_trade_balance t ON f.month_year_key = t.month_year_key;
    """)
    
    # 5. Populate structured relational records
    trade_df.to_sql('national_trade_balance', conn, if_exists='append', index=False)
    factory_df.to_sql('factory_performance', conn, if_exists='append', index=False)
    
    # Verify execution output integrity
    total_factory_records = cursor.execute("SELECT COUNT(*) FROM factory_performance;").fetchone()[0]
    total_trade_records = cursor.execute("SELECT COUNT(*) FROM national_trade_balance;").fetchone()[0]
    
    conn.commit()
    conn.close()
    
    print("Database build completed successfully.")
    print(f"Relational Verification Summary: {total_factory_records} factory logs linked to {total_trade_records} trade periods.")

if __name__ == "__main__":
    build_relational_db(
        trade_csv="data/national_sugar_trade_balance.csv",
        factory_csv="data/factory_monthly_performance.csv",
        db_path="data/sugar_production.db"
    )

import pandas as pd
import numpy as np
import os

def clean_sugar_data(trade_path, factory_path, db_output_path=None):
    """
    Loads, cleans, and merges Kenyan sugar trade balance and factory metrics.
    Implements a soft-partitioning flag for inactive factory crush windows.
    """
    print("--- Starting Data Cleaning Lifecycle ---")
    
    # 1. Load Raw Datasets
    trade_df = pd.read_csv(trade_path)
    factory_df = pd.read_csv(factory_path)
    
    # 2. Initialize Cleaning Log
    cleaning_log = []
    
    # 3. Data Auditing & Structuring
    # Check for missing values across critical joins
    missing_keys_trade = trade_df['month_year_key'].isnull().sum()
    missing_keys_factory = factory_df['month_year_key'].isnull().sum()
    
    if missing_keys_trade > 0 or missing_keys_factory > 0:
        cleaning_log.append(f"Auditing Error: Missing temporal join keys found. Trade: {missing_keys_trade}, Factory: {missing_keys_factory}")
    
    # 4. Implement the 'Soft Filtering' Flag for Zeros (As Requested)
    # Creating an explicit operational mask to prevent bias in climate models
    factory_df['is_actively_crushing'] = np.where(factory_df['cane_crushed_mt'] > 0, 1, 0)
    
    inactive_count = len(factory_df[factory_df['is_actively_crushing'] == 0])
    cleaning_log.append(f"Partitioned {inactive_count} rows of inactive/insolvent factory windows (Cane Crushed = 0). Records flagged but retained.")
    
    # 5. Type Conversions & Verification
    factory_df['date'] = pd.to_datetime(factory_df['date'])
    
    # 6. Comprehensive Merge via temporal link
    cleaned_master = pd.merge(
        factory_df, 
        trade_df, 
        on='month_year_key', 
        how='inner'
    )
    
    print(f"Master Dataset Compiled Successfully. Shape: {cleaned_master.shape}")
    print(f"Log Record: {cleaning_log[-1]}")
    
    # Save the execution log dynamically
    with open("notebooks/cleaning_log.txt", "w") as log_file:
        for entry in cleaning_log:
            log_file.write(entry + "\n")
            
    return cleaned_master

if __name__ == "__main__":
    # Relative path setup targeting repository root
    clean_sugar_data(
        trade_path="data/national_sugar_trade_balance.csv",
        factory_path="data/factory_monthly_performance.csv"
    )

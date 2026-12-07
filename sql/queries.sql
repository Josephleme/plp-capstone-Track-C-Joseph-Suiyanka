-- ==============================================================================
-- PLP SUGAR ANALYTICS CAPSTONE - STANDALONE ANALYTICAL QUERIES
-- TRACK C: CLIMATE, PRODUCTION, & AGRICULTURAL TRADE DYNAMICS IN KENYA
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- QUERY 1: REGIONAL PRODUCTION PROFILE UNDER OPERATIONAL CONDITIONS
-- Business Intent: Outlines total sugarcane throughput, sugar output, and average 
-- weather baselines per agricultural county, excluding inactive/insolvent windows.
-- Relational Mechanics: GROUP BY with multi-column aggregations.
-- ------------------------------------------------------------------------------
SELECT 
    county,
    COUNT(DISTINCT factory_name) AS active_factories,
    SUM(cane_crushed_mt) AS total_cane_crushed_mt,
    SUM(sugar_made_mt) AS total_sugar_produced_mt,
    ROUND(AVG(monthly_precipitation_mm), 2) AS baseline_avg_precipitation_mm,
    ROUND(AVG(avg_temperature_c), 2) AS baseline_avg_temperature_c
FROM factory_performance
WHERE is_actively_crushing = 1
GROUP BY county
ORDER BY total_sugar_produced_mt DESC;


-- ------------------------------------------------------------------------------
-- QUERY 2: CATCHMENT SEGMENT ANOMALY AUDIT VIA CONDITIONAL FILTERING
-- Business Intent: Flags production catchment systems experiencing systemic 
-- mechanical vulnerabilities (breakdowns) during optimized crushing seasons.
-- Relational Mechanics: HAVING Clause following grouping operations.
-- ------------------------------------------------------------------------------
SELECT 
    catchment_segment,
    ROUND(SUM(factory_breakdown_hours), 1) AS cumulative_downtime_hours,
    ROUND(AVG(sugar_recovery_rate_pct), 2) AS mean_sugar_recovery_rate_pct,
    SUM(sugar_made_mt) AS segmented_sugar_output_mt
FROM factory_performance
WHERE is_actively_crushing = 1
GROUP BY catchment_segment
HAVING cumulative_downtime_hours > 500.0
ORDER BY mean_sugar_recovery_rate_pct ASC;


-- ------------------------------------------------------------------------------
-- QUERY 3: CLIMATE VOLATILITY VS FACTORY EFFICIENCY MATRIX
-- Business Intent: Directly aligns environmental variables with factory processing
-- performance indicators to pinpoint extraction degradation during climate shocks.
-- Relational Mechanics: INNER JOIN linking granular operations to national trade.
-- ------------------------------------------------------------------------------
SELECT 
    f.month_year_key,
    f.factory_name,
    f.monthly_precipitation_mm,
    f.avg_temperature_c,
    f.sugar_recovery_rate_pct,
    t.retail_market_price_per_kg
FROM factory_performance f
INNER JOIN national_trade_balance t ON f.month_year_key = t.month_year_key
WHERE f.is_actively_crushing = 1 
  AND (f.monthly_precipitation_mm > 250.0 OR f.avg_temperature_c > 24.5)
ORDER BY f.month_year_key ASC;


-- ------------------------------------------------------------------------------
-- QUERY 4: HISTORICAL ROLLING TRENDS AND PRODUCTION RANKING
-- Business Intent: Computes a sequential moving rank of factory output across matching
-- time periods to identify historical peak operations against climate fluctuations.
-- Relational Mechanics: WINDOW FUNCTIONS (DENSE_RANK() OVER partition systems).
-- ------------------------------------------------------------------------------
SELECT 
    month_year_key,
    factory_name,
    sugar_made_mt,
    monthly_precipitation_mm,
    DENSE_RANK() OVER (
        PARTITION BY month_year_key 
        ORDER BY sugar_made_mt DESC
    ) AS monthly_production_rank
FROM factory_performance
WHERE is_actively_crushing = 1
ORDER BY month_year_key ASC, monthly_production_rank ASC;


-- ------------------------------------------------------------------------------
-- QUERY 5: INTEGRATED SUPPLY SIDE & TRADE GAP DEFICIT MAP
-- Business Intent: Compiles factory output against macroeconomic import data to 
-- isolate market gaps where low production drives import spikes.
-- Relational Mechanics: Complex multi-table Subquery View Join infrastructure.
-- ------------------------------------------------------------------------------
SELECT 
    sub.month_year_key,
    sub.aggregate_domestic_production_mt,
    t.total_sugar_imports_mt,
    t.cif_mombasa_import_price_per_ton,
    t.retail_market_price_per_kg
FROM (
    SELECT 
        month_year_key,
        SUM(sugar_made_mt) AS aggregate_domestic_production_mt
    FROM factory_performance
    WHERE is_actively_crushing = 1
    GROUP BY month_year_key
) sub
INNER JOIN national_trade_balance t ON sub.month_year_key = t.month_year_key
ORDER BY t.total_sugar_imports_mt DESC
LIMIT 24;

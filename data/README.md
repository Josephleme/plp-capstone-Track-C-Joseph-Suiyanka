# Data Architecture Ledger & Governance Statement

## 1. Data Inventory & Sourcing Metadata
This directory houses the structured relational data assets utilized to analyze the correlation between climate volatility, domestic processing constraints, and national sugar trade dependencies in Kenya.

*   **Dataset 1:** National Sugar Trade Balance (`national_sugar_trade_balance.csv`)
    *   **Source:** Ministry of Agriculture, Livestock, and Fisheries (Kenya) / Kenya Sugar Directorate.
    *   **Temporal Span:** January 2005 – December 2026 (Monthly records).
    *   **Core Fields:** Aggregated import metrics (MT), consumption targets, CIF Mombasa port import prices (KES), ex-factory prices, and local retail price index averages.
*   **Dataset 2:** Factory Monthly Performance Metrics (`factory_monthly_performance.csv`)
    *   **Source:** Agricultural Development Corporation (ADC) / Sugar Company Milling Registers.
    *   **Temporal Span:** January 2005 – December 2026 (Monthly cross-sectional records).
    *   **Core Fields:** Hectares under cane, sugarcane crushed (MT), sugar made (MT), recovery extraction rates (%), breakdown downtime hours, localized precipitation metrics (mm), and temperature index values (°C).

---

## 2. Relational Schema & Database Ingestion
To eliminate storage redundancies and enforce referential integrity constraints, these raw CSV tables are programmatically ingested into an SQLite database instance located at `data/sugar_production.db` via the `src/build_database.py` initialization pipeline. 
*   **Primary Tables:** Ingested into `national_trade_balance` and `factory_performance`.
*   **Relational Mapping:** Connected via an inner relational join utilizing the standardized chronological string key `month_year_key` (formatted as `YYYY-MM`).
*   **Analytics View:** Accessed downstream through the database view structure `v_master_sugar_analytics`.

---

## 3. Mandatory Ethics and Privacy Statement

### A. Regulatory Compliance & Governing Legislation
This dataset and all downstream analytics frameworks comply strictly with the provisions of the **Kenya Data Protection Act (Act No. 24 of 2019)**. The collection, storage, migration, and exploratory modeling of these agricultural metrics have been systematically audited against national data governance parameters to ensure absolute protection of the rights of data subjects.

### B. Treatment of Personally Identifiable Information (PII)
*   **No PII Ingestion:** The source files contain zero instances of Personally Identifiable Information (PII). No individual smallholder farmer identity tracking data, individual outgrower land registration serials, local transport permit identifiers, or private employee biometric indicators are present.
*   **Anonymization Layer:** All processing indices, outgrower cane pricing levels, and environmental weather patterns are aggregated and recorded exclusively at the localized industrial factory or county cluster tier. 

### C. Data Integrity, Aggregation, and Ethical Usage
*   **Aggregated Baseline Data:** Because this architecture processes historically aggregated macroeconomic trade indices and public operational milling summaries, there is zero risk of individual identity exploitation or algorithmic profiling.
*   **Transparency of Zeros:** To prevent ethical distortion of local supply capabilities, the operational closure or corporate insolvency windows identified across Mumias, Soin, and Miwani between 2019 and 2026 have been retained transparently within the Master Data Ledger rather than scrubbed. They are partitioned programmatically using binary masks (`is_actively_crushing = 0`) solely to maintain structural transparency for public policy adjustments while protecting mathematical model integrity.
*   **Open Access Provision:** This data is held under open-access public sector governance parameters for academic replication, structural analysis, and non-commercial public policy optimization.
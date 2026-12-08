# PLP Sugar Analytics Capstone - Track C: Agriculture & Climate

Live Looker Studio Dashboard Link: [https://datastudio.google.com/reporting/61190b84-c461-43ef-aa26-09ccb78f7ba2]

## Phase 1: Project Brief & Problem Framing

### 1. Senior Stakeholder
*   **Target Stakeholder:** Principal Secretary, Ministry of Agriculture, Livestock and Fisheries (Kenya)
*   **Role Context:** Oversees national food security, domestic production targets, and agricultural trade regulations.

### 2. Core Business Question
*   **The Problem:** Domestic sugar production fluctuates wildly across outgrower sectors and factory zones, forcing Kenya to lean heavily on imports to satisfy national consumption demands. 
*   **The Question:** How do climate shocks (monthly precipitation and average temperatures) directly impact local sugarcane yield and sugar recovery rates at the factory level, and how can these production indicators be used to predict import requirements and mitigate domestic retail price spikes?

### 3. Strategic Decision Informed
*   **Policy Intervention:** This analysis will inform data-driven import licensing timelines, strategic management of the National Sugar Reserve, and regional investment frameworks for infrastructure support (such as drainage or climate-resilient cane selection) in highly volatile industrial catchments.

### 4. Specific Analytical Questions
1.  **Production & Environment Correlation:** What is the statistical correlation between monthly precipitation (mm) and the overall sugar recovery rate (%) across the prominent sugar factory catchment segments?
2.  **Factory Performance Bottlenecks:** Which sugar factories suffer from the highest volume of factory breakdown hours, and does high climate volatility structurally exacerbate mechanical operational downtime?
3.  **Domestic Production vs. Trade Balance:** How tightly coupled is total national sugar imports (MT) to domestic sugarcane production drops, and is there a measurable lag phase between local supply shocks and import surges?
4.  **Price Transmission Channels:** Does climate-driven local production volatility or international import pricing (CIF Mombasa Import Price) exert stronger pressure on local retail market prices per kilogram?

### 5. Success Criteria
*   **Analytical Precision:** Construction of a verified relational SQLite database containing cleaned structural records across both datasets with zero duplication errors.
*   **Statistical Robustness:** Completion of a statistically sound correlation or regression model establishing a clear baseline confidence level ($p < 0.05$) between structural rainfall anomalies and sugar output.
*   **Stakeholder Adoption:** Delivery of a functional, live Looker Studio dashboard mapping out production zones against supply scorecards alongside a clean summary matrix filterable by non-technical ministry stakeholders in Excel.

##  Live Interactive Dashboard
The data architecture has been fully compiled and visualized in an interactive multi-page dashboard tailored for ministerial monitoring.

*   **🔗 Live Looker Studio Dashboard Link:** [https://datastudio.google.com/reporting/61190b84-c461-43ef-aa26-09ccb78f7ba2]
*   ** Visual Export Archive:** A physical file of the completed interactive canvas is also available at `reports/visual_report.pdf`.

---

## Repository Setup & Local Replication

Follow these steps to safely replicate this environment, audit the datasets, and run the analytical queries:

### 1. Environment Initialization
Clone the repository and install the required dependencies using pip:
```bash
git clone https://github.com/Josephleme/plp-capstone-Track-C-Joseph-Suiyanka
cd plp-capstone-Track-C-Joseph-Suiyanka
pip install -r requirements.txt
```

### 2. Execution Pipeline
1. Run the data quality audit notebook inside `notebooks/01_cleaning.ipynb` to regenerate the relational tables.
2. Open `notebooks/02_eda.ipynb` to view the climate volatility and sugarcane extraction distributions.
3. Open `notebooks/03_analysis.ipynb` to run the statistical significance models and export the stakeholder spreadsheet framework.

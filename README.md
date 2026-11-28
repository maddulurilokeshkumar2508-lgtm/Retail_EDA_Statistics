# Retail Exploratory Data Analysis and Statistical Analysis

## Project Overview

This project performs Exploratory Data Analysis (EDA) and statistical analysis on retail transaction data using Python.

The main goal is to understand retail sales patterns, revenue distribution, transaction behaviour, relationships between numerical variables, and monthly revenue trends.

## Project Objectives

- Understand the structure of retail transaction data.
- Calculate descriptive statistical measures.
- Analyze data distributions.
- Study relationships between numerical variables.
- Perform univariate, bivariate, and multivariate analysis.
- Conduct hypothesis testing.
- Generate visualizations and statistical result files.

## Dataset Information

- **Dataset:** Retail Transaction Dataset
- **Total Records:** 1,033,031
- **Total Columns:** 13
- **Data Source:** Cleaned dataset from the previous Retail Data Analysis and Preprocessing project.

### Important Columns

| Column | Description |
|---|---|
| Invoice | Invoice number |
| StockCode | Product code |
| Description | Product description |
| Quantity | Number of products |
| InvoiceDate | Transaction date |
| Price | Product price |
| Customer ID | Customer identification |
| Country | Customer country |
| Transaction Type | Sale, Cancellation or Return |
| Revenue | Quantity × Price |

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Analysis Performed

### 1. Descriptive Statistics
Calculated:
- Mean
- Median
- Mode
- Standard Deviation
- Minimum and Maximum
- Quartiles

### 2. Distribution Analysis
- Quantity distribution
- Price distribution
- Revenue distribution
- Histograms and KDE plots

### 3. Correlation and Covariance Analysis
- Pearson correlation
- Spearman correlation
- Covariance matrix
- Correlation heatmap

### 4. Univariate Analysis
- Transaction type distribution
- Country-wise transaction counts
- Quantity and price summaries

### 5. Bivariate Analysis
- Country-wise revenue comparison
- Revenue by transaction type
- Quantity and price relationship

### 6. Multivariate Analysis
- Country and transaction type revenue comparison
- Monthly revenue trend
- Heatmap visualization

### 7. Hypothesis Testing
Applied the Mann-Whitney U test to compare UK and non-UK invoice revenue distributions.

**Hypotheses:**

- H0: UK and non-UK invoice revenue distributions are equal.
- H1: UK and non-UK invoice revenue distributions are different.

**Result:**

- UK invoices: 36,535
- Non-UK invoices: 3,542
- UK median invoice revenue: 296.1
- Non-UK median invoice revenue: 450.5
- P-value: 1.25988 × 10⁻¹⁷⁶

**Conclusion:** The null hypothesis was rejected because the p-value was below 0.05. There is a statistically significant difference between the two invoice revenue distributions.

## Key Findings

1. The dataset contains 1,033,031 retail transaction records.
2. Sale transactions represent the majority of records.
3. United Kingdom has the highest transaction count and revenue.
4. Quantity and revenue show a strong positive Pearson correlation of approximately 0.797.
5. November 2011 recorded the highest monthly revenue in the analyzed period.
6. The hypothesis test identified a statistically significant difference between UK and non-UK invoice revenue distributions.

## Project Structure

```text
Retail_EDA_Statistics/
│
├── main.py
├── requirements.txt
│
└── output/
    ├── correlation_heatmap.png
    ├── correlation_matrix.csv
    ├── country_distribution.png
    ├── country_revenue.png
    ├── country_transaction_heatmap.png
    ├── country_transaction_revenue.csv
    ├── covariance_matrix.csv
    ├── monthly_revenue_trend.png
    ├── price_distribution.png
    ├── quantity_distribution.png
    ├── quantity_price_scatter.png
    ├── revenue_distribution.png
    ├── spearman_correlation.csv
    ├── transaction_revenue.png
    └── transaction_type.png
```

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/maddulurilokeshkumar2508-lgtm/Retail_EDA_Statistics.git
```

### Step 2: Open the Project Folder

```bash
cd Retail_EDA_Statistics
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Configure Dataset Path

Place the cleaned `retail_cleaned.csv` dataset in the location expected by `DATA_PATH` in `main.py`, or update that path to match your local dataset location.

### Step 5: Run the Project

```bash
python main.py
```

The analysis results, charts, and CSV files are saved in the `output` folder.

## Conclusion

This project demonstrates the application of Python for retail data exploration, statistical analysis, and data visualization. It helps identify sales patterns, revenue relationships, country-wise performance, and differences in invoice revenue distributions.

## Author

**Lokesh Kumar Madduluri**

GitHub: [maddulurilokeshkumar2508-lgtm](https://github.com/maddulurilokeshkumar2508-lgtm)

## Project Status

Completed – Exploratory Data Analysis and Statistical Analysis.

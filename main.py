
from pathlib import Path
import pandas as pd

# Dataset location from Task 2
DATA_PATH = (
    Path.home()
    / "OneDrive"
    / "Desktop"
    / "Retail_Data_Preprocessing"
    / "data"
    / "processed"
    / "retail_cleaned.csv"
)

# Load dataset
def load_data():

    if not DATA_PATH.exists():
        print("Dataset file not found!")
        print("Check the Task 2 project folder.")
        return None

    df = pd.read_csv(DATA_PATH)

    print("\n===== RETAIL DATASET =====")

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nDataset Information:")
    df.info()

    return df

# =====================================
# DESCRIPTIVE STATISTICS
# =====================================

def descriptive_statistics(df):

    print("\n===== DESCRIPTIVE STATISTICS =====")

    numerical_columns = ["Quantity", "Price", "Revenue"]

    # Basic statistical summary
    print("\nStatistical Summary:")
    print(df[numerical_columns].describe())

    # Mean
    print("\nMean:")
    print(df[numerical_columns].mean())

    # Median
    print("\nMedian:")
    print(df[numerical_columns].median())

    # Mode
    print("\nMode:")
    print(df[numerical_columns].mode().iloc[0])

    # Standard Deviation
    print("\nStandard Deviation:")
    print(df[numerical_columns].std())

    print("\nDescriptive Statistics Completed!")

# =====================================
# DISTRIBUTION ANALYSIS
# =====================================

def distribution_analysis(df):

    print("\n===== DISTRIBUTION ANALYSIS =====")

    import matplotlib.pyplot as plt
    import seaborn as sns

    output_folder = Path(__file__).resolve().parent / "output"
    output_folder.mkdir(exist_ok=True)

    # Quantity Distribution
    plt.figure(figsize=(8, 5))
    quantity_data = df.loc[df["Quantity"] > 0, "Quantity"]
    quantity_limit = quantity_data.quantile(0.99)

    sns.histplot(
        quantity_data[quantity_data <= quantity_limit],
        bins=50,
        kde=True
    )

    plt.title("Quantity Distribution")
    plt.xlabel("Quantity")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_folder / "quantity_distribution.png")
    plt.close()

    # Price Distribution
    plt.figure(figsize=(8, 5))
    price_data = df.loc[df["Price"] > 0, "Price"]
    price_limit = price_data.quantile(0.99)

    sns.histplot(
        price_data[price_data <= price_limit],
        bins=50,
        kde=True
    )

    plt.title("Price Distribution")
    plt.xlabel("Price")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_folder / "price_distribution.png")
    plt.close()

    # Revenue Distribution
    plt.figure(figsize=(8, 5))
    revenue_data = df["Revenue"]
    lower = revenue_data.quantile(0.01)
    upper = revenue_data.quantile(0.99)

    sns.histplot(
        revenue_data[(revenue_data >= lower) & (revenue_data <= upper)],
        bins=50,
        kde=True
    )

    plt.title("Revenue Distribution")
    plt.xlabel("Revenue")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_folder / "revenue_distribution.png")
    plt.close()

    print("Three distribution graphs created successfully!")
    print("Graphs saved in the output folder.")

# =====================================
# CORRELATION AND COVARIANCE ANALYSIS
# =====================================

def correlation_covariance_analysis(df):

    print("\n===== CORRELATION ANALYSIS =====")

    numerical_data = df[["Quantity", "Price", "Revenue"]]

    # Pearson Correlation
    correlation = numerical_data.corr(method="pearson")

    print("\nCorrelation Matrix:")
    print(correlation)

    # Covariance
    covariance = numerical_data.cov()

    print("\nCovariance Matrix:")
    print(covariance)

    # Spearman Correlation
    spearman = numerical_data.corr(method="spearman")

    print("\nSpearman Correlation:")
    print(spearman)

    # Save results
    output_folder = Path(__file__).resolve().parent / "output"

    correlation.to_csv(output_folder / "correlation_matrix.csv")
    covariance.to_csv(output_folder / "covariance_matrix.csv")
    spearman.to_csv(output_folder / "spearman_correlation.csv")

    # Correlation Heatmap
    import matplotlib.pyplot as plt
    import seaborn as sns

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()

    plt.savefig(output_folder / "correlation_heatmap.png")
    plt.close()

    print("\nCorrelation and Covariance Analysis Completed!")
    print("Results and heatmap saved in output folder.")

# =====================================
# UNIVARIATE ANALYSIS
# =====================================

def univariate_analysis(df):

    print("\n===== UNIVARIATE ANALYSIS =====")

    output_folder = Path(__file__).resolve().parent / "output"

    # Transaction Type
    print("\nTransaction Type Counts:")
    print(df["Transaction Type"].value_counts())

    # Country
    print("\nTop 10 Countries:")
    print(df["Country"].value_counts().head(10))

    # Quantity
    print("\nQuantity Summary:")
    print(df["Quantity"].describe())

    # Price
    print("\nPrice Summary:")
    print(df["Price"].describe())

    import matplotlib.pyplot as plt
    import seaborn as sns

    # Transaction Type Chart
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="Transaction Type")
    plt.title("Transaction Type Distribution")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(output_folder / "transaction_type.png")
    plt.close()

    # Top 10 Countries Chart
    plt.figure(figsize=(10, 6))
    df["Country"].value_counts().head(10).plot(kind="bar")
    plt.title("Top 10 Countries by Transactions")
    plt.xlabel("Country")
    plt.ylabel("Number of Records")
    plt.tight_layout()
    plt.savefig(output_folder / "country_distribution.png")
    plt.close()

    print("\nUnivariate Analysis Completed!")

# =====================================
# BIVARIATE ANALYSIS
# =====================================

def bivariate_analysis(df):

    print("\n===== BIVARIATE ANALYSIS =====")

    import matplotlib.pyplot as plt
    import seaborn as sns

    output_folder = Path(__file__).resolve().parent / "output"

    # Country and Revenue
    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\nTop 10 Countries by Revenue:")
    print(country_revenue)

    plt.figure(figsize=(10, 6))
    country_revenue.plot(kind="bar")
    plt.title("Top 10 Countries by Revenue")
    plt.xlabel("Country")
    plt.ylabel("Total Revenue")
    plt.tight_layout()
    plt.savefig(output_folder / "country_revenue.png")
    plt.close()

    # Transaction Type and Revenue
    transaction_revenue = (
        df.groupby("Transaction Type")["Revenue"]
        .sum()
    )

    print("\nRevenue by Transaction Type:")
    print(transaction_revenue)

    plt.figure(figsize=(8, 5))
    transaction_revenue.plot(kind="bar")
    plt.title("Revenue by Transaction Type")
    plt.xlabel("Transaction Type")
    plt.ylabel("Total Revenue")
    plt.tight_layout()
    plt.savefig(output_folder / "transaction_revenue.png")
    plt.close()

    # Quantity and Price
    sample_data = df.sample(
        n=min(5000, len(df)),
        random_state=42
    )

    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=sample_data,
        x="Quantity",
        y="Price",
        alpha=0.4
    )
    plt.title("Relationship Between Quantity and Price")
    plt.tight_layout()
    plt.savefig(output_folder / "quantity_price_scatter.png")
    plt.close()

    print("\nBivariate Analysis Completed!")
    print("Charts saved in output folder.")





# =====================================
# MAIN PROGRAM
# =====================================




def multivariate_analysis(df):
    print("\n===== MULTIVARIATE ANALYSIS =====")

    import matplotlib.pyplot as plt
    import seaborn as sns

    output_folder = Path(__file__).resolve().parent / "output"

    # Country, Transaction Type and Revenue
    top_countries = (
        df.groupby("Country")["Revenue"]
        .sum()
        .nlargest(10)
        .index
    )

    country_transaction = pd.pivot_table(
        df[df["Country"].isin(top_countries)],
        values="Revenue",
        index="Country",
        columns="Transaction Type",
        aggfunc="sum",
        fill_value=0
    )

    print("\nRevenue by Country and Transaction Type:")
    print(country_transaction)

    country_transaction.to_csv(
        output_folder / "country_transaction_revenue.csv"
    )

    plt.figure(figsize=(10, 6))
    sns.heatmap(
        country_transaction,
        annot=True,
        fmt=".0f",
        cmap="YlGnBu"
    )
    plt.title("Revenue by Country and Transaction Type")
    plt.tight_layout()
    plt.savefig(output_folder / "country_transaction_heatmap.png")
    plt.close()

    # Monthly Revenue Trend
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    )

    monthly_revenue = (
        df.dropna(subset=["InvoiceDate"])
        .groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
        .sum()
    )

    print("\nMonthly Revenue:")
    print(monthly_revenue)

    plt.figure(figsize=(12, 5))
    monthly_revenue.plot(kind="line", marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_folder / "monthly_revenue_trend.png")
    plt.close()

    print("\nMultivariate Analysis Completed!")
    print("Charts and results saved in output folder.")

# =====================================
# HYPOTHESIS TESTING
# =====================================

def hypothesis_testing(df):

    print("\n===== HYPOTHESIS TESTING =====")

    from scipy.stats import mannwhitneyu

    # Consider only valid sales
    sales = df[
        (df["Transaction Type"] == "Sale") &
        (df["Revenue"] > 0)
    ].copy()

    # Calculate total revenue for each invoice
    invoice_revenue = (
        sales.groupby(["Invoice", "Country"])["Revenue"]
        .sum()
        .reset_index()
    )

    # Divide into UK and non-UK groups
    uk_revenue = invoice_revenue[
        invoice_revenue["Country"] == "United Kingdom"
    ]["Revenue"]

    other_revenue = invoice_revenue[
        invoice_revenue["Country"] != "United Kingdom"
    ]["Revenue"]

    # Hypothesis statements
    print("\nH0: UK and non-UK invoice revenue distributions are equal.")
    print("H1: UK and non-UK invoice revenue distributions are different.")

    # Perform Mann-Whitney U test
    statistic, p_value = mannwhitneyu(
        uk_revenue,
        other_revenue,
        alternative="two-sided"
    )

    print("\nUK Invoices:", len(uk_revenue))
    print("Non-UK Invoices:", len(other_revenue))

    print("\nUK Median Revenue:", uk_revenue.median())
    print("Non-UK Median Revenue:", other_revenue.median())

    print("\nMann-Whitney U Statistic:", statistic)
    print("P-value:", p_value)

    # Interpret the result
    if p_value < 0.05:
        print("\nResult: Reject the Null Hypothesis.")
        print("There is a statistically significant difference.")
    else:
        print("\nResult: Fail to Reject the Null Hypothesis.")
        print("There is no statistically significant difference.")

    print("\nHypothesis Testing Completed!")


if __name__ == "__main__":

    data = load_data()

    if data is not None:
        descriptive_statistics(data)
        distribution_analysis(data)
        correlation_covariance_analysis(data)
        univariate_analysis(data)
        bivariate_analysis(data)
        multivariate_analysis(data)
        hypothesis_testing(data)
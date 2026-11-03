from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path("orders.csv")
CHRT_DIR = Path("charts")

def load_orders():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"{DATA_FILE} not found.")
    return pd.read_csv(DATA_FILE)

def save_charts(revenue_by_product, revenue_by_month):
    CHRT_DIR.mkdir(exist_ok=True)

    ax = revenue_by_product.plot(
        kind="bar",
        title="Revenue by Product",
        color="royalblue",
    )
    ax.set_xlabel("Product")
    ax.set_ylabel("Revenue (USD)")
    plt.tight_layout()
    plt.savefig(CHRT_DIR / "revenue_by_product.png")
    plt.close()

    ax = revenue_by_month.plot(
        kind="line",
        marker="o",
        title="Monthly Revenue",
        color="darkorange",
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (USD)")
    plt.tight_layout()
    plt.savefig(CHRT_DIR / "monthly_revenue.png")
    plt.close()


def main():
    df = load_orders()

    print("Original shape:", df.shape)
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nDuplicate rows:", df.duplicated().sum())

    # Remove exact duplicate rows.
    df = df.drop_duplicates()

    # Convert date and numeric columns to the correct types.
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # Remove rows missing essential information.
    required_columns = [
        "order_id",
        "customer",
        "product",
        "quantity",
        "unit_price",
        "order_date",
    ]
    df = df.dropna(subset=required_columns)

    # Remove impossible or invalid order values.
    df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]

    print("\nCleaned shape:", df.shape)
    print("\nData types:")
    print(df.dtypes)
        # Calculate revenue for each order.
    df["revenue"] = df["quantity"] * df["unit_price"]

    total_revenue = df["revenue"].sum()
    order_count = df["order_id"].nunique()
    customer_count = df["customer"].nunique()
    average_order_value = df["revenue"].mean()

    revenue_by_product = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    revenue_by_month = (
        df.assign(month=df["order_date"].dt.to_period("M"))
        .groupby("month")["revenue"]
        .sum()
        .sort_index()
    )

    top_customers = (
        df.groupby("customer")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    repeat_customers = (
        df.groupby("customer")["order_id"]
        .nunique()
        .loc[lambda order_counts: order_counts > 1]
        .sort_values(ascending=False)
    )

    print(f"\nTotal revenue: ${total_revenue:,.2f}")
    print(f"Orders: {order_count}")
    print(f"Unique customers: {customer_count}")
    print(f"Average order value: ${average_order_value:,.2f}")

    print("\nRevenue by product:")
    print(revenue_by_product.round(2))

    print("\nRevenue by month:")
    print(revenue_by_month.round(2))

    print("\nTop customers:")
    print(top_customers.round(2))

    print("\nRepeat customers:")
    print(repeat_customers)
    save_charts(revenue_by_product, revenue_by_month)




if __name__ == "__main__":
    main()
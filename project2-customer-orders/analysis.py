from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path("orders.csv")
CHRT_DIR = Path("charts")

def load_orders():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"{DATA_FILE} not found.")
    return pd.read_csv(DATA_FILE)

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



if __name__ == "__main__":
    main()
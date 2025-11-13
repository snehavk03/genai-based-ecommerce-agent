import pandas as pd
import os

def load_data():
    data_dir = "data"

    # Ensure folder exists
    if not os.path.exists(data_dir):
        raise FileNotFoundError("❌ 'data' folder not found. Please create one and add CSV files.")

    # Required files
    required_files = [
        "olist_orders_dataset.csv",
        "olist_order_items_dataset.csv",
        "olist_products_dataset.csv"
    ]

    # Verify all files exist
    for f in required_files:
        file_path = os.path.join(data_dir, f)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"❌ Missing file: {f} in 'data' folder.")

    # Load data
    orders = pd.read_csv(os.path.join(data_dir, "olist_orders_dataset.csv"))
    items = pd.read_csv(os.path.join(data_dir, "olist_order_items_dataset.csv"))
    products = pd.read_csv(os.path.join(data_dir, "olist_products_dataset.csv"))

    # Merge datasets
    df = orders.merge(items, on='order_id', how='left').merge(products, on='product_id', how='left')
    df = df.dropna(subset=['order_id'])

    return df

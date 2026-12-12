from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
rows = 2000

products = {
    "Laptop": ("Electronics", 55000),
    "Mobile": ("Electronics", 22000),
    "Tablet": ("Electronics", 28000),
    "Chair": ("Furniture", 4500),
    "Desk": ("Furniture", 12000),
    "Sofa": ("Furniture", 35000)
}

product = rng.choice(list(products), rows)
quantity = rng.integers(1, 11, rows)

category = [products[p][0] for p in product]
base_price = np.array([products[p][1] for p in product])

unit_price = (
    base_price * rng.uniform(0.85, 1.15, rows)
).round(2)

df = pd.DataFrame({
    "order_id": [f"ORD-{i:05d}" for i in range(1, rows + 1)],
    "city": rng.choice([
        "Mumbai", "Delhi", "Bengaluru",
        "Chennai", "Hyderabad", "Pune"
    ], rows),
    "category": category,
    "product": product,
    "quantity": quantity,
    "unit_price": unit_price,
    "amount": (quantity * unit_price).round(2)
})

output = DATA_DIR / "sales.csv"
df.to_csv(output, index=False)

print("DATASET GENERATED SUCCESSFULLY")
print("=" * 50)
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Missing values:", df.isna().sum().sum())
print("Duplicate IDs:", df.order_id.duplicated().sum())
print("Total revenue:", round(df.amount.sum(), 2))
print("Saved:", output)
print(df.head().to_string(index=False))

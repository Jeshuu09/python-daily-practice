
import pandas as pd

# Sample sales data
data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Mouse"],
    "Quantity": [2, 10, 5, 3, 8],
    "Price": [50000, 500, 1500, 12000, 500]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate total sales for each entry
df["Total Sales"] = df["Quantity"] * df["Price"]

print("SALES REPORT")
print(df)

# Calculate overall revenue
total_revenue = df["Total Sales"].sum()
print("\nTotal Revenue:", total_revenue)

# Find the highest sales entry
best_sale = df.loc[df["Total Sales"].idxmax()]

print("\nHighest Sales Entry:")
print(best_sale)

# Filter sales above 5000
print("\nSales Above 5000:")
print(df[df["Total Sales"] > 5000])

# Group sales by product
print("\nProduct-wise Revenue:")
print(df.groupby("Product")["Total Sales"].sum())

# Sort by revenue
print("\nSales Sorted by Revenue:")
print(df.sort_values(by="Total Sales", ascending=False))

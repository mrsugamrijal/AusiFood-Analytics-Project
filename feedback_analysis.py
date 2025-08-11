# ==================================================
# 1. Install and Import Required Libraries
# ==================================================
!pip -q install pandas openpyxl  # Run only if required

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==================================================
# 2. Load Dataset
# ==================================================
xlsx_path = Path("/Users/sugamrijal/Desktop/Test/Food_dataset.xlsx")
df = pd.read_excel(xlsx_path)

# Initial preview
print("\n--- Dataset Preview ---")
print(df.head())

print("\n--- Dataset Info ---")
df.info()

print("\nShape of dataset:", df.shape)
print("\nColumn names:", df.columns)

# ==================================================
# 3. Profit Analysis
# ==================================================
# Remove leading/trailing spaces in column names
df.columns = df.columns.str.strip()

# Create 'Profit' column
df['Profit'] = df['total sales'] - df['total cost']

# Profit by year
profit_per_year = df.groupby('Year')['Profit'].sum().reset_index()
print("\nTotal Profit Per Year:\n", profit_per_year)

# Profit by supplier location
profit_by_state = df.groupby('suplier location')['Profit'].sum().reset_index()
print("\nTotal Profit by State:\n", profit_by_state)

# ==================================================
# 4. Monthly Sales by State
# ==================================================
monthly_sales_by_state = (
    df.groupby(['suplier location', 'Month Name'])['total sales']
    .sum()
    .reset_index()
    .sort_values(by=['suplier location', 'Month Name'])
)
print("\nMonthly Sales by State:\n", monthly_sales_by_state)

# ==================================================
# 5. Top Selling Items (2017 & 2021)
# ==================================================
def plot_top_items(year, top_n=10):
    data_year = df[df['Year'] == year]
    top_items = (
        data_year.groupby('Item')['Item sold']
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    plt.figure(figsize=(12, 6))
    plt.bar(top_items['Item'][:top_n], top_items['Item sold'][:top_n])
    plt.xticks(rotation=45)
    plt.title(f"Top {top_n} Items Sold in {year}")
    plt.xlabel("Item")
    plt.ylabel("Quantity Sold")
    plt.tight_layout()
    plt.show()

plot_top_items(2017)
plot_top_items(2021)

# ==================================================
# 6. Product Feedback Analysis
# ==================================================
total_feedback = df["product feedback"].value_counts()
print("\nTotal Product Feedback:\n", total_feedback)

# Map feedback to sentiment categories
df["product feedback"] = df["product feedback"].astype(str).str.strip().str.lower()
feedback_map = {
    "strongly agree": "Positive",
    "agree": "Positive",
    "disagree": "Negative",
    "strongly disagree": "Negative",
    "extremely poor": "Negative"
}

feedback_summary = (
    df["product feedback"]
    .map(feedback_map)
    .value_counts()
)

# Plot feedback summary
feedback_summary.plot(kind='bar', color=['green', 'red'])
plt.title("Product Feedback Summary")
plt.ylabel("Number of Responses")
plt.xlabel("Category")
plt.xticks(rotation=0)
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# Positive feedback by location
positive_feedback_values = ["agree", "strongly agree"]
positive_df = df[df["product feedback"].isin(positive_feedback_values)]
positive_by_location = positive_df["suplier location"].value_counts()

print("\nPositive Feedback by Location:\n", positive_by_location)

positive_by_location.plot(kind="bar", color="green")
plt.title("Positive Product Feedback by Supplier Location")
plt.xlabel("Location")
plt.ylabel("Number of Positive Feedbacks")
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# ==================================================
# 7. Price Comparison by State (Heatmap)
# ==================================================
df_cleaned = df.dropna(subset=["Item", "suplier location", "sold price"])

avg_price_pivot = (
    df_cleaned.pivot_table(
        index="Item",
        columns="suplier location",
        values="sold price",
        aggfunc="mean"
    )
    .round(2)
)

plt.figure(figsize=(12, 8))
sns.heatmap(avg_price_pivot, cmap="coolwarm", annot=True, fmt=".2f", linewidths=0.5)
plt.title("Average Product Price by State")
plt.xlabel("State")
plt.ylabel("Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

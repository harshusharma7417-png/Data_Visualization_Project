import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv(
    r"C:\Users\User\OneDrive\Desktop\Sample - Superstore.csv.zip",
    compression="zip",
    encoding="latin1"
)

print(df.head())
print(df.shape)

print("Total Sales =", df["Sales"].sum())
print("Total Profit =", df["Profit"].sum())
print("Total Orders =", df["Order ID"].nunique())

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("visuals/sales_by_category.png")
plt.show()

plt.figure(figsize=(8,5))

sns.barplot(
    data=df,
    x="Category",
    y="Profit",
    estimator=sum
)

plt.title("Profit by Category")

plt.savefig("visuals/profit_by_category.png")

plt.show()

top_states = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

sns.barplot(
    x=top_states.values,
    y=top_states.index
)

plt.title("Top 10 States by Sales")

plt.savefig("visuals/top_states.png")

plt.show()

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12,5))

monthly_sales.plot()

plt.title("Monthly Sales Trend")

plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("visuals/monthly_sales.png")

plt.show()
plt.figure(figsize=(8,5))

sns.scatterplot(
    data=df,
    x="Discount",
    y="Profit"
)

plt.title("Discount vs Profit")

plt.savefig("visuals/discount_profit.png")

plt.show()

plt.figure(figsize=(8,5))

sns.heatmap(
    df[["Sales","Profit","Discount","Quantity"]].corr(),
    annot=True
)

plt.title("Correlation Heatmap")

plt.savefig("visuals/heatmap.png")

plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/data.csv")

# Show data
print("First 5 rows:")
print(df.head())

# Basic info
print("\nDataset Info:")
print(df.info())

# Basic statistics
print("\nStatistics:")
print(df.describe())

# Calculate average
print("\nAverage Sales:", df["Sales"].mean())

# =====================
# Bar Chart
# =====================
df.groupby("Category")["Sales"].sum().plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.savefig("output/bar_chart.png")
plt.show()

# =====================
# Scatter Plot
# =====================
plt.scatter(df["Advertising"], df["Sales"])

plt.title("Advertising vs Sales")
plt.xlabel("Advertising")
plt.ylabel("Sales")

plt.savefig("output/scatter_plot.png")
plt.show()

# =====================
# Heatmap
# =====================
correlation = df.corr(numeric_only=True)

sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.savefig("output/heatmap.png")
plt.show()
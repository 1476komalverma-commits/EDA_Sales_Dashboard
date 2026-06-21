import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Data
df = pd.read_csv(
    "superstore_200_records.csv"
)

# Remove duplicates
df = df.drop_duplicates()

# -------------------
# Sales Distribution
# -------------------

plt.figure(figsize=(10,6))

sns.histplot(
    df["Sales"],
    bins=20
)

plt.title(
    "Sales Distribution"
)

plt.show()

# -------------------
# Category Analysis
# -------------------

plt.figure(figsize=(10,6))

sns.barplot(
    data=df,
    x="Category",
    y="Sales"
)

plt.title(
    "Sales by Category"
)

plt.show()

# -------------------
# Region Analysis
# -------------------

plt.figure(figsize=(10,6))

(
df
.groupby(
"Region"
)
["Sales"]
.sum()
.plot(
kind="bar"
)
)

plt.title(
"Region Sales"
)

plt.show()

# -------------------
# Correlation
# -------------------

plt.figure(figsize=(10,8))

sns.heatmap(
df.corr(
numeric_only=True
),
annot=True
)

plt.title(
"Correlation Matrix"
)

plt.show()

# -------------------
# Profit Analysis
# -------------------

plt.figure(figsize=(10,6))

sns.boxplot(
x=df["Profit"]
)

plt.title(
"Profit Outliers"
)

plt.show()

# Save Clean Data
df.to_csv(
"cleaned_superstore.csv",
index=False
)
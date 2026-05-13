import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Program Started")

# load dataset
data = pd.read_csv("train.csv")
data = data.head(1000)

# show first rows
print(data.head())

# graph
plt.figure(figsize=(10,5))

sns.barplot(
    x="Store",
    y="Weekly_Sales",
    data=data
)

plt.title("Store Sales")
plt.xticks(rotation=90)

plt.show()


# checking dataset information
print(data.info())

# checking missing values
print(data.isnull().sum())

# average weekly sales
print("Average Sales")
print(data["Weekly_Sales"].mean())

# highest sales
print("Maximum Sales")
print(data["Weekly_Sales"].max())

# graph for store sales
plt.figure(figsize=(10,5))

sns.barplot(
    x="Store",
    y="Weekly_Sales",
    data=data
)

plt.title("Store Wise Sales")
plt.xticks(rotation=90)

plt.show()

# store sales graph
plt.figure(figsize=(10,5))

sns.barplot(
    x="Store",
    y="Weekly_Sales",
    data=data
)

plt.title("Store Wise Sales")
plt.xticks(rotation=90)

plt.show()


# sales trend graph
plt.figure(figsize=(12,5))

sns.lineplot(
    x="Date",
    y="Weekly_Sales",
    data=data
)

plt.title("Weekly Sales Trend")
plt.xticks(rotation=90)

plt.show()

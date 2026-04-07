import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Housing.csv")

print(df.head())

plt.figure(figsize=(8,5))
sns.histplot(df['price'], bins=30)
plt.title("Distribution of House Prices")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(x=df['sqft_living'], y=df['price'])
plt.title("Price vs Living Area")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x=df['bedrooms'], y=df['price'])
plt.title("Price by Bedrooms")
plt.show()

corr = df.corr(numeric_only=True)

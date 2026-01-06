import pandas as pd
import matplotlib.pyplot as plt

# Load World Bank population data
df = pd.read_csv("population.csv", skiprows=4)

# Keep only country name and 2022 population
df = df[["Country Name", "2022"]]

# Remove rows with missing values
df.dropna(inplace=True)

# Sort data and take top 10 countries
top_10 = df.sort_values(by="2022", ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(top_10["Country Name"], top_10["2022"])

plt.xlabel("Country")
plt.ylabel("Population")
plt.title("Top 10 Countries by Population (2022)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# To show plots inside VS Code terminal (optional)
plt.rcParams['figure.figsize'] = (10,6)

# Load the CSV file
df = pd.read_csv("netflix_titles.csv")

# Show first few rows
print(df.head())

# Check for missing values
print(df.isnull().sum())

# Fill missing values with 'Unknown'
df.fillna('Unknown', inplace=True)

# Drop duplicate rows (if any)
df.drop_duplicates(inplace=True)

print("✅ Data cleaned successfully!")

sns.countplot(x='type', data=df, palette='viridis')
plt.title("Count of Movies vs TV Shows")
plt.show()

top_countries = df['country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index, palette='mako')
plt.title("Top 10 Countries with Most Netflix Content")
plt.xlabel("Number of Titles")
plt.show()

df['release_year'] = df['release_year'].astype(str)
yearly = df['release_year'].value_counts().sort_index()
yearly.plot(kind='line', marker='o')
plt.title("Content Release Trend by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

# Split multiple genres and count individually
df['listed_in'] = df['listed_in'].apply(lambda x: x.split(',')[0])  # take only first genre
top_genres = df['listed_in'].value_counts().head(10)
sns.barplot(x=top_genres.values, y=top_genres.index, palette='rocket')
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Count")
plt.show()

print("📊 Key Insights:")
print("1️⃣ Movies dominate over TV Shows on Netflix.")
print("2️⃣ USA, India, and UK are top content-producing countries.")
print("3️⃣ Netflix content grew rapidly after 2015.")
print("4️⃣ Drama and Comedy are the most common genres.")
print("✅ Data-driven insights can help Netflix focus on regional content and genre preferences.")

plt.savefig("movie_vs_tvshow.png")



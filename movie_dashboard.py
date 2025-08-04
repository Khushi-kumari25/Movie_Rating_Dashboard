import pandas as pd

# CSV file ko load karo
df = pd.read_csv("movies.csv")

# Data ka basic info dekho
print("---- Data Info ----")
print(df.info())

# Top 5 rows dekho
print("\n---- Top 5 Movies ----")
print(df.head())

# Missing values check karo
print("\n---- Missing Values ----")
print(df.isnull().sum())

# Agar missing values milti hain to unko hata do
df.dropna(inplace=True)


# 1. Movie Table
movie_table = df[['Title', 'Rating']]
print("\n---- Movie Table (Title & Rating) ----")
print(movie_table)

# 2. Avg Rating per Genre
genre_rating = df.groupby('Genre')['Rating'].mean().sort_values(ascending=False)
print("\n---- Average Rating per Genre ----")
print(genre_rating)

# 3. Movie Count by Genre
genre_count = df['Genre'].value_counts()
print("\n---- Movie Count by Genre ----")
print(genre_count)

# 4. Top 5 Movies
top5 = df.sort_values(by='Rating', ascending=False).head(5)
print("\n---- Top 5 Highest-Rated Movies ----")
print(top5[['Title', 'Genre', 'Rating']])

# Cleaned data ka shape print karo
print(f"\n---- Cleaned Data Shape: {df.shape} ----")
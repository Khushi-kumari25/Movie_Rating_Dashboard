import pandas as pd
import streamlit as st
import plotly.express as px

# Title
st.title("🎬 Movie Ratings Dashboard")

# Load CSV
df = pd.read_csv("movies.csv")
df.dropna(inplace=True)

# Fix column name if needed
df.rename(columns={"Titele": "Title"}, inplace=True)  # in case old file used

# Table: Title & Rating
st.subheader("📋 Movie Table (Title & Rating)")
st.dataframe(df[['Title', 'Rating']])

# Bar Chart: Avg. rating per genre
st.subheader("📊 Average Rating per Genre")
genre_rating = df.groupby('Genre')['Rating'].mean().sort_values(ascending=False)
st.bar_chart(genre_rating)

# Pie Chart: Movie Count by Genre
st.subheader("🧁 Movie Count by Genre")
genre_count = df['Genre'].value_counts()
fig = px.pie(values=genre_count.values, names=genre_count.index, title="Movies by Genre")
st.plotly_chart(fig)

# Top 5 Highest-Rated Movies
st.subheader("🏆 Top 5 Highest-Rated Movies")
top5 = df.sort_values(by='Rating', ascending=False).head(5)
st.table(top5[['Title', 'Genre', 'Rating']])

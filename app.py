
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
df = pd.read_csv("metadata.csv")
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers dataset")

# Year filter
years = st.slider("Select year range", 2015, 2023, (2019, 2021))
df_filtered = df[(df['year'] >= years[0]) & (df['year'] <= years[1])]

# Show sample data
st.write("Sample Data", df_filtered.head())

# Publications by year
st.subheader("Publications Over Time")
year_counts = df_filtered['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("Top Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# WordCloud
st.subheader("Word Cloud of Titles")
titles = " ".join(df_filtered['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)
st.image(wordcloud.to_array())

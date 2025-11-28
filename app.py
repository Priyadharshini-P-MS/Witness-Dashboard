import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

# Load data
df = pd.read_csv("WitnessArchive_ICEChicago_EmotionUpdated.csv")

st.title("📊 Witness Archive: ICE Raid Narratives in Chicago")

# Emotion distribution
st.header("Emotion Distribution")
emotion_counts = df['emotion'].value_counts().reset_index()
emotion_counts.columns = ['emotion', 'count']
fig1 = px.pie(emotion_counts, names='emotion', values='count', title="Emotion Distribution")
st.plotly_chart(fig1, use_container_width=True)

# Theme distribution
st.header("Theme Distribution")
theme_counts = df['theme'].value_counts().reset_index()
theme_counts.columns = ['theme', 'count']
fig2 = px.bar(theme_counts, x='theme', y='count', title="Theme Frequencies")
st.plotly_chart(fig2, use_container_width=True)

# Article Table
st.header("Narrative Explorer")
st.dataframe(df[['title', 'source', 'date', 'emotion', 'theme', 'url']])
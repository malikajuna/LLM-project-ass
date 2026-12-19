import streamlit as st
import groq as Groq

st.set_page_config(page_title="myapp_llm", layout="centered")
st.title("AI Interview Assistant")
st.caption("Launched by Sukanya B")
st.caption("This application generates generates Question and answer for interview")
role=st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer" ])
role=st.selectbox("Difficulty",["Beginer","Advanced","Intermediate"])

import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm", layout="centered")
st.title("AI Interview Assistant")
st.caption("Launched by Sukanya B")
st.sidebar.title("Menu")

page = st.sidebar.radio(
    "Choose Page",
    ["🏠 Page Info", "👤 Profile"]
)

if page == "🏠 Page Info":
    st.title("AI Interview Assistant")

    st.subheader("About This Application")

    st.write("""
    AI Interview Assistant is an AI-powered web application
    designed to help students and job seekers prepare for
    technical interviews.

    This application generates frequently asked interview
    questions along with their answers based on the selected
    job role and difficulty level.

    ### Features:
    - Supports multiple technical job roles.
    - Provides Beginner, Intermediate and Advanced levels.
    - Generates interview questions and answers.
    - Allows users to select the number of questions.
    - Uses different AI models to generate responses.

    ### Technologies Used:
    - Python
    - Streamlit
    -…
elif page == "👤 Profile":
    st.title("Student Profile")
    st.write("Name: Ranjitha P")
    st.write("Project: AI Interview Assistant")
st.caption("This application generates generates Question and answer for interview")
role=st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer" ])
difficulty=st.selectbox("Difficulty",["Beginer","Advanced","Intermediate"])
my_model=st.selectbox("Model",["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])

nq=st.slider("Number of Question", 1, 10, 1)
key=st.secrets['GROQ_API_KEY']
key=st.secrets['GROQ_API_KEY']
promt="Give +nq+ Frequently asked Interview Question with Answer for the job role " + role + " with " + difficulty + "difficulty level"
client=Groq(api_key=key)
if st.button("Generate"):
  response=client.chat.completions.create(
    model = my_model,
    messages=[
    {
    "role":"system",
    "content":"you are an expert and experienced Technical Interview"
    },
    {
    "role":"user",
    "content":promt
    }],
    temperature=0.3
  )
  

  st.write(response.choices[0].message.content)
st.caption("Powered by GitHub and Streamlit")

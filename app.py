import streamlit as st

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")
st.write("Smart resume analysis using Generative AI")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a page",
    ["Dashboard", "Upload Resumes", "Job Description", "Screening Results"]
)

if page == "Dashboard":
    st.header("Dashboard")
    st.info("Welcome to the AI Resume Screening System!")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Resumes", "0")
    col2.metric("Candidates Screened", "0")
    col3.metric("Average Match", "0%")

elif page == "Upload Resumes":
    st.header("Upload Candidate Resumes")
    files = st.file_uploader(
        "Upload PDF resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    if files:
        st.success(f"{len(files)} resumes uploaded!")

elif page == "Job Description":
    st.header("Enter Job Requirements")
    job_title = st.text_input("Job Title")
    description = st.text_area("Job Description")
    skills = st.text_input("Required Skills")

    if st.button("Save Requirements"):
        st.success("Job requirements saved for this session!")

elif page == "Screening Results":
    st.header("Screening Results")
    st.info("Candidate analysis will appear here after we connect Gemini.")

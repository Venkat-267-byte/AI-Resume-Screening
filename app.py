
import streamlit as st

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)


# ---------- THEME-AWARE CUSTOM STYLING ----------
st.markdown("""
<style>

/* Main application */
[data-testid="stAppViewContainer"] {
    background-color: var(--background-color);
    color: var(--text-color);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: var(--secondary-background-color);
}

/* Sidebar text follows the selected theme */
[data-testid="stSidebar"] * {
    color: var(--text-color);
}

/* Dashboard metric cards */
[data-testid="stMetric"] {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    padding: 18px;
    border-radius: 12px;
    border: 1px solid var(--text-color);
}

/* Metric labels and values */
[data-testid="stMetric"] label,
[data-testid="stMetricValue"] {
    color: var(--text-color) !important;
}

/* Page spacing */
.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)


# ---------- SESSION DATA ----------
if "resumes" not in st.session_state:
    st.session_state.resumes = []

if "job_title" not in st.session_state:
    st.session_state.job_title = ""

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

if "required_skills" not in st.session_state:
    st.session_state.required_skills = ""

if "experience" not in st.session_state:
    st.session_state.experience = 0

# ---------- SIDEBAR ----------
st.sidebar.title("📄 ResumeAI")
st.sidebar.caption("Intelligent Resume Screening")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Upload Resumes",
        "Job Description",
        "AI Screening",
        "Validation Results",
        "Candidate Reports"
    ]
)

st.sidebar.divider()
st.sidebar.info(
    "AI-powered decision support. "
    "Final hiring decisions remain with humans."
)

# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.title("Resume Screening Dashboard")
    st.caption("Overview of your recruitment screening process")

    c1, c2, c3 = st.columns(3)

    c1.metric("Resumes Uploaded", len(st.session_state.resumes))
    c2.metric("Candidates Screened", 0)
    c3.metric("Average Match Score", "0%")

    st.divider()

    st.subheader("Project Overview")

    st.write(
        "Analyze resumes using Generative AI, "
        "Few-Shot Prompting and Pydantic Validation."
    )

    left, right = st.columns(2)

    with left:
        st.info("📁 Upload PDF resumes and extract candidate details.")

    with right:
        st.info("🎯 Compare candidate profiles with job requirements.")

    st.subheader("Screening Workflow")

    st.write(
        "1. Upload resumes\n"
        "2. Enter job description\n"
        "3. Extract resume information\n"
        "4. Analyze using Gemini and few-shot prompting\n"
        "5. Validate using Pydantic\n"
        "6. Generate candidate reports"
    )

# ---------- UPLOAD RESUMES ----------
elif page == "Upload Resumes":

    st.title("Upload Candidate Resumes")
    st.write("Upload one or multiple PDF resumes.")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.session_state.resumes = uploaded_files

        st.success(f"{len(uploaded_files)} resume(s) selected.")

        for file in uploaded_files:
            st.write(f"📄 {file.name}")

    st.caption("PDF text extraction will be implemented in the next stage.")

# ---------- JOB DESCRIPTION ----------
elif page == "Job Description":

    st.title("Job Description")
    st.write("Enter the requirements for the position.")

    with st.form("job_form"):

        title = st.text_input(
            "Job Title",
            value=st.session_state.job_title
        )

        description = st.text_area(
            "Job Description",
            value=st.session_state.job_description,
            height=180
        )

        skills = st.text_input(
            "Required Technical Skills",
            value=st.session_state.required_skills,
            placeholder="Python, SQL, Machine Learning"
        )

        experience = st.number_input(
            "Required Experience (Years)",
            min_value=0,
            max_value=50,
            value=st.session_state.experience
        )

        submitted = st.form_submit_button("Save Job Requirements")

        if submitted:
            st.session_state.job_title = title
            st.session_state.job_description = description
            st.session_state.required_skills = skills
            st.session_state.experience = experience

            st.success("Job requirements saved successfully!")

# ---------- AI SCREENING ----------
elif page == "AI Screening":

    st.title("AI Resume Screening")

    st.write(
        "Gemini will analyze extracted resume text "
        "using few-shot prompting."
    )

    st.info(
        "The AI extraction engine will be connected "
        "after setting up the Gemini API."
    )

    st.write("Planned extraction fields:")

    st.write("""
    - Candidate name and contact details
    - Education
    - Technical skills
    - Work experience
    - Certifications
    """)

    st.warning("AI screening is not connected yet.")

# ---------- VALIDATION RESULTS ----------
elif page == "Validation Results":

    st.title("Pydantic Validation Results")

    st.write(
        "This section will display structured output "
        "and validation status."
    )

    st.info(
        "Pydantic validation will be implemented "
        "after Gemini integration."
    )

    st.write("Validation checks:")

    st.write("""
    - Required fields
    - Data types
    - Email format
    - Missing information
    - Malformed AI output
    """)

# ---------- CANDIDATE REPORTS ----------
elif page == "Candidate Reports":

    st.title("Candidate Reports")

    st.write(
        "Candidate profiles, indicative match scores "
        "and screening summaries will appear here."
    )

    st.info("No screening reports are available yet.")

    st.caption(
        "Match scores are indicative and must not "
        "be treated as final hiring decisions."
    )

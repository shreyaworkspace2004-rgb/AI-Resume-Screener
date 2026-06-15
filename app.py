import streamlit as st
import pdfplumber
import matplotlib.pyplot as plt
from collections import Counter
import pandas as pd
from fpdf import FPDF

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #F8FBFF, #EAF6FF);
    color: #111827;
}
h1, h2, h3, h4, h5, h6 {
    color: #111827 !important;
    font-weight: bold;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #667EEA, #764BA2);
}
section[data-testid="stSidebar"] * {
    color: white !important;
}
.skill {
    display: inline-block;
    background: linear-gradient(to right, #00C9FF, #92FE9D);
    color: black;
    padding: 8px 15px;
    margin: 5px;
    border-radius: 30px;
    font-weight: bold;
    font-size: 14px;
}
            .resume-skill {
    display: inline-block;
    background: linear-gradient(to right, #FFD700, #FFA500); /* Gold-Orange */
    color: black;
    padding: 8px 15px;
    margin: 5px;
    border-radius: 30px;
    font-weight: bold;
    font-size: 14px;
}

.matched-skill {
    display: inline-block;
    background: linear-gradient(to right, #00FF7F, #32CD32); /* Green shades */
    color: black;
    padding: 8px 15px;
    margin: 5px;
    border-radius: 30px;
    font-weight: bold;
    font-size: 14px;
}

.missing-skill {
    display: inline-block;
    background: linear-gradient(to right, #FF4E50, #F9D423); /* Red-Yellow */
    color: black;
    padding: 8px 15px;
    margin: 5px;
    border-radius: 30px;
    font-weight: bold;
    font-size: 14px;
}

textarea {
    background-color: white !important;
    color: black !important;
    border: 2px solid #667EEA !important;
    border-radius: 15px !important;
    padding: 12px !important;
}
button,
.stButton>button,
[data-testid="stFileUploader"] button {
    background: linear-gradient(to right, #00C9FF, #92FE9D) !important;
    color: black !important;
    font-weight: bold !important;
    border-radius: 12px !important;
    border: none !important;
    padding: 10px 22px !important;
}
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.2);
    border-radius: 15px;
    padding: 10px;
}
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] div {
    color: black !important;
    font-weight: bold !important;
    opacity: 1 !important;
}
[data-testid="stFileUploaderFileName"],
[data-testid="stFileUploaderFile"],
[data-testid="stFileUploaderFile"] small {
    color: black !important;
    font-weight: bold !important;
}
.stProgress > div > div > div {
    background: linear-gradient(to right, #00C9FF, #92FE9D);
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🚀 AI Resume Screening System")
st.markdown(
    "<h3 style='text-align:center;'>ATS Resume Analyzer using AI & NLP</h3>",
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown(
    """
    <style>
    section[data-testid="stSidebar"] {
        background: linear-gradient(to bottom, #00C9FF, #09203F);
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.sidebar.title("📌 Upload Resume")

# ---------------- MULTI RESUME UPLOAD ----------------
uploaded_resumes = st.sidebar.file_uploader(
    "Upload Multiple Resumes (PDF)",
    type=["pdf"],
    accept_multiple_files=True
)


# ---------------- JOB DESCRIPTION ----------------
st.markdown("## 📄 Paste Job Description")
jd_text = st.text_area(
    "📄 Paste Job Description",
    height=150,
    placeholder="Paste Job Description Here..."
)
submit = st.button("🚀 Submit")

# ---------------- SKILLS LIST ----------------
skills_list = [
    "python", "sql", "machine learning",
    "power bi", "excel", "data analysis",
    "deep learning", "nlp"
]

# ---------------- KEYWORD DENSITY FUNCTION ----------------
def keyword_density(text, skills_list):
    text = text.lower().split()
    counter = Counter(text)
    density = {skill: counter[skill] for skill in skills_list}
    return density

# ---------------- SKILL GAP SUGGESTIONS ----------------
skill_suggestions = {
    "python": "📘 Learn Python: https://www.learnpython.org/",
    "sql": "📘 SQL Tutorial: https://www.w3schools.com/sql/",
    "machine learning": "🤖 ML Course: https://www.coursera.org/learn/machine-learning",
    "power bi": "📊 Power BI Guide: https://docs.microsoft.com/en-us/power-bi/",
    "excel": "📊 Excel Basics: https://exceljet.net/",
    "data analysis": "📈 Data Analysis with Pandas: https://pandas.pydata.org/docs/",
    "deep learning": "🧠 Deep Learning Specialization: https://www.coursera.org/specializations/deep-learning",
    "nlp": "🗣️ NLP with Python: https://realpython.com/natural-language-processing-python/"
}

# ---------------- EXTRACT TEXT ----------------
def extract_text(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()
    return text

# ---------------- EXTRACT SKILLS ----------------
def extract_skills(text):
    text = text.lower()
    found_skills = []
    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)
    return found_skills

# ---------------- PDF REPORT GENERATION ----------------
def generate_pdf(results):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Resume Screening Report", ln=True, align="C")

    for res in results:
        pdf.cell(200, 10, txt=f"Resume: {res['Resume']}", ln=True)
        pdf.cell(200, 10, txt=f"ATS Score: {res['ATS Score']}%", ln=True)
        pdf.cell(200, 10, txt=f"Matched Skills: {', '.join(res['Matched Skills'])}", ln=True)
        pdf.cell(200, 10, txt=f"Missing Skills: {', '.join(res['Missing Skills'])}", ln=True)
        pdf.ln(10)

    return pdf.output(dest="S").encode("latin-1")

# ---------------- MAIN LOGIC ----------------
results = []

if uploaded_resumes and submit:
    for resume in uploaded_resumes:
        resume_text = extract_text(resume)
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)

        matched = list(set(resume_skills).intersection(set(jd_skills)))
        missing = list(set(jd_skills) - set(matched))

        ats_score = (len(matched) / len(jd_skills) * 100) if len(jd_skills) > 0 else 0

        results.append({
            "Resume": resume.name,
            "ATS Score": round(ats_score, 2),
            "Matched Skills": matched,
            "Missing Skills": missing
        })

if results:
    st.subheader("📊 Multi‑Resume Comparison")
    df_results = pd.DataFrame(results)
    st.dataframe(df_results)

if results:
    st.subheader("📥 Download Report")

    # PDF Export
    pdf_data = generate_pdf(results)
    st.download_button(
        label="⬇️ Download PDF Report",
        data=pdf_data,
        file_name="resume_analysis_report.pdf",
        mime="application/pdf"
    )

    # ---------------- SIDE BY SIDE ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("## 📄 Resume Skills")
        for skill in resume_skills:
            st.markdown(f"<span class='skill'>{skill}</span>", unsafe_allow_html=True)

    with col2:
        st.markdown("## ✅ Matched Skills")
        for skill in matched:
            st.markdown(f"<span class='skill'>{skill}</span>", unsafe_allow_html=True)

    # ---------------- MISSING SKILLS ----------------
    st.subheader("❌ Missing Skills")
    for skill in missing:
        st.markdown(f"<span class='skill'>{skill}</span>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

# ---------------- SKILL GAP SUGGESTIONS ----------------
    st.subheader("💡 Skill Gap Suggestions")

    if not missing:
     st.success("No missing skills! 🎉")
    else:
     for skill in missing:
        suggestion = skill_suggestions.get(skill, "No suggestion available.")
        st.markdown(f"- **{skill.capitalize()}** → {suggestion}")
    # ---------------- ATS SCORE ----------------
    st.subheader("🎯 ATS Score")
    st.progress(int(ats_score))
    st.success(f"ATS Score: {round(ats_score,2)}%")
    st.write("")

# ---------------- KEYWORD DENSITY ANALYSIS ----------------
    st.subheader("📝 Keyword Density Analysis")

    density = keyword_density(resume_text, skills_list)

# Convert to DataFrame for neat display
    df_density = pd.DataFrame(list(density.items()), columns=["Skill", "Count"])
    df_density = df_density[df_density["Count"] > 0]  # फक्त वापरलेले skills दाखव

    if df_density.empty:
     st.warning("No keywords found in resume.")
    else:
     st.table(df_density)
     st.divider()
# ---------------- PIE CHART ----------------
    st.subheader("📊 Skill Match Analysis")
    labels = ["Matched", "Missing"]
    sizes = [len(matched), len(missing)]

    if sum(sizes) == 0:
     st.warning("No skills found for analysis.")
    else:
     fig, ax = plt.subplots(figsize=(2,2))  # chart छोटा
     ax.pie(
        sizes,
        labels=labels,
        autopct="%1.1f%%",
        textprops={'fontsize':8}   # text छोटा केला
     )
     st.pyplot(fig)


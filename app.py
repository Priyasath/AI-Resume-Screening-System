import os
import streamlit as st
from resume_parser import extract_text_from_pdf
from screening import match_skills

st.title("AI Resume Screening System")

resumes_folder = "resumes"

# Read Job Description
with open("job_description.txt", "r") as jd:
    jd_text = jd.read()

if st.button("Screen Resumes"):
    for file in os.listdir(resumes_folder):
        if file.endswith(".pdf"):
            resume_path = os.path.join(resumes_folder, file)
            resume_text = extract_text_from_pdf(resume_path)

            matched, missing, skill_score = match_skills(resume_text, jd_text)

            st.subheader(file)
            st.write(f"Skill Match Score: {skill_score}%")

            st.success("Matched Skills")
            if matched:
                for s in matched:
                    st.write("✅", s)
            else:
                st.write("No matched skills found")

            st.warning("Missing Skills")
            if missing:
                for s in missing:
                    st.write("❌", s)
            else:
                st.write("No missing skills 🎉")

            st.markdown("---")
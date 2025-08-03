import streamlit as st
from resume_parser import extract_text_from_pdf, extract_text_from_docx
from ai_reviewer import get_resume_feedback
from jd_matcher import get_fit_score
from ats_checker import ats_check
from resume_writer import rewrite_resume_lines

st.set_page_config(page_title="SmartResume AI", layout="centered")
st.title("📄 SmartResume AI")
st.write("Upload your resume and get AI-powered feedback instantly!")

uploaded_resume = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
uploaded_jd = st.text_area("Paste Job Description (optional)", height=200)

if uploaded_resume:
    file_name = uploaded_resume.name.lower()
    
    if file_name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_resume)
    elif file_name.endswith(".docx"):
        resume_text = extract_text_from_docx(uploaded_resume)
    else:
        st.error("Please upload a PDF or DOCX file.")
        st.stop()

    st.subheader("✍️ Resume Text")
    st.text_area("Extracted Text", resume_text, height=250)

    # Run AI Review
    if st.button("🔍 Analyze Resume"):
        with st.spinner("Analyzing your resume..."):
            feedback = get_resume_feedback(resume_text)
            st.subheader("💡 AI Feedback")
            st.write(feedback)

        # JD Matcher
        if uploaded_jd.strip():
            score, missing = get_fit_score(resume_text, uploaded_jd)
            st.subheader("📊 Job Match Score")
            st.write(f"**Score:** {score}%")
            if missing:
                st.warning(f"Missing keywords: {', '.join(missing)}")

        # ATS Compatibility
        ats_result = ats_check(resume_text)
        st.subheader("✅ ATS Check")
        st.write(ats_result)

        # Resume Rewrite
        rewritten = rewrite_resume_lines(resume_text)
        st.subheader("✏️ Rewritten Resume")
        st.text_area("Enhanced Version", rewritten, height=300)

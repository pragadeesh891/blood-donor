def ats_check(resume_text: str) -> dict:
    """
    Simple ATS check for common formatting issues.
    This does NOT simulate a real ATS, but flags basic problems.
    """

    issues = []

    if not resume_text:
        return {"score": 0, "issues": ["No content found in resume."]}

    if len(resume_text) < 300:
        issues.append("Resume is too short. Try to expand your content.")

    if "•" not in resume_text and "-" not in resume_text:
        issues.append("No bullet points detected. Use bullets to organize info.")

    if resume_text.count("@") == 0:
        issues.append("No email address found. Add your contact info.")

    if resume_text.count("http") == 0:
        issues.append("No links found. Consider linking to LinkedIn or portfolio.")

    score = max(0, 100 - len(issues) * 15)

    return {
        "score": score,
        "issues": issues if issues else ["Looks good!"]
    }

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_fit_score(resume_text: str, job_description: str) -> dict:
    """
    Returns similarity score and missing keywords based on JD vs Resume
    """
    if not resume_text or not job_description:
        return {"score": 0.0, "missing_skills": []}

    try:
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf = vectorizer.fit_transform([resume_text, job_description])
        score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

        jd_keywords = set(job_description.lower().split())
        resume_words = set(resume_text.lower().split())
        missing = jd_keywords - resume_words

        return {
            "score": round(score * 100, 2),
            "missing_skills": list(missing)[:10]  # Show top 10 missing
        }

    except Exception as e:
        return {
            "score": 0.0,
            "missing_skills": [f"Error: {str(e)}"]
        }

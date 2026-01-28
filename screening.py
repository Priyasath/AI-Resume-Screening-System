from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Skill list (nee venumna later add pannalaam)
SKILLS = [
    "python", "java", "machine learning", "deep learning",
    "ai", "nlp", "sql", "power bi", "excel",
    "streamlit", "data analysis", "tensorflow"
]

# ---------- OLD FEATURE (resume vs JD similarity) ----------
def match_resume(resume_texts, jd_text):
    documents = resume_texts + [jd_text]

    tfidf = TfidfVectorizer(stop_words="english")
    vectors = tfidf.fit_transform(documents)

    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    return similarity[0]


# ---------- NEW FEATURE (skill matching) ----------
def extract_skills(text):
    text = text.lower()
    found_skills = [skill for skill in SKILLS if skill in text]
    return list(set(found_skills))


def match_skills(resume_text, job_text):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    score = 0
    if job_skills:
        score = round((len(matched) / len(job_skills)) * 100, 2)

    return matched, missing, score
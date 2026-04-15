
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.utils import preprocess_text, extract_skills


def compute_match_score(resume_text: str, job_description: str) -> float:
    
    processed_resume = preprocess_text(resume_text)
    processed_job = preprocess_text(job_description)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([processed_resume, processed_job])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    return round(score * 100, 2)


def get_missing_skills(resume_text: str, job_description: str) -> tuple:
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    missing = sorted(job_skills - resume_skills)
    return sorted(resume_skills), sorted(job_skills), missing


def match_against_all_jobs(resume_text: str, jobs_df) -> list:
    results = []
    for _, row in jobs_df.iterrows():
        score = compute_match_score(resume_text, row["description"])
        resume_skills, job_skills, missing = get_missing_skills(
            resume_text, row["description"]
        )
        results.append(
            {
                "title": row["title"],
                "score": score,
                "resume_skills": resume_skills,
                "job_skills": job_skills,
                "missing_skills": missing,
            }
        )

    return sorted(results, key=lambda x: x["score"], reverse=True)

from embedding import get_embedding, cosine_similarity

CV_TEXT = """
AWS, Python, SQL, MATLAB, Automation Engineer, Cloud, Data, Systems
"""

cv_vec = get_embedding(CV_TEXT)

def full_match(job_desc):

    job_vec = get_embedding(job_desc)
    sim = cosine_similarity(cv_vec, job_vec)

    score = sim * 100

    job_lower = job_desc.lower()

    if "aws" in job_lower:
        score += 10
    if "cloud" in job_lower:
        score += 10

    score = min(score, 100)

    if score > 80:
        rec = "APPLY"
    elif score > 65:
        rec = "MAYBE"
    else:
        rec = "SKIP"

    return {
        "score": round(score, 2),
        "recommendation": rec
    }
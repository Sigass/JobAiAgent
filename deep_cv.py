import openai
from config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def generate_cv(job_desc):

    prompt = f"""
    Create a 1-page ATS CV for:

    Candidate:
    AWS, Python, SQL, Systems Engineer

    Job:
    {job_desc}
    """

    res = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res["choices"][0]["message"]["content"]
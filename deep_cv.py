import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"
CANDIDATE = """
Armand Sigahnou Tambo — Master of Engineering in Elektrotechnik und Informationstechnik.
AWS Cloud Engineering Bootcamp (Neuefische, 2026): AWS VPC/EC2/S3/RDS/Lambda/IAM, Terraform, Python/Boto3, Linux, Bash, Git, CI/CD.
Experience: Automation & Systems Engineer (Sawego Digital), Software Developer C#/SQL (Hochschule KL), Werkstudent Bilfinger SE (EPLAN P8).
Master thesis: hybrid feature selection (MATLAB, ACO), 60% data reduction, 80% accuracy improvement.
Skills: AWS, Python, Boto3, Terraform, IaC, Linux, Bash, C#, SQL Server, MySQL, MATLAB, EPLAN P8, DevOps, automation.
Languages: French (native), German (C1), English (A2).
"""

def _ollama(prompt: str, timeout: float = 120.0) -> str:
    payload = {
        "model": "llama3",
        "stream": False,
        "messages": [{"role": "user", "content": prompt}]
    }
    with httpx.Client(timeout=timeout) as client:
        response = client.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        return response.json()["message"]["content"]


def generate_cv(job_title: str, job_desc: str = "") -> str:
    prompt = f"""Write a concise 1-page ATS-optimized CV in English for the following candidate applying to this job.
Use the candidate's real experience. Output plain text only, no markdown.

CANDIDATE:
{CANDIDATE}

JOB TITLE: {job_title}
JOB DESCRIPTION: {job_desc[:500]}
"""
    try:
        return _ollama(prompt)
    except Exception as e:
        return f"[CV unavailable: {e}]\n\nJob: {job_title}"


def generate_cover_letter(job_title: str, company: str, job_desc: str = "") -> str:
    prompt = f"""Write a professional 1-page cover letter in English for the following candidate applying to this job.
Be specific, enthusiastic, and highlight relevant skills. Output plain text only, no markdown.

CANDIDATE:
{CANDIDATE}

JOB TITLE: {job_title}
COMPANY: {company}
JOB DESCRIPTION: {job_desc[:500]}
"""
    try:
        return _ollama(prompt)
    except Exception as e:
        return f"[Cover letter unavailable: {e}]\n\nJob: {job_title}"

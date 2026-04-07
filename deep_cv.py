import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"
CANDIDATE = """
Armand Sigahnou Tambo — Master of Engineering in Elektrotechnik und Informationstechnik (Hochschule Kaiserslautern).
Aktuell: AWS Cloud Engineering Intensiv-Bootcamp (Neuefische GmbH, 02.2026–heute): AWS VPC/EC2/S3/RDS/Lambda/IAM, Terraform, Python/Boto3, Linux, Bash, Git, CI/CD.
Erfahrung: Automation & Systems Engineer (Sawego Digital, 2025), Software-Entwickler C#/WPF/SQL Server (Hochschule KL, 2023), Werkstudent Elektrokonstruktion EPLAN P8 (Bilfinger SE, 2021–2023).
Masterarbeit: Hybride Merkmalsselektion (MATLAB, Ameisenkolonie-Optimierung), 60% Datenreduktion, 80% bessere Klassifikationsgenauigkeit.
Fähigkeiten: AWS, Python, Boto3, Terraform, IaC, Linux, Bash, C#, SQL Server, MySQL, MATLAB, EPLAN P8, DevOps, Automatisierung, Git/GitHub.
Sprachen: Französisch (Muttersprache), Deutsch (C1), Englisch (A2).
Wohnort: Kaiserslautern, Deutschland.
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
    prompt = f"""Schreibe einen präzisen, ATS-optimierten 1-seitigen Lebenslauf auf Deutsch für den folgenden Kandidaten.
Nutze die echten Erfahrungen des Kandidaten. Nur Klartext, kein Markdown.

KANDIDAT:
{CANDIDATE}

STELLENBEZEICHNUNG: {job_title}
STELLENBESCHREIBUNG: {job_desc[:500]}
"""
    try:
        return _ollama(prompt)
    except Exception as e:
        return f"[Lebenslauf nicht verfügbar: {e}]\n\nStelle: {job_title}"


def generate_cover_letter(job_title: str, company: str, job_desc: str = "") -> str:
    prompt = f"""Schreibe ein professionelles 1-seitiges Anschreiben auf Deutsch für den folgenden Kandidaten.
Sei spezifisch, motiviert und hebe relevante Fähigkeiten hervor. Nur Klartext, kein Markdown.

KANDIDAT:
{CANDIDATE}

STELLENBEZEICHNUNG: {job_title}
UNTERNEHMEN: {company}
STELLENBESCHREIBUNG: {job_desc[:500]}
"""
    try:
        return _ollama(prompt)
    except Exception as e:
        return f"[Anschreiben nicht verfügbar: {e}]\n\nStelle: {job_title}"

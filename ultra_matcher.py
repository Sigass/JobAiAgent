from embedding import get_embedding, cosine_similarity

CV_TEXT = """
Armand Sigahnou Tambo — Master of Engineering in Elektrotechnik und Informationstechnik (Hochschule Kaiserslautern).

Currently completing an intensive AWS Cloud Engineering Bootcamp (Neuefische GmbH, 02.2026–present):
- Cloud Architecture: AWS VPC, EC2, S3, RDS, Lambda, IAM, Route 53
- Infrastructure as Code: Terraform, automated cloud resource provisioning
- Python & Boto3: scripting for AWS resource control and Lambda serverless workflows
- Linux administration, Bash scripting, Git/GitHub, CI/CD pipelines

Experience:
- Automation & Systems Engineer at Sawego Digital (06.2025–11.2025): technical planning and implementation of complex automation, control and monitoring systems; project coordination, compliance, documentation.
- Master thesis (Hochschule Kaiserslautern, 03.2025–08.2025): designed a two-stage hybrid feature selection algorithm (pre-filter + Ant Colony Optimization) in MATLAB; reduced data volume by 60%, improved classification accuracy by 80%.
- Software Developer (Hochschule Kaiserslautern, 02.2023–05.2023): C# WPF desktop application, SQL Server database, GUI optimization.
- Werkstudent at Bilfinger SE (10.2021–08.2023): electrical engineering, EPLAN P8 schematic design, cable and consumer lists.
- Bachelor thesis: MySQL database for data mining and discovery of unknown correlations.
- Tutor for C and Java programming (Hochschule Kaiserslautern, 09.2022–02.2023).

Skills: AWS (EC2, S3, RDS, Lambda, IAM, VPC, Route 53), Python, Boto3, Pandas, Terraform, IaC, Linux, Bash, Git, GitHub,
C#, .NET Framework, WPF, SQL Server, MySQL, MATLAB/Simulink, EPLAN P8, data analysis, data mining,
automation engineering, systems engineering, DevOps, cloud infrastructure, serverless, CI/CD, project management.

Languages: French (native), German (C1), English (A2).
"""

KEYWORD_BOOSTS = {
    "aws": 15, "cloud": 12, "python": 10, "terraform": 10, "devops": 10,
    "lambda": 8, "boto3": 8, "infrastructure": 8, "automation": 8,
    "sql": 6, "data": 6, "linux": 6, "engineer": 5, "backend": 5,
    "iac": 8, "ec2": 8, "s3": 6, "serverless": 8, "ci/cd": 8, "git": 4
}
THRESHOLDS = {"APPLY": 60, "MAYBE": 45}

cv_vec = get_embedding(CV_TEXT)


def full_match(job_desc: str) -> dict:
    job_vec = get_embedding(job_desc)
    score = cosine_similarity(cv_vec, job_vec) * 100

    job_lower = job_desc.lower()
    score += sum(boost for kw, boost in KEYWORD_BOOSTS.items() if kw in job_lower)
    score = min(score, 100)

    if score > THRESHOLDS["APPLY"]:
        rec = "APPLY"
    elif score > THRESHOLDS["MAYBE"]:
        rec = "MAYBE"
    else:
        rec = "SKIP"

    return {"score": round(score, 2), "recommendation": rec}
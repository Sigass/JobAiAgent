import requests
from bs4 import BeautifulSoup
from config import ADZUNA_APP_ID, ADZUNA_APP_KEY

KEYWORDS = {"aws", "cloud", "python", "data", "engineer", "devops", "sql", "automation", "systems", "terraform"}


def _filter(title: str) -> bool:
    return any(kw in title.lower() for kw in KEYWORDS)


def _scrape_themuse() -> list:
    jobs = []
    for page in range(1, 6):
        try:
            res = requests.get(f"https://www.themuse.com/api/public/jobs?page={page}", timeout=10)
            for item in res.json().get("results", []):
                title = item.get("name", "")
                if not _filter(title):
                    continue
                jobs.append({
                    "title": title,
                    "company": item["company"]["name"],
                    "link": item["refs"]["landing_page"],
                    "description": BeautifulSoup(item.get("contents", ""), "html.parser").get_text(" ", strip=True)
                })
        except:
            continue
    return jobs


def _scrape_arbeitnow() -> list:
    jobs = []
    try:
        res = requests.get("https://www.arbeitnow.com/api/job-board-api", timeout=10)
        for item in res.json().get("data", []):
            title = item.get("title", "")
            if not _filter(title):
                continue
            jobs.append({
                "title": title,
                "company": item.get("company_name", ""),
                "link": item.get("url", ""),
                "description": BeautifulSoup(item.get("description", ""), "html.parser").get_text(" ", strip=True)
            })
    except:
        pass
    return jobs


def _scrape_adzuna() -> list:
    if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
        return []
    jobs = []
    keywords = "aws cloud python devops engineer"
    try:
        url = (
            f"https://api.adzuna.com/v1/api/jobs/de/search/1"
            f"?app_id={ADZUNA_APP_ID}&app_key={ADZUNA_APP_KEY}"
            f"&results_per_page=20&what={keywords.replace(' ', '%20')}&content-type=application/json"
        )
        res = requests.get(url, timeout=10)
        for item in res.json().get("results", []):
            title = item.get("title", "")
            jobs.append({
                "title": title,
                "company": item.get("company", {}).get("display_name", ""),
                "link": item.get("redirect_url", ""),
                "description": item.get("description", "")
            })
    except:
        pass
    return jobs


def scrape_jobs() -> list:
    jobs = _scrape_themuse() + _scrape_arbeitnow() + _scrape_adzuna()
    # Deduplicate by title+company
    seen = set()
    unique = []
    for job in jobs:
        key = (job["title"].lower(), job["company"].lower())
        if key not in seen:
            seen.add(key)
            unique.append(job)
    return unique

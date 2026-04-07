import requests
from bs4 import BeautifulSoup
from config import ADZUNA_APP_ID, ADZUNA_APP_KEY

KEYWORDS = {
    "aws", "cloud", "python", "data", "engineer", "devops", "sql", "automation", "systems", "terraform",
    "junior", "berufseinsteiger", "einstieg", "trainee", "werkstudent", "graduate", "entry"
}
DACH_KEYWORDS = {"germany", "deutschland", "berlin", "munich", "münchen", "hamburg", "frankfurt",
                 "cologne", "köln", "stuttgart", "düsseldorf", "austria", "österreich", "wien", "vienna",
                 "switzerland", "schweiz", "zürich", "zurich", "remote", "de", "at", "ch"}


def _filter(title: str) -> bool:
    return any(kw in title.lower() for kw in KEYWORDS)


def _is_dach(item: dict) -> bool:
    """Check if job is located in Germany, Austria or Switzerland."""
    location = " ".join([
        str(item.get("location", "")),
        str(item.get("locations", "")),
        str(item.get("country", "")),
        str(item.get("city", ""))
    ]).lower()
    return any(kw in location for kw in DACH_KEYWORDS) or location.strip() == ""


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
            if not _is_dach(item):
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
    keywords = "aws cloud python devops engineer junior"
    for country in ["de", "at", "ch"]:
        try:
            url = (
                f"https://api.adzuna.com/v1/api/jobs/{country}/search/1"
                f"?app_id={ADZUNA_APP_ID}&app_key={ADZUNA_APP_KEY}"
                f"&results_per_page=20&what={keywords.replace(' ', '%20')}&content-type=application/json"
            )
            res = requests.get(url, timeout=10)
            for item in res.json().get("results", []):
                jobs.append({
                    "title": item.get("title", ""),
                    "company": item.get("company", {}).get("display_name", ""),
                    "link": item.get("redirect_url", ""),
                    "description": item.get("description", "")
                })
        except:
            continue
    return jobs


def scrape_jobs() -> list:
    jobs = _scrape_arbeitnow() + _scrape_adzuna()
    # Deduplicate by title+company
    seen = set()
    unique = []
    for job in jobs:
        key = (job["title"].lower(), job["company"].lower())
        if key not in seen:
            seen.add(key)
            unique.append(job)
    return unique

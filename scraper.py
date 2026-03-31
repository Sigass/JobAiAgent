import requests
from bs4 import BeautifulSoup

def scrape_jobs():
    url = "https://de.indeed.com/jobs?q=cloud+engineer&l=Germany"
    headers = {"User-Agent": "Mozilla/5.0"}

    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    jobs = []

    for job in soup.select(".job_seen_beacon"):
        try:
            title = job.select_one("h2").text.strip()
            company = job.select_one(".companyName").text.strip()
            link = "https://de.indeed.com" + job.select_one("a")["href"]

            jobs.append({
                "title": title,
                "company": company,
                "link": link
            })
        except:
            continue

    return jobs
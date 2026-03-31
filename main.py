from scraper import scrape_jobs
from ultra_matcher import full_match
from deep_cv import generate_cv
from pdf_generator import save_pdf
from notion_db import send_job

def run():

    jobs = scrape_jobs()

    results = []

    for job in jobs:

        match = full_match(job["title"])

        if match["recommendation"] != "APPLY":
            continue

        cv = generate_cv(job["title"])

        filename = f"outputs/{job['company']}.pdf"
        save_pdf(filename, cv)

        send_job(job, match)

        results.append({
            "title": job["title"],
            "company": job["company"],
            "score": match["score"]
        })

    return results
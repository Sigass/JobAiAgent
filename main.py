import os
import csv
from scraper import scrape_jobs
from ultra_matcher import full_match
from deep_cv import generate_cv, generate_cover_letter
from pdf_generator import save_pdf
from notion_db import send_job, get_existing_links


def _process_job(job, existing_links):
    if job["link"] in existing_links:
        return None

    match = full_match(job["title"] + " " + job.get("description", ""))
    match["score"] = float(match["score"])

    if match["recommendation"] != "APPLY":
        return None

    desc = job.get("description", "")
    company = job["company"]
    safe_name = company.replace("/", "-").replace(" ", "_")

    os.makedirs("outputs", exist_ok=True)

    # Generate CV and cover letter sequentially to avoid overloading CPU
    cv = generate_cv(job["title"], desc)
    cover = generate_cover_letter(job["title"], company, desc)

    save_pdf(f"outputs/{safe_name}_CV.pdf", cv)
    save_pdf(f"outputs/{safe_name}_CoverLetter.pdf", cover)

    send_job(job, match)

    return {
        "title": job["title"],
        "company": company,
        "link": job["link"],
        "score": match["score"],
        "recommendation": match["recommendation"]
    }


def run():
    existing_links = get_existing_links()
    jobs = scrape_jobs()

    results = []
    for job in jobs:
        result = _process_job(job, existing_links)
        if result:
            results.append(result)

    if results:
        with open("outputs/notion_import.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["title", "company", "link", "score", "recommendation"])
            writer.writeheader()
            writer.writerows(results)

    return results

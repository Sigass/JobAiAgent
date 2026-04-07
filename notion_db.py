from notion_client import Client
from config import NOTION_API_KEY, NOTION_DATABASE_ID

notion = Client(auth=NOTION_API_KEY)


def get_existing_links() -> set:
    """Fetch all job links already stored in Notion."""
    existing = set()
    try:
        cursor = None
        while True:
            params = {"database_id": NOTION_DATABASE_ID, "page_size": 100}
            if cursor:
                params["start_cursor"] = cursor
            res = notion.databases.query(**params)
            for page in res.get("results", []):
                url = page.get("properties", {}).get("Link", {}).get("url")
                if url:
                    existing.add(url)
            if not res.get("has_more"):
                break
            cursor = res.get("next_cursor")
    except Exception as e:
        print(f"[Notion] Could not fetch existing jobs: {e}")
    return existing


def send_job(job, match):
    try:
        page = notion.pages.create(
            parent={"database_id": NOTION_DATABASE_ID},
            properties={
                "Job Title": {"title": [{"text": {"content": job["title"]}}]},
                "Company": {"rich_text": [{"text": {"content": job["company"]}}]},
                "Link": {"url": job["link"]},
                "Score": {"number": match["score"]},
                "Recommendation": {"rich_text": [{"text": {"content": match["recommendation"]}}]},
            }
        )
        return page
    except Exception as e:
        print(f"[Notion skipped] {e}")
        return None

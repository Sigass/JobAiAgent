from notion_client import Client
from config import NOTION_API_KEY, NOTION_DATABASE_ID

notion = Client(auth=NOTION_API_KEY)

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

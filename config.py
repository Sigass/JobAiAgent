import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NOTION_API_KEY = os.getenv("NOTION_API_KEY")
NOTION_DATABASE_ID = os.getenv("NOTION_DATABASE_ID")

USER_DATA = {
    "first_name": "Armand",
    "last_name": "Sigahnou",
    "email": "sigahnouarmand@gmail.com",
    "phone": "+4917675339546"
}
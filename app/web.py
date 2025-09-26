from dotenv import load_dotenv
load_dotenv()
import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

API_PORT = int(os.environ.get("API_PORT", 8000))

app = FastAPI(title="Mini App (Notion link)")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
async def index():
    return FileResponse("app/static/index.html")

@app.get("/api/config")
async def config():
    return {"notion_public_url": os.environ.get("NOTION_PUBLIC_URL", "")}

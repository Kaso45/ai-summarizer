from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .schemas.summarize_schema import SummarizeRequest
from .services.summarize_service import summarizer
from .utils.config import BASE_DIR

app = FastAPI()

# Serve static files (CSS, JS, images)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# Jinja2 templates
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(name="index.html", request=request)


@app.post("/api/summarize")
def summarize(request: SummarizeRequest):
    summary = summarizer(request.content, request.prompt_technique)
    return {"summary": summary}

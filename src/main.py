import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/")
async def root():
    return {"status": "ok"}


@app.get("/tce.by", response_class=HTMLResponse)
async def index(request: Request):
    performance = {
        "id": 1,
        "title": "Вечар (12+)",
        "date": "10 января 2026",
        "time": "19:00",
        "scene": "Большая сцена"
    }

    # ⬇️ ВАЖНО: col = номер колонки как в старом <table>
    hall = {
        "cols": 14,
        "rows": [
            {
                "number": 1,
                "seats": [
                    {"id": 1, "number": 1, "col": 3, "price": 20, "status": "free"},
                    {"id": 2, "number": 2, "col": 4, "price": 20, "status": "busy"},
                    {"id": 3, "number": 3, "col": 6, "price": 20, "status": "free"},
                    {"id": 4, "number": 4, "col": 7, "price": 20, "status": "free"},
                ]
            },
            {
                "number": 2,
                "seats": [
                    {"id": 5, "number": 1, "col": 3, "price": 18, "status": "free"},
                    {"id": 6, "number": 2, "col": 4, "price": 18, "status": "free"},
                    {"id": 7, "number": 3, "col": 6, "price": 18, "status": "busy"},
                    {"id": 8, "number": 4, "col": 7, "price": 18, "status": "free"},
                ]
            },
        ]
    }

    return templates.TemplateResponse(
        "tce.html",
        {
            "request": request,
            "performance": performance,
            "hall": hall,
            "user": None,
            "year": 2026
        }
    )

@app.get("/mus.by", response_class=HTMLResponse)
async def index(request: Request):
    performance = {
        "id": 1,
        "title": "Вечар (12+)",
        "date": "10 января 2026",
        "time": "19:00",
        "scene": "Большая сцена"
    }

    # ⬇️ ВАЖНО: col = номер колонки как в старом <table>
    hall = {
        "cols": 14,
        "rows": [
            {
                "number": 1,
                "seats": [
                    {"id": 1, "number": 1, "col": 3, "price": 20, "status": "free"},
                    {"id": 2, "number": 2, "col": 4, "price": 20, "status": "busy"},
                    {"id": 3, "number": 3, "col": 6, "price": 20, "status": "free"},
                    {"id": 4, "number": 4, "col": 7, "price": 20, "status": "free"},
                ]
            },
            {
                "number": 2,
                "seats": [
                    {"id": 5, "number": 1, "col": 3, "price": 18, "status": "free"},
                    {"id": 6, "number": 2, "col": 4, "price": 18, "status": "free"},
                    {"id": 7, "number": 3, "col": 6, "price": 18, "status": "busy"},
                    {"id": 8, "number": 4, "col": 7, "price": 18, "status": "free"},
                ]
            },
        ]
    }

    return templates.TemplateResponse(
        "music.html",
        {
            "request": request,
            "performance": performance,
            "hall": hall,
            "user": None,
            "year": 2026
        }
    )
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rules_engine import apply_gir_rules
from db import init_db, save_classification, get_recent

app = FastAPI(title="TariffAI Backend (Production)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

init_db()

class ClassifyRequest(BaseModel):
    description: str

@app.post("/classify")
def classify(req: ClassifyRequest):
    result = apply_gir_rules(req.description)
    result["description"] = req.description
    save_classification(result)
    return result

@app.get("/history")
def history(limit: int = 20):
    return {"records": get_recent(limit)}

@app.get("/")
def root():
    return {"status": "TariffAI backend aktif 🎯"}

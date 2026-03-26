from fastapi import APIRouter
from models.schemas import AnalyzeInput, AnalyzeResponse

router = APIRouter()

@router.post("/", response_model=AnalyzeResponse)
async def analyze_field(payload: AnalyzeInput):
    """
    Sentinelhub and weather services wired in here
    """
    return {"indicies": None, "weather": None, "message": "Sentinelhub and weather services not yet wired in"}
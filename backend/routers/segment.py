from fastapi import APIRouter
from models.schemas import ClickInput, SegmentResponse

router = APIRouter()

@router.post("/", response_model=SegmentResponse)
async def segment_field(payload: ClickInput):
    """
    Endpoint to segment the field based on user click input.
    SAM service will be wired in here
    """
    return {"geojson": None, "message": "SAM not yet wired in"}
from pydantic import BaseModel
from typing import Optional, Any

class ClickInput(BaseModel):
    latitude: float
    longitude: float
    zoom: int

class SegmentResponse(BaseModel):
    geojson: Optional[Any]  
    message: str

class AnalyzeInput(BaseModel):
    geojson: Any
    start_date: str  # ISO format YYYY-MM-DD
    end_date: str

class AnalyzeResponse(BaseModel):
    indicies: Optional[Any]  
    weather: Optional[Any]
    message: str


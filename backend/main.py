from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import segment, analyze

app = FastAPI(title="Field Scope API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_credentials=True,
    allow_headers=["*"],
)

app.include_router(segment.router, prefix='/segment', tags=['Segment'])
app.include_router(analyze.router, prefix='/analyze', tags=['Analyze'])

@app.get("/health")
def health():
    return {"status": "ok"}

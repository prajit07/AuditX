from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.evidence_routes import router as evidence_router
from app.api.compliance_routes import router as compliance_router
from app.api.blockchain_routes import router as blockchain_router
from app.api.risk_routes import router as risk_router

app = FastAPI(title="Blockchain-Augmented GRC Framework")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(evidence_router, prefix="/api/evidence", tags=["evidence"])
app.include_router(compliance_router, prefix="/api/compliance", tags=["compliance"])
app.include_router(blockchain_router, prefix="/api/blockchain", tags=["blockchain"])
app.include_router(risk_router, prefix="/api/risk", tags=["risk"])

@app.get("/")
async def root():
    return {
        "message": "Blockchain-Augmented Agentic GRC Framework API",
        "version": "1.0.0",
        "endpoints": {
            "evidence": "/api/evidence",
            "compliance": "/api/compliance",
            "blockchain": "/api/blockchain",
            "risk": "/api/risk",
        }
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

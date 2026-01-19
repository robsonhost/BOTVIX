"""API FastAPI principal"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .webhooks import router as webhooks_router
from .admin import router as admin_router
from config import settings
from loguru import logger
from pathlib import Path

app = FastAPI(
    title="BOTVIX API",
    description="API para gerenciamento do bot de assinaturas",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(webhooks_router)
app.include_router(admin_router)

# Serve Dashboard
dashboard_path = Path(__file__).parent.parent / "dashboard"

if dashboard_path.exists():
    app.mount("/static", StaticFiles(directory=str(dashboard_path)), name="static")
    
    @app.get("/dashboard")
    async def dashboard():
        """Serve dashboard HTML"""
        return FileResponse(str(dashboard_path / "index.html"))
    
    @app.get("/")
    async def root_redirect():
        """Redirect root to dashboard"""
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="/dashboard")


@app.get("/")
async def root():
    """Endpoint raiz"""
    return {
        "status": "online",
        "service": "BOTVIX API",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Health check"""
    return {"status": "healthy"}

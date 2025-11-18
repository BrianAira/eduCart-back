from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import init_db
from app.routers.product_router import router as product_router
from app.routers import auth_router
from app.routers import cart_router


app=FastAPI(title="EduCart")

@app.on_event("startup")
def on_startup():
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Frontend local
        "http://127.0.0.1:5173"   # Alternativa (por si Vite usa esta)
    ],
    allow_credentials=True,
    allow_methods=["*"],   # Permitir GET, POST, PUT, DELETE, OPTIONS, etc.
    allow_headers=["*"],   # Permitir cabeceras personalizadas (Authorization, etc.)
)

app.include_router(product_router)
app.include_router(auth_router.router)
app.include_router(cart_router.router)
@app.get("/")
def root():
    return {"status":"ok", "message": "Educart api funciona"}
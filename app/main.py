from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.db import Base, engine
from app.routers import setup, entry_exit, spots, tickets

Base.metadata.create_all(bind=engine)

app = FastAPI(title='Parking Lot Service', version='1.0.0', openapi_url=f"{settings.API_PREFIX}/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'],
)

app.include_router(setup.router, prefix=settings.API_PREFIX)
app.include_router(entry_exit.router, prefix=settings.API_PREFIX)
app.include_router(spots.router, prefix=settings.API_PREFIX)
app.include_router(tickets.router, prefix=settings.API_PREFIX)

@app.get('/')
async def root():
    return {'service': 'parking-lot', 'status': 'ok'}

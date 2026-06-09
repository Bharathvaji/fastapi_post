from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError

from app import models, schemas
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Coverage Persistence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/coverage", response_model=schemas.CoverageResponse, status_code=201)
def save_coverage(coverage: schemas.CoverageCreate):
    db = SessionLocal()
    obj = models.Coverage(
        service_name=coverage.service_name,
        backend_coverage=coverage.backend_coverage,
        frontend_coverage=coverage.frontend_coverage,
        total_tests=coverage.total_tests,
        passed_tests=coverage.passed_tests,
        failed_tests=coverage.failed_tests,
        flaky_tests=coverage.flaky_tests,
        avg_execution_time=coverage.avg_execution_time,
        timestamp=coverage.timestamp,
    )
    db.add(obj)
    try:
        db.commit()
        db.refresh(obj)
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(exc))
    finally:
        db.close()
    return obj

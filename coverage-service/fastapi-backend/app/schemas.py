from datetime import datetime
from pydantic import BaseModel

class CoverageBase(BaseModel):
    service_name: str
    backend_coverage: float = 0.0
    frontend_coverage: float = 0.0
    total_tests: int = 0
    passed_tests: int = 0
    failed_tests: int = 0
    flaky_tests: int = 0
    avg_execution_time: float = 0.0
    timestamp: datetime

class CoverageCreate(CoverageBase):
    pass

class CoverageResponse(CoverageBase):
    id: int

    class Config:
        orm_mode = True

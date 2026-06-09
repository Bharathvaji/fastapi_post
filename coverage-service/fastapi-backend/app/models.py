from sqlalchemy import Column, DateTime, Float, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Coverage(Base):
    __tablename__ = "coverages"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    service_name = Column(String, nullable=False, index=True)
    backend_coverage = Column(Float, default=0.0)
    frontend_coverage = Column(Float, default=0.0)
    total_tests = Column(Integer, default=0)
    passed_tests = Column(Integer, default=0)
    failed_tests = Column(Integer, default=0)
    flaky_tests = Column(Integer, default=0)
    avg_execution_time = Column(Float, default=0.0)
    timestamp = Column(DateTime, nullable=False)

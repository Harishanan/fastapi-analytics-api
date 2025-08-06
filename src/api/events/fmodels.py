from typing import Optional, List
from datetime import datetime
from sqlmodel import SQLModel, Field
from timescaledb import TimescaleModel
from timescaledb.utils import get_utc_now

class PortfolioModel(TimescaleModel, table=True):
    stocks: str
    budget: float
    risk_level: str
    return_pct: Optional[float] = 0.0
    created_at: datetime = Field(default_factory=get_utc_now)

__chunk_time_interval__ = "INTERVAL 1 day"
__drop_after__ = "INTERVAL 3 months"

class PortfolioCreateSchema(SQLModel):
    stocks: str
    budget: float
    risk_level: str
    return_pct: Optional[float] = 0.0

class PortfolioSummarySchema(SQLModel):
    bucket: datetime
    risk_level: str
    avg_return: float
    count: int

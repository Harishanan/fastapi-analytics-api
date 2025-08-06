from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select, func
from sqlalchemy import case
from timescaledb.hyperfunctions import time_bucket
from api.db.session import get_session
from .fmodels import (
    PortfolioModel,
    PortfolioCreateSchema,
    PortfolioSummarySchema
)

router = APIRouter()
DEFAULT_RISK_LEVELS = ["low", "medium", "high"]

@router.post("/", response_model=PortfolioModel)
def create_portfolio(
    payload: PortfolioCreateSchema,
    session: Session = Depends(get_session)
):
    data = payload.model_dump()
    obj = PortfolioModel.model_validate(data)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj

@router.get("/summary/", response_model=List[PortfolioSummarySchema])
def read_portfolio_summary(
    duration: str = Query(default="1 day"),
    risk_levels: Optional[List[str]] = Query(default=None),
    max_budget: Optional[int] = Query(default=None),
    session: Session = Depends(get_session)
):
    lookup_risks = risk_levels if risk_levels else DEFAULT_RISK_LEVELS
    bucket = time_bucket(duration, PortfolioModel.created_at)

    query = (
        select(
            bucket.label("bucket"),
            PortfolioModel.risk_level,
            func.avg(PortfolioModel.return_pct).label("avg_return"),
            func.count().label("count")
        )
        .where(PortfolioModel.risk_level.in_(lookup_risks))
        .group_by(bucket, PortfolioModel.risk_level)
        .order_by(bucket, PortfolioModel.risk_level)
    )

    if max_budget is not None:
        query = query.where(PortfolioModel.budget <= max_budget)

    results = session.exec(query).fetchall()
    return results

from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class MatchStatus(str, Enum):
    SCHEDULED = "scheduled"
    LIVE = "live"
    FINISHED = "finished"
    CANCELLED = "cancelled"


class FootballMatchBase(BaseModel):
    home_team: str = Field(
        ...,
        description="Home team name",
        json_schema_extra={"example": "Team A"}
    )
    away_team: str = Field(
        ...,
        description="Away team name",
        json_schema_extra={"example": "Team B"}
    )
    match_date: datetime = Field(
        ...,
        description="Match date and time",
        json_schema_extra={"example": "2025-09-14T15:00:00Z"}
    )
    location: str = Field(
        ...,
        description="Stadium or venue name",
        json_schema_extra={"example": "100th Avenue"}
    )
    status: MatchStatus = Field(
        default=MatchStatus.SCHEDULED,
        description="Current match status",
        json_schema_extra={"example": "scheduled"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "home_team": "Team A",
                    "away_team": "Team B",
                    "match_date": "2025-09-14T15:00:00Z",
                    "location": "100th Avenue",
                    "status": "scheduled"
                }
            ]
        }
    }


class FootballMatchCreate(FootballMatchBase):
    """Creation payload for a Football Match."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "home_team": "A1",
                    "away_team": "B1",
                    "match_date": "2025-04-20T20:00:00Z",
                    "location": "101th Avenue",
                    "status": "scheduled"
                }
            ]
        }
    }


class FootballMatchUpdate(BaseModel):
    """Partial update for a Football Match; supply only fields to change."""
    home_team: Optional[str] = Field(None, json_schema_extra={"example": "A"})
    away_team: Optional[str] = Field(None, json_schema_extra={"example": "B"})
    match_date: Optional[datetime] = Field(None, json_schema_extra={"example": "2025-05-10T18:30:00Z"})
    location: Optional[str] = Field(None, json_schema_extra={"example": "Anfield"})
    status: Optional[MatchStatus] = Field(None, json_schema_extra={"example": "live"})

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"status": "live"},
                {"location": "Stadium"},
                {
                    "home_team": "A",
                    "away_team": "B",
                    "status": "finished"
                }
            ]
        }
    }


class FootballMatchRead(FootballMatchBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Match ID",
        json_schema_extra={"example": "123"}
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC)",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"}
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC)",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "123",
                    "home_team": "A",
                    "away_team": "B",
                    "match_date": "2025-03-15T15:00:00Z",
                    "location": "Town",
                    "status": "scheduled",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z"
                }
            ]
        }
    }
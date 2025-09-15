from __future__ import annotations

import os

from typing import Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.pet import PetCreate, PetRead, PetUpdate
from models.football_match import FootballMatchCreate, FootballMatchRead, FootballMatchUpdate

port = int(os.environ.get("FASTAPIPORT", 8000))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
pets: Dict[UUID, PetRead] = {}
football_matches: Dict[UUID, FootballMatchRead] = {}

app = FastAPI(
    title="Pet/Football Match API",
    description="Demo FastAPI app using Pydantic v2 models for Pets and Football Matches",
    version="0.1.0",
)

# -----------------------------------------------------------------------------
# Pet endpoints
# -----------------------------------------------------------------------------
@app.post("/pets", response_model=PetRead, status_code=201)
def create_pet(pet: PetCreate):
    pet_read = PetRead(**pet.model_dump())
    pets[pet_read.id] = pet_read
    return pet_read

@app.get("/pets", response_model=List[PetRead])
def list_pets(
    type: Optional[str] = Query(None, description="Filter by pet type"),
    name: Optional[str] = Query(None, description="Filter by pet name"),
    sex: Optional[str] = Query(None, description="Filter by pet sex"),
):
    results = list(pets.values())

    if type is not None:
        results = [p for p in results if p.type == type]
    if name is not None:
        results = [p for p in results if p.name == name]
    if sex is not None:
        results = [p for p in results if p.sex == sex]

    return results

@app.get("/pets/{pet_id}", response_model=PetRead)
def get_pet(pet_id: UUID):
    if pet_id not in pets:
        raise HTTPException(status_code=404, detail="Pet not found")
    return pets[pet_id]

@app.patch("/pets/{pet_id}", response_model=PetRead)
def update_pet(pet_id: UUID, update: PetUpdate):
    if pet_id not in pets:
        raise HTTPException(status_code=404, detail="Pet not found")
    stored = pets[pet_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    pets[pet_id] = PetRead(**stored)
    return pets[pet_id]

# -----------------------------------------------------------------------------
# Football Match endpoints
# -----------------------------------------------------------------------------
@app.post("/football-matches", response_model=FootballMatchRead, status_code=201)
def create_football_match(match: FootballMatchCreate):
    match_read = FootballMatchRead(**match.model_dump())
    football_matches[match_read.id] = match_read
    return match_read

@app.get("/football-matches", response_model=List[FootballMatchRead])
def list_football_matches(
    home_team: Optional[str] = Query(None, description="Filter by home team"),
    away_team: Optional[str] = Query(None, description="Filter by away team"),
    location: Optional[str] = Query(None, description="Filter by location"),
    status: Optional[str] = Query(None, description="Filter by match status"),
):
    results = list(football_matches.values())

    if home_team is not None:
        results = [m for m in results if m.home_team == home_team]
    if away_team is not None:
        results = [m for m in results if m.away_team == away_team]
    if location is not None:
        results = [m for m in results if m.location == location]
    if status is not None:
        results = [m for m in results if m.status == status]

    return results

@app.get("/football-matches/{match_id}", response_model=FootballMatchRead)
def get_football_match(match_id: UUID):
    if match_id not in football_matches:
        raise HTTPException(status_code=404, detail="Football match not found")
    return football_matches[match_id]

@app.patch("/football-matches/{match_id}", response_model=FootballMatchRead)
def update_football_match(match_id: UUID, update: FootballMatchUpdate):
    if match_id not in football_matches:
        raise HTTPException(status_code=404, detail="Football match not found")
    stored = football_matches[match_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    football_matches[match_id] = FootballMatchRead(**stored)
    return football_matches[match_id]

# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Pet/Football Match API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)

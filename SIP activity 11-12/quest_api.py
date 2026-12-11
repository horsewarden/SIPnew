from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Quest API")


class QuestCreate(BaseModel):
    hearts: int = Field(strict=True, ge=1, le=3)


class Quest(BaseModel):
    quest_id: UUID
    hearts: int


class QuestCreated(BaseModel):
    success: bool
    quest: Quest


quests: dict[UUID, Quest] = {}


@app.post("/quests", response_model=QuestCreated, status_code=201)
def create_quest(payload: QuestCreate) -> QuestCreated:
    quest = Quest(quest_id=uuid4(), hearts=payload.hearts)
    quests[quest.quest_id] = quest
    return QuestCreated(success=True, quest=quest)


@app.get("/quests/{quest_id}", response_model=Quest)
def get_quest(quest_id: UUID) -> Quest:
    quest = quests.get(quest_id)
    if quest is None:
        raise HTTPException(status_code=404, detail="Quest not found")
    return quest
from pydantic import BaseModel
from typing import List, Optional

class ProblemQuery(BaseModel):
    problem: str
    mode: str = "Free Chat" # modes: Decision Engine, Daily Guidance, Reflection Tool, Free Chat

class ResponseBlock(BaseModel):
    teaching: str
    meaning: str
    story: str
    connection: str
    actionable_steps: List[str]

class ClassificationResult(BaseModel):
    category: str
    confidence: float

class GitaVerse(BaseModel):
    chapter: int
    verse: int
    translation: str
    commentary: str
    themes: List[str]

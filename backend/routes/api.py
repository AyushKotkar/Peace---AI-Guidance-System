from fastapi import APIRouter
from models.schemas import ProblemQuery, ResponseBlock
from services.rag_pipeline import generate_rag_response

router = APIRouter()

@router.post("/ask", response_model=ResponseBlock)
async def ask_gita(query: ProblemQuery):
    """Free Chat mode endpoint for general life queries."""
    result = generate_rag_response(query.problem, mode="Free Chat")
    return ResponseBlock(**result)

@router.post("/daily", response_model=ResponseBlock)
async def daily_guidance():
    """Provides a daily teaching and story."""
    # Just a general query for daily wisdom
    result = generate_rag_response("I need my daily spiritual guidance and thought of the day.", mode="Daily Guidance")
    return ResponseBlock(**result)

@router.post("/decision", response_model=ResponseBlock)
async def decision_engine(query: ProblemQuery):
    """Helps the user make a tough choice based on dharma (duty)."""
    result = generate_rag_response(query.problem, mode="Decision Engine")
    return ResponseBlock(**result)

@router.post("/reflection", response_model=ResponseBlock)
async def reflection_tool(query: ProblemQuery):
    """Ask deep introspective questions."""
    result = generate_rag_response(query.problem, mode="Reflection Tool")
    return ResponseBlock(**result)

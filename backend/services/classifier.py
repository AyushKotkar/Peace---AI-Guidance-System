import os
from dotenv import load_dotenv
from google.generativeai import configure, GenerativeModel

load_dotenv()
configure(api_key=os.getenv("GEMINI_API_KEY"))
model = GenerativeModel("gemini-3-flash-preview")

CATEGORIES = ["fear", "confusion", "attachment", "duty", "failure", "purpose"]

def classify_problem(problem_text: str) -> str:
    """Classifies user input into predefined categories using LLM."""
    prompt = f"""
    Given the following user problem, classify it into EXACTLY ONE of these categories: 
    {', '.join(CATEGORIES)}.
    
    Return ONLY the category name. If none fit well, choose the closest one.
    
    User Problem: {problem_text}
    
    Category:
    """
    try:
        response = model.generate_content(prompt)
        category = response.text.strip().lower()
        if category in CATEGORIES:
            return category
    except Exception as e:
        print(f"Classification Error: {e}")
        pass
    
    # Fallback to simple rule-based if LLM fails
    problem_lower = problem_text.lower()
    if any(word in problem_lower for word in ['scared', 'afraid', 'panic', 'worry', 'anxious']): return 'fear'
    if any(word in problem_lower for word in ['stuck', 'lost', 'decide', 'not sure']): return 'confusion'
    if any(word in problem_lower for word in ['cant let go', 'miss', 'obsessed']): return 'attachment'
    if any(word in problem_lower for word in ['should i', 'responsibility', 'work']): return 'duty'
    if any(word in problem_lower for word in ['failed', 'lose', 'mistake', 'bad']): return 'failure'
    
    return 'purpose' # default

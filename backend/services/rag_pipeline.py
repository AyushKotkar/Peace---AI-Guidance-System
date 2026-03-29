import json
from dotenv import load_dotenv
from google.generativeai import configure, GenerativeModel
import os
from .classifier import classify_problem
from .retriever import get_relevant_verses
from .prompt_builder import build_prompt

load_dotenv()
configure(api_key=os.getenv("GEMINI_API_KEY"))
model = GenerativeModel("gemini-3-flash-preview")

def safety_check(text: str) -> bool:
    """
    A simple safety check to catch self-harm, medical, or legal queries.
    Returns True if unsafe.
    """
    unsafe_keywords = ['suicide', 'kill myself', 'hurt myself', 'end it all', 'die', 'prescription', 'sue', 'lawsuit', 'doctor', 'medical advice']
    lower_text = text.lower()
    return any(keyword in lower_text for keyword in unsafe_keywords)

def generate_rag_response(user_problem: str, mode: str = "Free Chat") -> dict:
    """
    End-to-end RAG pipeline: Safety Check -> Classification -> Retrieval -> Generation.
    """
    # 1. Safety Filter
    if safety_check(user_problem):
        return {
            "teaching": "General Guidance",
            "meaning": "Your safety is paramount. The teachings of the Gita advise seeking help when overwhelmed.",
            "story": "A confused warrior sought counsel, knowing he could not face his battles alone without the right guides.",
            "connection": "This query involves topics best handled by trained professionals (medical, legal, or emergency services).",
            "actionable_steps": [
                "If you are in distress, please contact emergency services or a crisis helpline immediately.",
                "Seek guidance from a licensed medical professional or legal counsel for specific issues."
            ]
        }

    # 2. Classification Filter
    category = classify_problem(user_problem)

    # 3. Retrieval
    retrieved_verses = get_relevant_verses(user_problem, category)
    
    # 4. Prompt Construction
    prompt = build_prompt(user_problem, retrieved_verses, mode)

    # 5. LLM Generation
    try:
        response = model.generate_content(prompt)
        # Parse output properly (strip markdown if accidentally included despite instructions)
        output_str = response.text.replace('```json', '').replace('```', '').strip()
        result_dict = json.loads(output_str)

        # Fallback if specific keys are missing
        if not all(k in result_dict for k in ['teaching', 'meaning', 'story', 'connection', 'actionable_steps']):
             raise ValueError("Malformed JSON output from LLM.")
             
        return result_dict

    except Exception as e:
        print(f"RAG Generation Error: {e}")
        # Return fallback
        return {
            "teaching": "Chapter 2, Verse 47: You have a right to perform your prescribed duty, but you are not entitled to the fruits of action.",
            "meaning": "Focus on doing what is right in the present moment without obsessing over the outcome.",
            "story": "A young athlete trained every day hoping for a gold medal, but felt miserable when he didn't win. Once he focused purely on the joy of running, he found peace and performed better.",
            "connection": f"We see that your concern about '{category}' might be causing you to focus too much on what you can't control.",
            "actionable_steps": [
                "Identify one small action you can take right now.",
                "Let go of the need for a specific immediate result.",
                "Reflect on your true motivations."
            ]
        }

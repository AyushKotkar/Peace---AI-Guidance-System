import json
import ast

def build_prompt(user_problem: str, retrieved_verses: list, mode: str) -> str:
    """Constructs the prompt for Gemini, enforcing RAG and output structure."""
    context_str = ""
    for i, v in enumerate(retrieved_verses):
        context_str += f"Verse {v.get('chapter', '?')}-{v.get('verse', '?')}: {v.get('translation', '')} ({v.get('commentary', '')})\n"

    mode_context = {
        "Free Chat": "Be supportive, compassionate, and wise.",
        "Decision Engine": "Help the user weigh their options and make a firm, righteous choice based on duty.",
        "Daily Guidance": "Provide a brief, uplifting daily spiritual thought grounded in the Gita.",
        "Reflection Tool": "Ask deep, introspective questions to help the user look inward."
    }.get(mode, "Be supportive.")

    # The Prompt Template
    prompt = f"""
    You are an expert guide applying the teachings of the Bhagavad Gita to modern life problems.
    You must base your answer ONLY on the provided context. Do NOT hallucinate teachings outside the context.
    
    Mode: {mode} ({mode_context})
    User Problem: "{user_problem}"
    
    Retrieved Verses Context:
    {context_str}

    Your response MUST be valid JSON (do NOT include Markdown ```json formatting) in the exact following structure:
    {{
      "teaching": "Chapter X, Verse Y: <The exact translation of the chosen verse>",
      "meaning": "A clear, modern explanation of what the verse means.",
      "story": "A short, realistic 3-5 line story that directly supports the teaching (No fantasy, highly relatable).",
      "connection": "How this teaching and story directly address the user's specific problem in {mode} mode.",
      "actionable_steps": [
        "Step 1",
        "Step 2",
        "Step 3"
      ]
    }}
    
    Ensure your generated JSON is properly escaped and can be parsed programmatically. No extra text, nothing outside the JSON block.
    """
    
    return prompt

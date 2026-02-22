import json
import os
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def load_design_system():
    with open("design_system.json", "r") as f:
        return json.load(f)

def clean_llm_output(raw_output: str) -> str:
    """
    Cleans model output to ensure only Angular code is returned.
    Removes explanations, markdown fences, and extra text.
    """

    # Remove markdown fences
    code = raw_output.replace("```typescript", "").replace("```", "").strip()

    # Remove explanation sections if present
    explanation_keywords = ["Explanation", "Here is", "Changes made", "Summary"]
    for keyword in explanation_keywords:
        if keyword in code:
            code = code.split(keyword)[0].strip()

    # Optional: keep only content starting from first import or @Component
    match = re.search(r"(import\s.*|@Component\s*\()", code)
    if match:
        code = code[match.start():]

    return code.strip()

def generate_component(user_prompt):
    design_system = load_design_system()
    allowed_colors = list(design_system["colors"].values())

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1
    )

    prompt = f"""
Generate an Angular standalone component.

STRICT RULES:
- Output ONLY Angular TypeScript code.
- Do NOT include explanations.
- Do NOT include markdown.
- Use Tailwind CSS only.
- No styles array.
- No CSS variables.
- No :root.
- No hover states.
- Must include standalone: true.
- Use ONLY these hex colors exactly:
{allowed_colors}
- Do NOT create new shades.
- If user asks for an unsupported color, replace it with the closest allowed color.

User request:
{user_prompt}

Return only valid Angular component code.
"""

    response = llm.invoke(prompt)

    cleaned_code = clean_llm_output(response.content)

    return cleaned_code
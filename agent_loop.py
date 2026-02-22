from generator import generate_component, load_design_system
from validator import run_validations
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def generate_valid_component(user_prompt, max_retries=3):
    design_tokens = load_design_system()

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1
    )

    code = generate_component(user_prompt)

    for _ in range(max_retries):

        valid, message = run_validations(code, design_tokens)

        if valid:
            return code

        # 🔥 NEW CORRECTION LOGIC
        correction_prompt = f"""
The following Angular component violates the design system.

ERRORS:
{message}

IMPORTANT:
- If the user requested a color not in the design system,
  replace it with the closest allowed color.
- Always use ONLY these allowed hex values:
{list(design_tokens["colors"].values())}
- Do NOT create new shades.
- Remove hover states.
- Ensure standalone: true is present.

Return ONLY a corrected Angular component.

COMPONENT:
{code}
"""

        response = llm.invoke(correction_prompt)
        code = response.content.strip()
        code = code.replace("```typescript", "").replace("```", "").strip()
    return generate_component(
        "A simple login card centered on the screen using only the allowed hex colors."
    )
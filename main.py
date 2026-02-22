from generator import generate_component, load_design_system
from validator import run_validations
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def generate_valid_component(user_prompt, max_retries=2):
    design_tokens = load_design_system()

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.1
    )

    code = generate_component(user_prompt)

    for _ in range(max_retries + 1):

        valid, message = run_validations(code, design_tokens)

        if valid:
            return code

        # silent correction
        correction_prompt = f"""
The following Angular component violates the design system rules.

ERRORS:
{message}

Fix the component while strictly following:
- Tailwind CSS only
- Raw hex colors from design system only
- No CSS variables
- No styles array
- Must include standalone: true
- No invented colors

Return ONLY corrected Angular code.

COMPONENT:
{code}
"""
        response = llm.invoke(correction_prompt)
        code = response.content.strip()

    return None


def main():
    user_prompt = input("Describe the component:\n> ")

    final_code = generate_valid_component(user_prompt)

    if final_code:
        with open("generated.component.ts", "w") as f:
            f.write(final_code)

        print("\n✅ Component generated successfully!")
        print("Saved to generated.component.ts\n")
        print(final_code)
    else:
        print("\n❌ Unable to generate a valid component.")
        print("Please try simplifying your request.")


if __name__ == "__main__":
    main()
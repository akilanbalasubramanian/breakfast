
"""
=========================================================
PROJECT  : Healthy Breakfast Ideas Generator
FRAMEWORK: LangChain
MODEL    : GPT-4o-mini
FILE     : breakfast.py
=========================================================
"""

import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# =========================================================
# STEP 2: INITIALIZE CHATOPENAI MODEL
# =========================================================

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
)


# =========================================================
# STEP 3: CREATE THE PROMPT
# =========================================================

prompt = """
Act as a professional healthy breakfast assistant.

Generate exactly 5 healthy breakfast ideas.

Requirements:
1. Include nutritious ingredients.
2. Prefer protein-rich foods.
3. Include fibre-rich ingredients.
4. Include fruits and vegetables.
5. Avoid excessive sugar and processed foods.
6. Suggest practical breakfast options.

Output format:
1. Breakfast idea
2. Breakfast idea
3. Breakfast idea
4. Breakfast idea
5. Breakfast idea

Important:
- Generate exactly 5 ideas.
- Number each idea from 1 to 5.
- Write one idea per line.
- Do not provide an introduction.
- Do not provide a conclusion.
- Do not include additional explanations.
"""


# =========================================================
# STEP 4: INVOKE THE LANGUAGE MODEL
# =========================================================

def generate_breakfast_ideas():

    try:

        print("\n" + "=" * 55)
        print("       HEALTHY BREAKFAST IDEAS GENERATOR")
        print("=" * 55)

        print("\nGenerating 5 healthy breakfast ideas...\n")

        # Send prompt to the LLM
        reply = llm.invoke(prompt)

        # Extract only the response text
        result = reply.content

        return result

    except Exception as error:

        print("\nError while generating breakfast ideas.")
        print(f"Error details: {error}")

        return None


# =========================================================
# STEP 5: DISPLAY THE MODEL RESPONSE
# =========================================================

def main():

    breakfast_ideas = generate_breakfast_ideas()

    if breakfast_ideas:

        print("-" * 55)
        print("             GENERATED BREAKFAST IDEAS")
        print("-" * 55)

        # Print only the text, not the complete message object
        print(breakfast_ideas)

        print("\n" + "=" * 55)
        print("             GENERATION COMPLETED")
        print("=" * 55)


# =========================================================
# STEP 6: APPLICATION ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()


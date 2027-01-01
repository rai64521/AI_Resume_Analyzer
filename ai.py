# from openai import OpenAI
# import json

# client = OpenAI(
#     api_key="OPENAI_API_KEY"
# )

# def analyze_resume(resume_text, user_goal):
#     prompt = f"""
#     You are a senior software engineer and hiring manager.
    
#     Evaluate the resume based on the user's goal.
    
#     User goal: "{user_goal}"
    
#     STRICT RULES:
#     - Extractonly  relevant skills for this goal
#     - Remove irrelevent tools [excel for backend, etc]
#     - Identify real gaps
#     - Generate roadmap only for missing fileds
#     - Make output DIFFERENT based on goal
    
#     Return only JSON:
#     {{
#     "skills": [],
#     "missing_skills": [],
#     "roadmap": [],
#     "interview_question": []
#     }}
    
#     Resume:
#     {resume_text}
    
#     """
    
#     try:
#         response = client.chat.completions.create(
#             model="gpt-4.1-mini",
#             temperature=0.3,
#             messages=[
#                 {"role": "system", "content":"You're a strict hiring manager."},
#                 {"role": "user", "content":prompt}
#             ]
#         )
        
#         content = response.choices[0].message.content.strip()
        
#         start = content.find("{")
#         end = content.rfind("}")+1
        
#         return json.loads(content[start:end])
    
#     except Exception as e:
#         return{
#             "skills":[],
#             "missing_skills":[],
#             "roadmap":[],
#             "interview_questions":[],
#             "error": str(e)
#         }
    

# Gemini API 


import json
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load GEMINI_API_KEY from the project's .env file.
# load_dotenv()
load_dotenv(override=True)


MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

import hashlib

key = os.getenv("GEMINI_API_KEY", "")

print("AI FILE:", os.path.abspath(__file__))
print("API KEY LOADED:", bool(key))
print("KEY LENGTH:", len(key))
print(
    "KEY FINGERPRINT:",
    hashlib.sha256(key.encode()).hexdigest()[:12] if key else "MISSING"
)
print("MODEL:", MODEL_NAME)

# MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def analyze_resume(resume_text, user_goal):
    """
    Analyze a resume for the requested career goal using Gemini.
    Return keys expected by the existing dashboard template.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "skills": [],
            "missing_skills": [],
            "Roadmap": [],
            "interview_questions": [],
            "error": "GEMINI_API_KEY is missing. Add it to the .env file in the project folder."
        }

    if not resume_text or not str(resume_text).strip():
        return {
            "skills": [],
            "missing_skills": [],
            "Roadmap": [],
            "interview_questions": [],
            "error": "Resume text is empty. Paste resume text or upload a readable PDF/DOCX file."
        }

    prompt = f"""
You are a senior software engineer and experienced hiring manager.

Evaluate the resume only for the user's stated career goal.

User goal: {user_goal}

STRICT RULES:
- Extract only skills relevant to this specific goal.
- Ignore irrelevant tools and skills.
- Identify realistic skill gaps for this role.
- Create a practical roadmap only for skills that are missing.
- Make the analysis specific to the user's goal; do not return generic results.
- Do not claim the candidate has a skill unless it is supported by the resume.
- Return concise, useful interview questions relevant to the goal.

Return a JSON object with exactly these keys:
{{
  "skills": ["relevant skills found in the resume"],
  "missing_skills": ["important skills missing for the target role"],
  "Roadmap": ["actionable learning steps for the missing skills"],
  "interview_questions": ["role-specific interview questions"]
}}

Resume:
{resume_text}
"""

    try:
        client = genai.Client(api_key=api_key)

        # Retry Gemini API up to 3 times for temporary 503 errors
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.3,
                        response_mime_type="application/json"
                    )
                )
                break

            except Exception as api_error:
                error_text = str(api_error).upper()

                if (
                    ("503" in error_text or "UNAVAILABLE" in error_text)
                    and attempt < 2
                ):
                    time.sleep(2 ** (attempt + 1))
                    continue

                raise

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response. Please try again."
            )

        result = json.loads(response.text)

        # Keep the response shape stable for the existing frontend.
        return {
            "skills": result.get("skills", []),
            "missing_skills": result.get("missing_skills", []),
            "Roadmap": result.get("Roadmap", result.get("roadmap", [])),
            "interview_questions": result.get(
                "interview_questions",
                result.get("interview_question", [])
            )
        }

    except json.JSONDecodeError:
        return {
            "skills": [],
            "missing_skills": [],
            "Roadmap": [],
            "interview_questions": [],
            "error": "Gemini returned an invalid JSON response. Please try again."
        }

    except Exception as e:
        return {
            "skills": [],
            "missing_skills": [],
            "Roadmap": [],
            "interview_questions": [],
            "error": str(e)
        }
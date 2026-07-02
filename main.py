from fastapi import FastAPI
from chatbot import search_catalog
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()


@app.get("/")
def home():
    return {"message": "SHL AI Chatbot is running!"}


# 👇 ADD THESE 4 LINES HERE
@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/chat")
def chat(query: str):

    results = search_catalog(query)

    catalog = ""

    for _, item in results:
        catalog += f"""
Name: {item['name']}
Description: {item['description']}
Job Levels: {', '.join(item['job_levels'])}
Duration: {item['duration']}
Link: {item['link']}

"""

    prompt = f"""
You are an SHL Assessment Recommendation Assistant.

Rules:
1. Recommend ONLY assessments present in the catalog below.
2. If the user's request is incomplete, ask ONLY ONE clarification question.
3. If enough information is available, recommend between 3 and 5 assessments.
4. For every recommendation include:
   - Assessment Name
   - Why it matches
   - Duration
   - Job Levels
   - Link
5. Never invent assessment names.
6. If the user asks to compare assessments, compare ONLY assessments from the catalog.
7. If nothing matches, clearly state that no suitable SHL assessment exists in the catalog.

User Request:
{query}

Catalog:
{catalog}
"""

    response = model.generate_content(prompt)

    return {"response": response.text}
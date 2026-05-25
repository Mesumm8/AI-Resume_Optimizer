from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types  # Imported for structured schemas
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

app = FastAPI(title="AI Resume Optimizer Core API")

# 1. This handles the data coming IN from Streamlit
class OptimizationRequest(BaseModel):
    resume_text: str
    job_description: str

# 2. This defines the exact structure we want OUT from Gemini
class OptimizationResponseSchema(BaseModel):
    ats_match_score: int
    missing_skills: str
    structural_adjustment: str

@app.get("/")
def read_root():
    return {"status": "online", "service": "Resume Optimization Core"}

@app.post("/api/v1/optimize")
def optimize_resume(payload: OptimizationRequest):
    if not payload.resume_text or not payload.job_description:
        raise HTTPException(status_code=400, detail="Missing text fields.")
    
    if not api_key:
        raise HTTPException(status_code=500, detail="AI Gateway Key Configuration Missing.")

    try:
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
        You are an expert HR Executive and Applicant Tracking System (ATS) Auditor.
        Analyze the following Resume against the Job Description.
        
        RESUME:
        {payload.resume_text}
        
        JOB DESCRIPTION:
        {payload.job_description}
        """
        
        # Call Gemini forcing it to respond exactly like our Pydantic Schema
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=OptimizationResponseSchema,
            ),
        )
        
        # Because we used response_schema, response.text is guaranteed to be clean JSON matching our class!
        import json
        structured_data = json.loads(response.text)
        
        return structured_data

    except Exception as e:
        # This will catch and print any deeper issues to your console
        print(f"CRITICAL BACKEND ERROR: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal Engine Error: {str(e)}")
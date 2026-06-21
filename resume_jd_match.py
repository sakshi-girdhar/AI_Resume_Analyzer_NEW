import os
from pypdf import PdfReader
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# .env file se API Key load karne ke liye
load_dotenv()

# 1. Resume PDF Read karein
reader = PdfReader("resume.pdf")
resume_text = ""
for page in reader.pages:
    text = page.extract_text()
    if text:
        resume_text += text

# 2. Job Description Read karein
with open("job_description.txt", "r", encoding="utf-8") as f:
    jd = f.read()

# 3. Gemini Model Initialize karein (Free Model)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# 4. Prompt taiyar karein
prompt = f"""
You are an ATS Resume Analyzer. Compare the Resume with the Job Description.

Give:
1. ATS Score (0-100)
2. Match Percentage
3. Missing Skills
4. Strengths
5. Improvement Suggestions

Resume:
{resume_text}

Job Description:
{jd}
"""

# 5. Result print karein
print("Analyzing Resume and Job Description using Gemini AI... Please wait...\n")
response = llm.invoke(prompt)

print("--- AI Analysis Result ---")
print(response.content)
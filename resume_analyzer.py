import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pypdf import PdfReader

# .env file se API key load karne ke liye
load_dotenv()

# 1. PDF file se text extract karein
reader = PdfReader("resume.pdf")
resume_text = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        resume_text += text

# 2. Gemini Model ko Initialize karein (Free Model: gemini-2.5-flash)
# Ensure karein ki aapke .env file mein GEMINI_API_KEY set ho
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# 3. Prompt taiyar karein
prompt = f"""
Analyze this resume.

Give:
1. ATS Score out of 100
2. Top Strengths
3. Missing Skills
4. Improvement Suggestions

Resume:
{resume_text}
"""

# 4. Gemini se response lein aur print karein
print("Analyzing resume with Gemini AI... Please wait...\n")
response = llm.invoke(prompt)

print("--- AI Analysis Result ---")
print(response.content)
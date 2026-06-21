from flask import Flask, request
from pypdf import PdfReader
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# .env file se GOOGLE_API_KEY load karne ke liye
load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1 style="color:blue;">🤖 AI Resume Analyzer</h1>
    <h3>Upload Resume</h3>
    <form action="/analyze" method="POST" enctype="multipart/form-data">
        <input type="file" name="resume" required>
        <br><br>
        <h3>Paste Job Description</h3>
        <textarea name="jd" rows="12" cols="80" required></textarea>
        <br><br>
        <input type="submit" value="Analyze Resume">
    </form>
    """

@app.route("/analyze", methods=["POST"])
def analyze():
    # 1. PDF File receive aur save karna
    file = request.files["resume"]
    file.save("resume.pdf")
    
    # 2. PDF se text extract karna
    reader = PdfReader("resume.pdf")
    resume_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text
            
    # 3. Form se Job Description lena
    jd = request.form["jd"]
    
    # 4. Free Gemini Model initialize karna
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    
    # 5. Aapka Prompt Template
    prompt = f"""
    You are an expert ATS Resume Analyzer.
    Analyze the resume against the job description.
    Return the result in this format:

    ATS Score: XX/100
    Match Percentage: XX%

    Strengths:
    - point 1
    - point 2

    Missing Skills:
    - skill 1
    - skill 2

    Resume Improvements:
    - suggestion 1
    - suggestion 2

    Interview Readiness:
    - Beginner / Intermediate / Strong

    Resume:
    {resume_text}

    Job Description:
    {jd}
    """
    
    # 6. Gemini API ko call karna
    response = llm.invoke(prompt)
    
    # 7. CHALANE KA TARIKA: Report ko local file mein save karna
    with open("analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(response.content)
        
    # 8. Browser par result display karna
    return f"""
    <h1>Analysis Result</h1>
    <pre style="white-space: pre-wrap; font-family: monospace; background: #f4f4f4; padding: 15px;">{response.content}</pre>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
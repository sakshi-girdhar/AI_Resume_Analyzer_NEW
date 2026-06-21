# AI Resume Analyzer 🤖

A GenAI-powered resume analysis system built using the **Free Gemini API**, **LangChain**, **Flask**, and **Prompt Engineering**. This application extracts text from a PDF resume, compares it against a provided Job Description, and generates a detailed ATS compatibility report.

## 🌟 Features
- **Resume PDF Upload:** Extracts text cleanly using `pypdf`.
- **Job Description Matching:** Accepts dynamic text inputs for target job roles.
- **AI-Powered ATS Scoring:** Evaluates the match profile out of 100 using `gemini-2.5-flash`.
- **Skill Gap Analysis:** Highlights exact missing skills and key strengths.
- **Automated Logging:** Saves every analysis directly into an `analysis_report.txt` file locally.

## 🛠️ Technologies Used
- Python
- Flask (Web Framework)
- Google Gemini API (`langchain-google-genai`)
- PyPDF (PDF Parsing)
- Dotenv (Environment Management)

## 🚦 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-link>
   cd AI_Resume_Analyzer
from pypdf import PdfReader

# PDF file ko load karein
reader = PdfReader("resume.pdf")
text = ""

# Har ek page se text extract karein
for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

# Poora text terminal mein print karein
print("--- Extracted Resume Text ---")
print(text)
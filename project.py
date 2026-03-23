import streamlit as st
import os
from google import genai
import PyPDF2 as pdf
from dotenv import load_dotenv

# .env file se API key load karna
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Client initialize karna (Naya Tarika)
client = genai.Client(api_key="AIzaSyBzAnb5yI1dsoIVxvc6bpfLN6wdprLFQMQ")


def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in range(len(reader.pages)):
        text += str(reader.pages[page].extract_text())
    return text

def get_gemini_response(resume_text, jd_text):
    # Prompt define karna
    prompt = f"""
    Act like an experienced ATS (Applicant Tracking System).
    Resume: {resume_text}
    Job Description: {jd_text}
    Provide a match percentage and missing keywords.
    Format: JSON {{ "Match": "%", "Missing": [], "Summary": "" }}
    """
    # Naye package ka function
    response = client.models.generate_content(
        model="gemini-2.5-flash", # Changed to 2.5 Flash to bypass daily limits on 2.0
        contents=prompt
    )

    return response.text

# Streamlit UI
st.title("Smart AI Resume Analyzer")

jd = st.text_area("Paste Job Description:")
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if st.button("Analyze Resume"):
    if uploaded_file and jd:
        with st.spinner('Processing...'):
            text = input_pdf_text(uploaded_file)
            response = get_gemini_response(text, jd)
            st.subheader("Result:")
            st.write(response)
    else:
        st.warning("Please provide both JD and Resume.")
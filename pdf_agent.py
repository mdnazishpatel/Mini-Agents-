import pymupdf
import os
import google
from google import genai
from google.genai import types
from dotenv import load_dotenv


load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def list_pdfs() -> str:
    """List PDF files in current folder."""
    pdfs = [f for f in os.listdir(".") if f.lower().endswith(".pdf")]
    return str(pdfs) if pdfs else "No PDFs found"

def read_pdf(path: str = "test.pdf") -> str:
    """Read all text from a PDF file, with page markers."""
    try:
        doc = pymupdf.open(path)
        pages = []
        for i, page in enumerate(doc, start=1):
            pages.append(f"\n--- PAGE {i} ---\n{page.get_text()}")
        return "".join(pages)
    except Exception as e:
        return f"Error reading PDF: {e}"

chat = gemini_client.chats.create(model="gemini-2.5-flash",
                                  config=types.GenerateContentConfig(
                                      tools=[list_pdfs, read_pdf],
                                      system_instruction="""You are a PDF Q&A agent.
                                        Default PDF is test.pdf. If user names another PDF, read that one.
                                        Call read_pdf once, then answer follow-ups from memory, do not re-read same PDF.
                                        Answer ONLY from the PDF. Cite page like (Page 2).
                                        If answer is not in PDF, say: Not found in this PDF.
                                        Be concise, use bullets/tables when comparing."""
                                  ))

print("PDF Q&A ready. Ask about test.pdf, type exit to quit")
while True:
    msg = input("\nYOU: ")
    if msg.lower() == "exit":
        break
    response = chat.send_message(msg)
    print("Agent", response.text)
    


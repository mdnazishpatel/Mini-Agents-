import os
import re
from google import genai
from google.genai import types
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_transcript(url: str) -> str:
    """Get transcript text from a YouTube URL."""
    match = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", url)
    if not match:
        return "Invalid YouTube URL"
    try:
        fetched = YouTubeTranscriptApi().fetch(match.group(1))
        return " ".join(snippet.text for snippet in fetched)
    except Exception as e:
        return f"Error getting transcript: {e}"

chat = gemini_client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        tools=[get_transcript],
        system_instruction="""You are a YouTube summarizer agent.
When user gives a YouTube URL, call get_transcript first.
Then give:
1. TL;DR in 2 lines
2. Key points as bullets
3. Best quote or insight
4. Who should watch this
After summarizing, answer follow-up questions using the transcript. Do not call get_transcript again for same video."""
    )
)

print("YT Summarizer ready. Paste a link, type exit to quit")
while True:
    msg = input("\nYOU: ")
    if msg.lower() == "exit":
        break
    response = chat.send_message(msg)
    print("\nAGENT:", response.text)
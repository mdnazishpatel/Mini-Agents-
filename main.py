import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# --- FAKE INBOX (we replace this with Gmail later) ---
INBOX = [
    {"thread_id": 123, "from": "Propily", "subject": "Interview", "body": "Hi Nazish, are you free for an interview tomorrow?"},
    {"thread_id": 124, "from": "Tai Labs", "subject": "Application Update", "body": "Thanks for applying, we will review your CV."},
    {"thread_id": 125, "from": "Platvix", "subject": "Voice Agent", "body": "Can you demo the investor agent on Friday?"},
]

# --- TOOLS: normal Python functions ---
def search_emails(query: str) -> dict:
    """Search inbox by sender name or keyword"""
    print(f"[TOOL] search_emails('{query}')")
    results = [m for m in INBOX if query.lower() in m["from"].lower() or query.lower() in m["body"].lower()]
    return {"results": results}

def send_email(thread_id: int, body: str) -> dict:
    """Send a reply email to a thread"""
    print(f"[TOOL] send_email(thread={thread_id}) -> {body}")
    return {"status": "sent", "thread_id": thread_id}

TOOLS = {"search_emails": search_emails, "send_email": send_email}

# --- AGENT LOOP ---
def run_agent(goal):
    print(f"\nGoal: {goal}\n")
    
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            tools=[search_emails, send_email],  # Gemini reads the docstrings
            system_instruction="You are a mail agent. Use tools to complete the goal. Don't guess emails, always search first."
        )
    )
    
    response = chat.send_message(goal)

    for step in range(10):
        # Did Gemini want to call a tool?
        if not response.function_calls:
            print(f"\nAgent: {response.text}")
            break

        # Act: run every tool Gemini asked for
        tool_responses = []
        for call in response.function_calls:
            print(f"Step {step+1}: Gemini chose -> {call.name}({call.args})")
            result = TOOLS[call.name](**call.args)
            
            tool_responses.append(
                types.Part.from_function_response(name=call.name, response=result)
            )
        
        # Observe: send tool result back, loop again
        response = chat.send_message(tool_responses)

# Try it
run_agent("Who mailed me about a demo? Reply to them that Friday works")
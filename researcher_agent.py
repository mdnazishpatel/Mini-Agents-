#Initial imports
import os
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

HEADERS = {"User-Agent": "NazishResearchAgent/1.0"}

#TOOLS
def search_wikipedia(query:str)-> dict:
    """search wikipedia for a topic and return top matching titles"""
    print(f"[TOOL] search_wikipedia('{query}')")
    url = "https://en.wikipedia.org/w/api.php"
    parmas = {"action": "query", "list":"search", "srsearch":query, "format":"json", "srlimit": 5}
    data = requests.get(url, params=parmas, headers=HEADERS).json()
    results = [{"title": r["title"], "snippet":r["snippet"]}
                for r in data["query"]["search"]]
    return {"search": results}

def get_wikipedia_page(title:str)-> dict:
    """Get summary of a specific Wikipedia page by exact title"""
    print(f"[TOOL] get_wkipedia_page('{title}')")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title.replace(' ', '_')}"
    data = requests.get(url, headers=HEADERS).json()
    return {
        "title": data.get("title"),
        "summary": data.get("extract"),
        "url": data.get("content_urls", {}).get("desktop", {}).get("page")
    }

def search_web(query:str)-> dict:
    """Search the web using DuckDuckGo for recent / general info"""
    print(f"[TOOL] search_web('{query}')")
    url = "https://api.duckduckgo.com/"
    params = {"q": query, "format": "json", "no_html":1}
    data = requests.get(url, params=params, headers=HEADERS).json()
    topics = []
    for t in data.get("RelatedTopics", [])[:5]:
        if "Text" in t:
            topics.append({"text":t["text"], "url": t.get("FirstURL")})
            return {"Abstract": data.get("AbstractText"), "source": data.get("AbstactURL"), "related":topics}

TOOLS = {
    "Search_wikipedia": search_wikipedia,
    "get_wikipedia_page": get_wikipedia_page,
    "search_web": search_web,
}

#Assigining task

chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            tools=[search_wikipedia, get_wikipedia_page, search_web],
            system_instruction="""You are a researcher agent.
            Always search before answering. Use Wikipedia for definitions/facts, web for extra context.
            First search_wikipedia, then get_wikipedia_page for the best title.
            Final answer: simple explanation, key points in bullets, and Sources with URLs at end.
            Don't hallucinate. If tools return nothing, say so."""
                               )
                               )

#Runnning the agent

def run_agent(goal):
    print(f"\nGoal:{goal}/n")
    response = chat.send_message(goal)
    for step in range(10):
        if not response.function_calls:
            print(f"\nAgent:\n{response.text}")
            break
        tool_response = []
        for call in response.function_calls:
            print(f"step {step+1}: Gemini chose-> {call.name}({call.args}')")
            result = TOOLS[call.name](**call.args)
            tool_response.append(types.Part.from_function_response(name=call.name, response=result))
            response = chat.send_message(tool_response)

while True:
    topic = input("\nResearch what? (type exit to stop): ")
    if topic.lower() == "exit":
        break
    run_agent(f"Research this topic and explain it simply: {topic}")



import os, json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

FILE = "task.json"

def load_task():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r")as f:
        return json.load(f)

def save_tasks(task):
    with open(FILE, "w") as f:
        json.dump(task, f, indent=2)

def add_task(task:str, due:str="")-> str:
     """Add a new todo task. due is optional like tomorrow, 2pm, Friday."""
     tasks = load_task()
     tasks.append({"task":task, "due": due, "done": False})
     save_tasks(tasks)
     return f"Added: {task}{due}"

def list_tasks()-> str:
    """list all todo tasks"""
    tasks = load_task()
    if not tasks:
        return "no tasks yet"
    return json.dumps(tasks)

def complete_task(task_number: int)->str:
    """Mark a task as done. task_number starts from 1."""
    tasks = load_task()
    if 1 <= task_number <=len(tasks):
        tasks[task_number-1]["done"] = True
        save_tasks(tasks)
        return f"completed:{tasks[task_number-1]['task']}"
    return "invalid task number"

def delete_task(task_number:int) -> str:
    """Delete a task. task_number starts from 1."""
    tasks = load_task()
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number-1)
        save_tasks(tasks)
        return f"Deleted: {removed['task']}"
    return "Invalid task number"

chat = gemini_client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        tools=[add_task, list_tasks, complete_task, delete_task],
        system_instruction="You are a todo agent. Use tools for every add/list/complete/delete request. Show tasks as a numbered list with [x] for done and [ ] for pending. and if any task is completed remove it from the list"
    )
)

print('TODO agent ready. type exit to quit')
while True:
    msg = input("\nYOU: ")
    if msg.lower() == "exit":
        break
    response = chat.send_message(msg)
    print("agent:", response.text)
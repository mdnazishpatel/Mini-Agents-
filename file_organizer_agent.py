import os
import shutil 
import google
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

FOLDER = "messy_files"

CATEGORIES  = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents":[".pdf",".txt",".docx",".csv"],
    "Videos": [".mp4", ".mkv",",mov"],
    "Audio": [".mp3", ".wav"],
    "programs": [".exe", ".msi"]
}

def list_files()-> str:
    """List all files and folders in the messy folder."""
    return str(os.listdir(FOLDER))

def organizer_files() -> str:
    """organize all files into category folders based on extension."""
    moved = []
    for file in os.listdir(FOLDER):
        path = os.path.join(FOLDER, file)
        if os.path.isdir(path):
            continue
        ext = os.path.splitext(file)[1].lower()
        category = "Others"
        for cat, exts in CATEGORIES.items():
            if ext in exts:
                category = cat
                break
        
        dest_folder = os.path.join(FOLDER, category)
        os.makedirs(dest_folder, exist_ok=True)
        shutil.move(path, os.path.join(dest_folder, file))
        moved.append(f"{file} -> {category}")
    
    return "\n".join(moved) if moved else "Nothing to organize"

def undo_organize() -> str:
    """Undo organizing. Move all files from category folders back to main folder."""
    moved_back = []
    for folder in os.listdir(FOLDER):
        folder_path = os.path.join(FOLDER, folder)
        if not os.path.isdir(folder_path):
            continue
        
        for file in os.listdir(folder_path):
            src = os.path.join(folder_path, file)
            dest = os.path.join(FOLDER, file)
            shutil.move(src, dest)
            moved_back.append(file)
        
        os.rmdir(folder_path)  # delete empty category folder
    
    return f"Moved back: {moved_back}" if moved_back else "Nothing to undo"

chat = gemini_client.chats.create(model="gemini-2.5-flash",
                                          config=types.GenerateContentConfig(
                                              tools=[list_files, organizer_files, undo_organize],
                                              system_instruction="You are a file organizer agent. Use list_files to see files, organizer_files to clean them," \
                                              " undo_organize to move everything back. Always show result clearly."
                                          ))

print("File organizer ready. type exit to quit")
while True:
    msg = input("\n YOU: ")
    if msg.lower() == "exit":
        break
    response = chat.send_message(msg)
    print("AGENT", response.text)


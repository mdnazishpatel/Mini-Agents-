import os
import shutil 
import google
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

FOLDER = "messy_files"

CATEGORIES = {
    "Images": [".jpg", ".png", ".jpeg", ".gif", ".webp"],
    "Documents": [".pdf", ".txt", ".docx", ".csv", ".xlsx", ".html"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "programs": [".exe", ".msi", ".msix", ".apk"]
}

def list_files(folder_path: str = "messy_files") -> str:
    """List files in a folder. folder_path can be messy_files or a full path like C:\\Users\\pc\\Downloads"""
    folder_path = os.path.expanduser(folder_path)
    if not os.path.exists(folder_path):
        return f"Folder not found: {folder_path}"
    return str(os.listdir(folder_path))

def organizer_files(folder_path: str = "messy_files") -> str:
    """Organize files in a folder into category folders."""
    folder_path = os.path.expanduser(folder_path)
    if not os.path.exists(folder_path):
        return f"Folder not found: {folder_path}"
    moved = []
    for file in os.listdir(folder_path):
        path = os.path.join(folder_path, file)
        if os.path.isdir(path):
            continue
        if file == "desktop.ini":
            continue
        ext = os.path.splitext(file)[1].lower()
        category = "Others"
        for cat, exts in CATEGORIES.items():
            if ext in exts:
                category = cat
                break
        dest_folder = os.path.join(folder_path, category)
        os.makedirs(dest_folder, exist_ok=True)
        shutil.move(path, os.path.join(dest_folder, file))
        moved.append(f"{file} -> {category}")
    return "\n".join(moved) if moved else "Nothing to organize"

def undo_organize(folder_path: str = "messy_files") -> str:
    """Undo organizing in a folder. Move files back from category folders."""
    folder_path = os.path.expanduser(folder_path)
    moved_back = []
    for folder in os.listdir(folder_path):
        folder_path_full = os.path.join(folder_path, folder)
        if not os.path.isdir(folder_path_full):
            continue
        for file in os.listdir(folder_path_full):
            shutil.move(os.path.join(folder_path_full, file), os.path.join(folder_path, file))
            moved_back.append(file)
        os.rmdir(folder_path_full)
    return f"Moved back: {moved_back}" if moved_back else "Nothing to undo"

chat = gemini_client.chats.create(model="gemini-2.5-flash",
                                          config=types.GenerateContentConfig(
                                              tools=[list_files, organizer_files, undo_organize],
                                              system_instruction="You are a file organizer agent. Default folder is messy_files. If user gives a path like Downloads, use C:\\Users\\pc\\Downloads. Before organizing any folder other than messy_files, " \
                                              "list files first and ask for confirmation. Only organize after user says yes."
                                          ))

print("File organizer ready. type exit to quit")
while True:
    msg = input("\n YOU: ")
    if msg.lower() == "exit":
        break
    response = chat.send_message(msg)
    print("AGENT", response.text)


<div align="center">

# 🤖 Mini-Agents

**Small AI agents for everyday tasks, built for fun and practice.**

</div>

---

## ✨ What is this?

A collection of simple, single-file agents that show how an LLM can use tools: you type a request, Gemini picks the right Python function, and the agent does the work.

It's a practice playground, and **it's still open**. New everyday agents can be added by anyone.

## 🧰 Meet the agents

| Agent | What it does | Run it |
|---|---|---|
| 📁 **File Organizer** | Sorts files into folders by type, and can undo it | `python file_organizer_agent.py` |
| 📧 **Mail Agent** | Searches a demo inbox and replies (simulated, no real emails are sent) | `python mail_agent.py` |
| 🔎 **Researcher** | Researches a topic using Wikipedia and DuckDuckGo, then explains it simply | `python researcher_agent.py` |
| ✅ **Todo Agent** | Adds, lists, completes and deletes tasks in plain English | `python todo_agent.py` |
| ▶️ **YT Summarizer Agent** | summarize any youtube video with just a link  | `python yt_agent.py` |
| ⏳ **More coming soon** | New agents keep getting added, and yours could be next | |

## 🚀 Quick start

**1. Clone the repo**

```bash
git clone https://github.com/mdnazishpatel/Mini-Agents-.git
cd Mini-Agents-
```

**2. Create a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

**3. Install the dependencies**

```bash
pip install google-genai python-dotenv requests
```

**4. Add your [Gemini API key](https://aistudio.google.com/apikey)** in a `.env` file

```env
GEMINI_API_KEY=your_key_here
```

**5. Run any agent**

```bash
python todo_agent.py
```

Type `exit` to quit the interactive agents. The Mail Agent runs one demo task and stops.

## 💬 Try saying

- **Todo:** "Add finish README, due tomorrow"
- **File Organizer:** "Organize my files", then "Undo that"
- **Researcher:** "How do black holes form?"

> ⚠️ **File Organizer:** create a `messy_files/` folder first and test with copies. Undo pulls files out of *every* subfolder in it, and files with the same name can be overwritten.

## 🤝 Contribute an agent

Beginners are welcome. It doesn't need to be fancy, just useful or fun.

1. Fork the repo
2. Create a branch: `git checkout -b add-weather-agent`
3. Add your agent as `yourname_agent.py`
4. Add it to the table above
5. Open a pull request

**Keep it simple:**

- One agent per file
- Give every tool function a clear docstring, because Gemini reads it
- Never commit API keys, tokens or personal data

## 💡 Agent ideas

- [ ] 🌦️ Weather agent
- [ ] 💸 Expense tracker agent
- [ ] 📰 Daily news summarizer
- [ ] 📅 Study planner agent
- [ ] 📬 Real Gmail support for the Mail Agent

---

<div align="center">

Made with ☕ by [mdnazishpatel](https://github.com/mdnazishpatel)

⭐ Star the repo if you like it, and bring your own agent!

</div>

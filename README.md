# Google ADK Course 🚀

A hands-on learning repository for building AI agents with the **Google Agent Development Kit (ADK)**. It follows the [CampusX](https://www.youtube.com/@campusx-official) Google ADK playlist, with each folder being a small, runnable project that builds on the previous one.

> This is a personal learning log. I keep adding new agents and examples here as I progress through the course, so the repo will grow over time.

---

## 📚 What's inside

| Folder | What it demonstrates |
| ------ | -------------------- |
| [`akash_bot`](./akash_bot) | Minimal `LlmAgent` powered by Groq (`gpt-oss-120b`) through `LiteLlm`. |
| [`google_bot`](./google_bot) | Built-in `google_search` tool for up-to-date answers. |
| [`world_clock_agent`](./world_clock_agent) | A custom **function tool** that returns the time for any IANA timezone. |
| [`tavily_search_agent`](./tavily_search_agent) | Web search with **Tavily**, wrapped for ADK via `LangchainTool`. |
| [`combined_tools_agent`](./combined_tools_agent) | One agent combining a function tool + a third-party (Tavily) tool. |
| [`code_execution_agent`](./code_execution_agent) | `BuiltInCodeExecutor` so the agent can write and run Python. |
| [`structured_output_agent`](./structured_output_agent) | **Pydantic** `output_schema` to extract structured student enquiries. |
| [`ticket_classifier_agent`](./ticket_classifier_agent) | Structured-output ticket classifier using Gemini. |
| [`course_refund_agent`](./course_refund_agent) | Multi-tool refund workflow backed by SQLite, using `ToolContext` and session state. |
| [`session_runner_demo`](./session_runner_demo) | Using the `Runner` + `InMemorySessionService` programmatically. |
| [`runner_chatbot_demo`](./runner_chatbot_demo) | Streamlit chatbot with persistent sessions via `DatabaseSessionService`. |
| [`mcp_agent`](./mcp_agent) | **MCP toolsets**: filesystem server + GitHub MCP server. |
| [`coding_agent`](./coding_agent) | A coding agent with filesystem MCP, a custom shell MCP server, tests, and GitHub tools (with approval gating). |

---

## ✅ Prerequisites

- **Python 3.11+**
- **Node.js / npx** (only for the MCP-based agents: `mcp_agent`, `coding_agent`)
- API keys for the services you want to use (Google Gemini, Groq, NVIDIA NIM, Tavily, GitHub)

---

## ⚙️ Setup

```bash
# 1. Clone the repo
git clone https://github.com/ABSatpute/GoogleADKCourse.git
cd GoogleADKCourse

# 2. Create and activate a virtual environment
python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Environment variables

Each agent reads its own `.env` file from its folder. Copy `.env.example` into the agent folder you want to run and fill in only the keys it needs:

```bash
cp .env.example akash_bot/.env
```

| Variable | Used by |
| -------- | ------- |
| `GOOGLE_API_KEY` | Gemini / Google Search agents |
| `GROQ_API_KEY` | Agents using Groq via `LiteLlm` |
| `NVIDIA_NIM_API_KEY` | Agents using NVIDIA NIM via `LiteLlm` |
| `TAVILY_API_KEY` | Tavily search agents |
| `GITHUB_TOKEN` / `GITHUB_PAT` | `mcp_agent`, `coding_agent` |

> 🔒 `.env` files, the `venv/`, `.adk/` runtime data, and local `*.db` databases are all ignored by git.

---

## ▶️ Running an agent

Most agents are standard ADK packages, so you can launch the built-in dev UI from the repo root and pick the agent you want:

```bash
adk web
```

Or run a single agent from the command line:

```bash
adk run akash_bot
adk run world_clock_agent
```

### Standalone scripts

Some demos are run directly:

```bash
# Programmatic Runner + in-memory sessions
python session_runner_demo/run_agent.py

# Streamlit chatbot with persistent sessions
streamlit run runner_chatbot_demo/app.py
```

### Course refund demo

Create the sample database first, then run the agent:

```bash
python course_refund_agent/setup_database.py
adk run course_refund_agent
```

---

## 🗺️ Progress / roadmap

- [x] Basic LLM agent
- [x] Built-in tools (Google Search)
- [x] Custom function tools
- [x] Third-party tools (Tavily)
- [x] Code execution
- [x] Structured output
- [x] Multi-tool workflow with state
- [x] Sessions & Runner (in-memory + database)
- [x] Streamlit UI
- [x] MCP toolsets (filesystem + GitHub)
- [x] Coding agent with approval gating
- [ ] More to come as I follow the playlist…

---

## 🙏 Credits

- Learning material: [CampusX](https://www.youtube.com/@campusx-official) Google ADK playlist
- Framework: [Google Agent Development Kit](https://google.github.io/adk-docs/)

## 📝 Note

This repository is a learning project. The agents are demos — especially the refund workflow, which uses sample data and never moves real money.

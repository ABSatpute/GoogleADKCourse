# Google ADK Course 🚀

A hands-on learning repository where I build AI agents step by step using the **Google Agent Development Kit (ADK)**. Every folder is a small, runnable project, and each one adds a new concept on top of the previous one — just like a proper course, from hello-world basics all the way to a full coding agent.

> This is my personal learning log. I'll keep adding new agents and examples as I go, so the repo will grow over time.

---

## 🧠 What is Google ADK?

**ADK (Agent Development Kit)** is Google's open-source framework for building AI agents.

Think of it like this:

- A normal LLM answers a single question.
- An **agent** is an LLM that can also **use tools**, **remember conversations**, **call APIs**, **run code**, and **make decisions** to finish a task.

In ADK everything revolves around three simple ideas:

1. **Agent** — the brain. It has a model, an instruction (its job), and a list of tools.
2. **Tool** — something the agent can do. It can be a normal Python function, a built-in tool (like Google Search), a third-party tool (like Tavily), an MCP server, or a code executor.
3. **Session / Runner** — the memory and the loop. A **session** stores the conversation, and the **runner** connects an agent to a session so it can keep talking.

Once these three click, everything else in this repo is just variations of the same pattern. 👇

---

## 📚 What's inside (and what each one teaches)

| Folder | Concept | In plain words |
| ------ | ------- | -------------- |
| [`akash_bot`](./akash_bot) | Basic agent | The smallest possible `LlmAgent`, powered by Groq through `LiteLlm`. |
| [`google_bot`](./google_bot) | Built-in tool | Gives the agent Google Search so it can answer with fresh information. |
| [`world_clock_agent`](./world_clock_agent) | Function tool | A normal Python function the agent can call to get the time anywhere. |
| [`tavily_search_agent`](./tavily_search_agent) | Third-party tool | Web search using Tavily, wrapped for ADK with `LangchainTool`. |
| [`combined_tools_agent`](./combined_tools_agent) | Multiple tools | One agent using a function tool **and** a third-party tool together. |
| [`code_execution_agent`](./code_execution_agent) | Code execution | Lets the agent write and run Python using `BuiltInCodeExecutor`. |
| [`structured_output_agent`](./structured_output_agent) | Structured output | Uses a Pydantic `output_schema` so replies come back as clean data. |
| [`ticket_classifier_agent`](./ticket_classifier_agent) | Structured output | Turns messy support messages into structured tickets with Gemini. |
| [`course_refund_agent`](./course_refund_agent) | Workflow + state | A multi-tool refund flow backed by SQLite, using `ToolContext`. |
| [`session_runner_demo`](./session_runner_demo) | Runner & sessions | How `Runner` + `InMemorySessionService` work under the hood. |
| [`runner_chatbot_demo`](./runner_chatbot_demo) | Persistent sessions | A Streamlit chatbot that remembers chats with `DatabaseSessionService`. |
| [`mcp_agent`](./mcp_agent) | MCP tools | Connects to filesystem + GitHub MCP servers through `McpToolset`. |
| [`coding_agent`](./coding_agent) | Putting it all together | A real coding agent: files, shell, tests, GitHub — with approval gating. |

---

## ✅ Prerequisites

- **Python 3.11+**
- **Node.js / npx** (only needed for the MCP agents: `mcp_agent`, `coding_agent`)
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

Most agents are standard ADK packages. Start the dev UI from the repo root and pick whichever agent you want to play with:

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
# Runner + in-memory sessions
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
- [ ] More to come…

---

## 📝 Note

This repository is a learning project. The agents are demos — especially the refund workflow, which uses sample data and never moves real money.

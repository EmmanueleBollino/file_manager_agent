# 🛠️ Tool-Using Agent for Local File Management

This project implements a tool-using AI agent capable of performing **CRUD** and **query operations** on a local filesystem. The agent can be interacted with via:

- A **Streamlit chat interface**
- An **MCP server**, enabling integration with clients like Claude Desktop
- A **command-line interface (CLI)** (optional)
- A **test suite** using `pytest`

## 📁 Project Structure
```bash
/project-root
├── agents/             # Main agents logic
├── tools/              # Tools implementations
├── chat_interface/     # Streamlit GUI (chat interface)
├── server/             # MCP server
├── tests/              # Test cases using pytest
├── data/               # Sample folder to feed the agent with
├── mcp_config.json     # MCP config for local integration (e.g., Claude Desktop)
├── requirements.txt    # Project dependencies
├── README.md           # You're reading it!
└── .env                # Environment variables (e.g., BASE_DIR)
```

## ⚙️ Setup

### 1. ✅ Create and activate a virtual environment

<details>
<summary>Windows (PowerShell)</summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
</details>

<details>
<summary>Unix/macOS</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

### 2.📦 Install dependencies

```bash
pip install -r requirements.txt
```

### 3. 🔐 Environment Configuration
Create a `.env` file in your root directory with the following content:

```bash
# OpenRouter API key for the model provider
OPENROUTER_API_KEY="sk-or-..."

# File system base directory (all agent operations are constrained here)
BASE_DIR="./data/"
```
- OPENROUTER_API_KEY: Required to authenticate with OpenRouter when using models like GPT-4o or DeepSeek.

- BASE_DIR: Restricts the agent to access and manipulate files only within this directory, ensuring file safety.

### 4. 🖥️ Launch the Streamlit Interface

<details>
<summary>Windows (PowerShell)</summary>

```powershell
$env:PYTHONPATH="."
streamlit run chat_interface/gui.py
```
</details>

<details>
<summary>Unix/macOS</summary>

```bash
PYTHONPATH=. streamlit run chat_interface/gui.py
```

</details>

### 5. 🌐 Launch the MCP Server (Claude Desktop Integration)

<details>
<summary>Windows (PowerShell)</summary>

```powershell
$env:PYTHONPATH="."
python server/mcp_server.py
```
</details>

<details>
<summary>Unix/macOS</summary>

```bash
PYTHONPATH=. python server/mcp_server.py
```

</details>

### 6. 🧠 MCP Setup in Claude Desktop
1. Open `mcp_config.json` in the root directory.
2. Load this agent into Claude Desktop by importing the config or pointing to it manually. Paste it in the agents json agents configuration list.
3. Replace the placeholders with the full path of the project

### 7. 🧪 Run the Test Suite

```bash
pip install -r requirements-dev.txt
pytest .\tests\test_file_manager_tools.py
```

Includes tests for:
- File operations (list, read, write, delete)
- Edge cases and permission errors
- Safety prompt rejection behavior

## 🧠 Safety + Lightweight Rejection Layer
This project includes:

- Safe & Aligned Behavior
Agent declines unsafe, off-topic, or irrelevant prompts with a clear explanation.

- Lightweight Prompt Rejection Model
Uses a smaller model to filter/reject prompts before invoking the main agent.

## 📌 Known Limitations & Opportunities for Improvement

### Increase Modularity
- Agents, tools, and interfaces are closely coupled.
- Could benefit from a more decoupled architecture using dependency injection or plugin-style loading.

### Better Environment Handling
- `.env` usage is limited to startup and can't be reconfigured dynamically.
- Improvements could include runtime environment overrides or CLI-based config loading.

### More Comprehensive Edge Case Coverage
Tests cover standard scenarios but not exhaustive edge cases like:
- Race conditions
- Symlinks and hidden files
- Deeply nested structures
- Encoding errors

### Support for Paid Models and Rate-Limiting
Currently assumes access to free OpenRouter models.

Lacks configuration and handling for API quota, retries, and fallback models.

### Generalization of Variables
Constants like ports, base paths, or model names are hard-coded in places.

Could be parameterized via CLI args, env files, or config objects.
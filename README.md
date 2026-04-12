# 🤖 AutoDebug: Self-Healing Development Agent

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-green.svg)](https://openai.com/)
[![Testing](https://img.shields.io/badge/Testing-unittest-orange.svg)]()
[![License](https://img.shields.io/badge/license-MIT-purple.svg)]()

> An autonomous MLOps pipeline that writes code, generates rigorous unit tests, executes them in a local sandbox, and **recursively fixes its own bugs** based on terminal tracebacks — with zero human intervention.

🎥 **[Watch the 60-Second Demo](#)** *(Add your Loom or YouTube link here)*

---

## 🧠 System Architecture

AutoDebug implements a **Closed-Loop Execution Environment** with strict **Separation of Concerns (SoC)**. Four isolated agents, managed by a central Orchestrator, work together to write, test, and self-heal code automatically.

```
User Prompt
    │
    ▼
┌─────────────────────────────────────────────────────┐
│                   Orchestrator (main.py)             │
│                                                     │
│  ┌──────────┐    ┌──────────┐    ┌──────────────┐  │
│  │  Coder   │───▶│  Tester  │───▶│    Runner    │  │
│  │ (coder.py)│   │(tester.py)│   │ (runner.py)  │  │
│  └──────────┘    └──────────┘    └──────┬───────┘  │
│       ▲                                 │           │
│       │          ◀── stderr traceback ──┘ (on fail) │
│       └─────────────── Self-Healing Loop ───────────┘
└─────────────────────────────────────────────────────┘
```

### Agent Responsibilities

| Agent | Role | Responsibility |
|---|---|---|
| `coder.py` | Senior Developer | Translates prompts into Python logic; applies patches from error logs |
| `tester.py` | QA Engineer | Autonomously analyzes code and writes comprehensive `unittest` suites |
| `runner.py` | Execution Engine | Runs tests in an isolated subprocess with a strict 15s timeout |
| `main.py` | Orchestrator | Manages the self-healing loop; feeds `stderr` tracebacks back to the Coder |

---

## 🛡️ Security & Sandbox

Running AI-generated code locally introduces risk. AutoDebug mitigates this with a **Local Sandbox Pattern**:

- **Isolated workspace:** A `workspace/` directory is dynamically provisioned at runtime. The AI is strictly confined to writing and executing files within this folder only.
- **OS protection:** The host operating system remains completely untouched.
- **Timeout enforcement:** All executions are hard-capped at **15 seconds**, preventing runaway `while True:` loops or hanging processes.

---

## 📂 Project Structure

```
autodebug-agent/
│
├── agents/                 # Encapsulated Agent Package
│   ├── __init__.py
│   ├── coder.py            # Logic generation & patching
│   ├── tester.py           # Unit test generation
│   └── runner.py           # Subprocess execution & log scraping
│
├── workspace/              # 🔒 SECURE SANDBOX (auto-generated at runtime)
│   ├── solution.py         # AI-generated solution script
│   └── test_suite.py       # AI-generated test suite
│
├── .env.example            # Environment variable template
├── .gitignore
├── README.md
├── requirements.txt
└── main.py                 # Orchestrator & Self-Healing Loop
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/autodebug-agent.git
cd autodebug-agent
```

### 2. Set Up a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=sk-your-openai-key-here
```

> You can copy `.env.example` as a starting template: `cp .env.example .env`

### 5. Run the Orchestrator

```bash
python main.py
```

You will be prompted to describe the function or script you want generated. AutoDebug takes it from there.

---

## ⚙️ How the Self-Healing Loop Works

```
1. User provides a natural language prompt
2. Coder Agent generates solution.py
3. Tester Agent generates test_suite.py based on solution.py
4. Runner Agent executes tests in a sandboxed subprocess
        │
        ├── ✅ All tests pass → Done! Output solution.py
        │
        └── ❌ Tests fail → Scrape stderr traceback
                            │
                            └── Feed traceback to Coder Agent
                                │
                                └── Coder patches solution.py
                                    │
                                    └── Loop back to Step 4
                                        (up to N retries)
```

---

## 📦 Dependencies

```txt
openai
python-dotenv
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration

| Variable | Description | Default |
|---|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key | *(required)* |
| `MAX_RETRIES` | Max self-healing iterations | `3` |
| `TIMEOUT_SECONDS` | Subprocess execution timeout | `15` |
| `MODEL` | OpenAI model to use | `gpt-4o-mini` |

---

## 🧪 Example Usage

```
> Enter your task: Write a function that returns the nth Fibonacci number

[Coder Agent]   Generating solution...
[Tester Agent]  Writing unit tests...
[Runner Agent]  Executing test suite...

❌ Test failed: AssertionError — fibonacci(0) returned 1, expected 0
[Orchestrator]  Feeding traceback to Coder Agent...

[Coder Agent]   Applying patch...
[Runner Agent]  Re-executing test suite...

✅ All 6 tests passed in 0.03s
📄 Final solution saved to workspace/solution.py
```

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

*Built as Assignment 2 — demonstrating autonomous, self-correcting AI pipelines.*

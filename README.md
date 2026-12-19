# AutoDebug: Self-Healing Development Agent

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-green.svg)](https://openai.com/)
[![Testing](https://img.shields.io/badge/Testing-unittest-orange.svg)]()
[![License](https://img.shields.io/badge/license-MIT-purple.svg)]()

> An autonomous MLOps pipeline that writes code, generates rigorous unit tests, executes them in a local sandbox, and **recursively fixes its own bugs** based on terminal tracebacks — with zero human intervention.

---

## System Architecture

AutoDebug implements a **Closed-Loop Execution Environment** with strict **Separation of Concerns (SoC)**. Four isolated agents, managed by a central Orchestrator, work together to write, test, and self-heal code automatically.

```text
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